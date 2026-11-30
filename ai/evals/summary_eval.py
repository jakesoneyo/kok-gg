"""요약 모델 비교 평가(PLAN C7) — 운영 요약 경로(`summarize`)를 그대로 호출하고 모델만 바꾼다.

실행: `cd ai && .venv/bin/python -m evals.summary_eval`
산출: results.json(기계용), RESULT.md(지표 표·결정 규칙), blind.md(모델명 가린 A/B 시트), blind_key.json.
"""

import json
import random
import subprocess
import time
from contextlib import contextmanager
from pathlib import Path

import yaml

from app.budget.ledger import cost_micros
from app.config import get_settings
from app.providers.claude import AnthropicLLM
from app.summary.preprocess import MIN_BODY_CHARS, body_length, clean
from app.summary.service import summarize

HERE = Path(__file__).parent
CACHE = HERE / ".cache"
MODELS = ["claude-haiku-5-5", "claude-sonnet-5-5"]
SEED = 7


class NullLedger:
    """예산 원장 대신 쓰는 무동작 대역 — 평가는 DB 없이 돌리고 비용은 토큰으로 직접 계산한다."""

    @contextmanager
    def reserved(self, pool, est):
        yield None

    def settle(self, *a, **k):
        pass


def fetch_readme(repo: str) -> str:
    path = CACHE / (repo.replace("/", "__") + ".md")
    if not path.exists():
        CACHE.mkdir(exist_ok=True)
        raw = subprocess.run(
            ["gh", "api", f"repos/{repo}/readme", "-H", "Accept: application/vnd.github.raw"],
            capture_output=True, check=True, timeout=60,
        ).stdout  # fmt: skip
        path.write_bytes(raw)
    return path.read_text(encoding="utf-8", errors="replace")


def run_one(llm, settings, model: str, repo: str, doc: str) -> dict:
    s = settings.model_copy(update={"summary_model": model})
    t0 = time.perf_counter()
    r = summarize(llm, NullLedger(), s, item_id=0, name=repo.split("/")[1], doc=doc)
    latency = time.perf_counter() - t0
    llm_called = r.input_tokens is not None
    return {
        "status": r.status,
        "summary_ko": r.summary_ko,
        "use_cases_ko": r.use_cases_ko,
        "install_commands": r.install_commands,
        "requirements_ko": r.requirements_ko,
        "returned_cmds": len(r.install_commands) + r.rejected_quote_count,
        "verified_cmds": len(r.install_commands),
        "latency_s": round(latency, 2) if llm_called else None,
        "cost_usd": cost_micros(s, model, r.input_tokens, r.output_tokens) / 1e6 if llm_called else 0.0,
        "error": r.error,
    }  # fmt: skip


def aggregate(rows: list[dict]) -> dict:
    called = [r for r in rows if r["latency_s"] is not None]
    ret = sum(r["returned_cmds"] for r in called)
    # 필수 필드 = summary_ko·use_cases_ko. 원문이 충분해 LLM이 불린 건 중 비어 있는 비율.
    missing = [r for r in called if not r["summary_ko"] or not r["use_cases_ko"]]
    return {
        "calls": len(called),
        "failed": sum(r["status"] == "FAILED" for r in rows),
        "citation_pass": round(sum(r["verified_cmds"] for r in called) / ret, 3) if ret else None,
        "returned_cmds": ret,
        "missing_rate": round(len(missing) / len(called), 3) if called else None,
        "avg_latency_s": round(sum(r["latency_s"] for r in called) / len(called), 2) if called else None,
        "total_cost_usd": round(sum(r["cost_usd"] for r in rows), 5),
    }  # fmt: skip


def fmt_summary(r: dict) -> str:
    if r["status"] != "OK":
        return f"({r['status']}: {r['error'] or '정보 부족'})\n"
    lines = [r["summary_ko"], ""]
    lines += [f"- 쓰임새: {u}" for u in r["use_cases_ko"]]
    lines += [f"- 요구사항: {q}" for q in r["requirements_ko"]]
    return "\n".join(lines) + "\n"


def main() -> None:
    settings = get_settings()
    llm = AnthropicLLM(settings.anthropic_api_key)
    samples = yaml.safe_load((HERE / "samples.yaml").read_text())["samples"]
    rng = random.Random(SEED)
    results, key, blind = [], {}, ["# 한국어 요약 품질 블라인드 채점 (1~5점)\n"]

    for sm in samples:
        repo, doc = sm["repo"], fetch_readme(sm["repo"])
        per = {m: run_one(llm, settings, m, repo, doc) for m in MODELS}
        print(repo, {m: (p["status"], p["latency_s"]) for m, p in per.items()}, flush=True)
        results.append({
            **sm,
            "body_chars": body_length(clean(doc)),
            "sufficient": body_length(clean(doc)) >= MIN_BODY_CHARS,
            "models": per,
        })  # fmt: skip
        order = rng.sample(MODELS, 2)
        key[repo] = {"A": order[0], "B": order[1]}
        blind.append(f"## {repo}\n\nhttps://github.com/{repo}\n")
        for label, m in zip("AB", order, strict=True):
            blind.append(f"### 요약 {label}\n\n{fmt_summary(per[m])}\n점수(1~5): \n")

    agg = {m: aggregate([r["models"][m] for r in results]) for m in MODELS}
    # INSUFFICIENT은 LLM 호출 전 전처리로 결정돼 모델과 무관 — 두 모델 판정 일치와 기대(원문<300자)와의 일치를 본다.
    both = sum(
        r["models"][MODELS[0]]["status"] == r["models"][MODELS[1]]["status"] for r in results
    )
    expected = sum(
        (r["models"][MODELS[0]]["status"] == "INSUFFICIENT") == (not r["sufficient"])
        for r in results
    )
    (HERE / "results.json").write_text(json.dumps(
        {"models": MODELS, "aggregate": agg, "insufficient_agreement": {"between_models": both, "vs_body_rule": expected, "n": len(results)}, "samples": results},
        ensure_ascii=False, indent=2))  # fmt: skip
    (HERE / "blind_key.json").write_text(json.dumps(key, indent=2))
    (HERE / "blind.md").write_text("\n".join(blind))
    write_result_md(agg, both, expected, len(results))


def write_result_md(agg: dict, both: int, expected: int, n: int) -> None:
    h, s = (agg[m] for m in MODELS)
    cite_delta = (s["citation_pass"] or 0) - (h["citation_pass"] or 0)
    rows = [
        ("인용 검증 통과율(검증/반환)", "citation_pass"),
        ("반환된 설치 명령 수", "returned_cmds"),
        ("필수 필드 누락률", "missing_rate"),
        ("평균 지연(s)", "avg_latency_s"),
        ("총 비용(USD)", "total_cost_usd"),
        ("FAILED 건수", "failed"),
    ]
    md = [
        "# 요약 모델 평가 결과 (PLAN C7)\n",
        f"샘플 {n}개 x 2모델. 가격은 `ai/app/config.py` model_prices(보수적 추정, 미검증) 기준.\n",
        "| 지표 | haiku-5-5 | sonnet-5-5 |",
        "|---|---|---|",
        *[f"| {t} | {h[k]} | {s[k]} |" for t, k in rows],
        "| 한국어 품질 평균(1~5) | 채점 대기 | 채점 대기 |",
        f"\nINSUFFICIENT 판정: 두 모델 일치 {both}/{n}, 원문<{MIN_BODY_CHARS}자 규칙과 일치 {expected}/{n}",
        "(판정은 LLM 호출 전 전처리로 결정되므로 모델 간 차이가 구조적으로 없음).\n",
        "## 결정 규칙",
        "Sonnet은 인용 통과율 +10%p 이상 또는 한국어 평균 +0.5 이상일 때만 채택, 아니면 Haiku.",
        f"- 인용 통과율 차이(Sonnet-Haiku): {cite_delta * 100:+.1f}%p -> {'충족' if cite_delta >= 0.10 else '미충족'}",
        "- 한국어 평균 차이: 채점 대기 (`blind.md` 채점 후 `blind_key.json`으로 매핑)",
        "\n## 결정\n채점 대기 (현재 기본값 `SUMMARY_MODEL=claude-haiku-5-5` 유지).",
    ]
    (HERE / "RESULT.md").write_text("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
