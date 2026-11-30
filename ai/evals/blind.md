# 한국어 요약 품질 블라인드 채점 (1~5점)

## jarrodwatts/claude-hud

https://github.com/jarrodwatts/claude-hud

### 요약 A

Claude HUD는 Claude Code 입력창 아래에 컨텍스트 사용량, 요금제 사용 한도, 활성 도구, 실행 중인 에이전트, 할 일 진행 상황을 항상 표시해 주는 플러그인입니다. 설치 후 /hud 명령으로 설정을 점검하고 상태 표시줄을 연결하며, Claude에게 말로 요청해 레이아웃과 옵션을 변경하거나 문제를 진단할 수 있습니다. 로컬 Node 프로세스는 권한 모델로 제한되어 실행되며, 설정은 ~/.claude/plugins/claude-hud/config.json에 저장됩니다.

- 쓰임새: 컨텍스트 사용률과 구독 요금제 사용 한도를 실시간으로 확인하며 작업
- 쓰임새: 현재 실행 중인 도구, 서브 에이전트, 할 일 진행 상황을 한눈에 모니터링
- 쓰임새: 모델, 프로젝트 경로, git 브랜치 정보를 상태 표시줄에서 항상 확인
- 요구사항: Claude Code v2.1.260 이상
- 요구사항: Node.js 22.18 이상 (Bun으로 HUD를 시작할 수 있으나 실제로는 Node에서 실행됨)

점수(1~5): 

### 요약 B

claude-hud는 Claude Code 세션에서 컨텍스트 사용량, 사용 한도(rate limit), 활성 도구, 실행 중인 에이전트, 할 일(todo) 진행 상황을 입력창 아래에 항상 보여주는 플러그인입니다. /hud 명령으로 설정을 점검하고 상태 줄을 HUD로 연결하며, 설정 변경과 버그 보고도 지원합니다.

- 쓰임새: 컨텍스트 사용량과 구독 사용 한도를 세션 중 실시간으로 확인
- 쓰임새: 활성 도구, 실행 중인 에이전트, 할 일 진행률을 한눈에 모니터링
- 쓰임새: /hud 명령으로 표시 옵션을 조정하거나 문제를 점검하고 보고
- 요구사항: Claude Code v2.1.260 이상
- 요구사항: Node.js 22.18 이상 (Bun으로도 HUD 실행 가능, 이 경우 Node 위에서 동작)

점수(1~5): 

## tamaratran/fast-jev-compaction

https://github.com/tamaratran/fast-jev-compaction

### 요약 A

fast-jev-compaction은 Claude Code의 기본 컴팩션 요약을 대체하는 플러그인이자 npm 라이브러리입니다. 모든 도구 호출과 결과를 Jev에 한 번의 빠른 요청으로 점수화해 오래된 것은 삭제하거나 잘라내고, 남기는 내용은 원문 그대로 유지하며 요약으로 재작성하지 않습니다. Jev 실패나 키 누락 시에는 오류를 던지고, 플러그인에서는 기본 요약으로 폴백합니다.

- 쓰임새: 긴 Claude Code 세션에서 /compact 또는 자동 컴팩션 시 파일 경로, 정확한 오류, 제약 조건 같은 정보를 잃지 않고 컨텍스트를 줄이기
- 쓰임새: 불필요해진 도구 호출과 결과만 제거하고 사용자·어시스턴트 텍스트는 원문 순서대로 보존하기
- 쓰임새: npm 라이브러리로 직접 만든 메시지 목록에 compactMessages를 적용해 대화 기록 줄이기
- 요구사항: TYPESAFE_API_KEY (환경 변수 또는 플러그인 설치 시 API 키 입력)
- 요구사항: Node.js 및 npm 환경
- 요구사항: Claude Code (플러그인 사용 시, 설치 후 재시작 또는 /reload-plugins 필요)
- 요구사항: Jev 요청 한도(32k) 내에서 동작하며 기본 maxStateTokens 25k, maxRequestTokens 30k
- 요구사항: 데모 앱은 macOS 필요(SwiftUI)

점수(1~5): 

### 요약 B

fast-jev-compaction은 Claude Code의 내장 컴팩션 요약을 Jev 판단으로 대체하는 플러그인이자 npm 라이브러리입니다. 도구 호출과 결과만 Jev가 필요 없다고 판단하면 삭제하거나 잘라내며, 사용자와 어시스턴트의 텍스트는 원문 그대로 순서대로 유지합니다. 요약을 생성하지 않아 파일 경로나 정확한 오류 같은 중요한 정보가 손실되지 않도록 합니다.

- 쓰임새: 긴 Claude Code 세션을 /compact 할 때 요약 대신 원본 메시지를 유지하며 컨텍스트 줄이기
- 쓰임새: npm 라이브러리로 대화 기록(Message 배열)을 compactMessages로 정리하기
- 쓰임새: Jev 판단 결과를 확인하는 데모 실행 및 애니메이션 데모 관찰
- 요구사항: TYPESAFE_API_KEY 환경 변수(TypeSafe Jev API 키)
- 요구사항: Claude Code 플러그인 사용 시 Claude Code 재시작 또는 /reload-plugins 필요
- 요구사항: Jev 요청 한도(32k) 이하로 설정되는 maxRequestTokens 기본값 30k 준수
- 요구사항: macOS 및 SwiftUI 환경(애니메이션 데모 빌드 시)

점수(1~5): 

## agenticnotetaking/arscontexta

https://github.com/agenticnotetaking/arscontexta

### 요약 A

Ars Contexta는 대화를 통해 사용자의 작업 방식과 도메인을 파악해 폴더 구조, 컨텍스트 파일, 처리 파이프라인, 훅, 노트 템플릿 등을 포함한 지식 관리 시스템을 자동 생성하는 Claude Code 플러그인입니다. 생성된 시스템은 마크다운 기반 볼트와 MOC 탐색 구조, 품질 검증 자동화를 제공하며 249개의 연구 주장에 근거한 설계를 따릅니다. 설치 후 /arscontexta:setup으로 약 20분간 대화형 설정을 진행합니다.

- 쓰임새: 에이전트가 세션마다 초기화되지 않도록 지속적인 사고 시스템(두 번째 뇌) 구축
- 쓰임새: 외부 소스에서 인사이트를 추출하고 기존 노트와 연결하며 MOC로 탐색하는 지식 그래프 관리
- 쓰임새: 학술 연구, 개인 생활 관리, 빠른 프로토타이핑 등 도메인에 맞춘 프리셋 기반 노트 시스템 운영
- 요구사항: Claude Code v1.0.33 이상
- 요구사항: tree 명령어 (워크스페이스 구조 주입에 필요)
- 요구사항: ripgrep (rg) (YAML 쿼리 및 스키마 검증에 필요)
- 요구사항: 선택 사항: qmd (시맨틱 검색, npm 또는 bun으로 설치)

점수(1~5): 

### 요약 B

Ars Contexta는 사용자와의 대화를 통해 폴더 구조, 컨텍스트 파일, 처리 파이프라인, 훅, 탐색 맵, 노트 템플릿 등 개인 맞춤형 지식 시스템을 생성하는 Claude Code 플러그인입니다. 249개의 연구 주장에 근거해 템플릿이 아닌 도출(derivation) 방식으로 설계하며, 일반 마크다운 파일과 위키 링크로 구성된 볼트를 만들어 에이전트가 세션 간에 기억을 유지하도록 돕습니다. 설정에는 약 20분이 걸리는 일회성 과정이 필요합니다.

- 쓰임새: 학술 연구, 문헌 검토, 종합을 위한 원자적 주장 및 인용 추적 지식 베이스 구축
- 쓰임새: 생활 관리, 저널링, 인간관계 기록을 위한 개인 성찰 노트 및 목표 추적 시스템 구축
- 쓰임새: 빠른 프로토타이핑과 실험을 위한 가벼운 구조의 빠른 캡처 노트 시스템 구축
- 요구사항: Claude Code v1.0.33 이상 (필수, 플러그인 호스트)
- 요구사항: tree (필수, 워크스페이스 구조 주입)
- 요구사항: ripgrep (rg) (필수, YAML 쿼리 및 스키마 검증)
- 요구사항: qmd (선택, 시맨틱 검색용이며 npm 또는 bun으로 설치)
- 요구사항: 설정 시 약 20분 소요 및 토큰을 많이 사용하며, 설치 후와 설정 후 Claude Code 재시작 필요

점수(1~5): 

## EpicGames/unreal-engine-skills-for-claude-code-plugin

https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin

### 요약 A

Claude Code에서 MCP를 통해 Unreal Editor를 직접 제어하는 플러그인입니다. 액터, 블루프린트, 머티리얼, Niagara, Sequencer 등 30개 이상의 툴셋에 걸친 수백 개의 도구와 `unreal-mcp` 스킬, 프로젝트 컨텍스트를 주입하는 SessionStart 훅을 제공합니다. 에디터에 대한 광범위한 라이브 접근 권한을 부여하므로 보안과 소스 관리에 유의해야 합니다.

- 쓰임새: 액터 생성·변형·삭제 등 씬 관리와 블루프린트 그래프 편집, 머티리얼·Niagara·UMG 위젯 제작을 자연어로 자동화
- 쓰임새: C++ 자동화 테스트를 검색·실행하고 상세 결과를 확인
- 쓰임새: 에셋 검색·이동·복제, 스크린샷·카메라 제어, 로그 점검 등 에디터 작업을 일괄 Python 스크립트로 처리
- 요구사항: ModelContextProtocol 및 AllToolsets 플러그인이 활성화된 Unreal Editor (AllToolsets가 없으면 서버가 도구를 노출하지 않음)
- 요구사항: 도구 실행 시 에디터가 실행 중이고 MCP 서버가 시작되어 있어야 함 (ModelContextProtocol.StartServer 실행 또는 bAutoStartServer 활성화)
- 요구사항: SessionStart 훅 실행을 위해 PATH에 bash 필요 (macOS/Linux 기본 지원, Windows는 Git Bash 또는 WSL 필요)
- 요구사항: 기본 포트 8000, 경로 /mcp 사용 (사용 중이면 다른 포트 지정)
- 요구사항: 선택 사항: 엔진 빌드에 Engine/Plugins/Experimental/ModelContextProtocol/Extras/Proxy가 포함된 경우 unreal_mcp_proxy 사용 가능

점수(1~5): 

### 요약 B

이 플러그인은 MCP를 통해 Claude Code에서 Unreal Editor를 직접 제어할 수 있게 해주며, ToolsetRegistry를 통해 30개 이상의 툴셋(액터, 블루프린트, 머티리얼, Niagara, Sequencer, 위젯, GAS, 자동화 테스트 등)의 수백 개 도구를 노출합니다. 또한 SessionStart 훅으로 Unreal 프로젝트 컨텍스트를 주입하고 unreal-mcp 스킬을 제공합니다. 사용 전에 에디터에서 MCP 서버를 실행하고 보안 위험(localhost 신뢰 경계, 임의 Python 실행)을 반드시 확인해야 합니다.

- 쓰임새: Claude Code에서 자연어로 레벨의 액터 조회·배치·수정하기
- 쓰임새: 블루프린트 그래프 편집, 머티리얼 작성, Niagara/Sequencer 등 에디터 작업 자동화
- 쓰임새: C++ 자동화 테스트 탐색·실행 및 에디터 로그·스크린샷 확인
- 요구사항: Unreal Editor 설치 및 ModelContextProtocol, AllToolsets 플러그인 활성화
- 요구사항: 도구 실행 시 Unreal Editor가 실행 중이며 MCP 서버가 시작되어 있어야 함
- 요구사항: SessionStart 훅 실행을 위해 PATH에 bash 필요 (macOS/Linux 기본 제공, Windows는 Git for Windows 또는 WSL)
- 요구사항: 기본 포트 8000, URL 경로 /mcp 사용 가능 여부

점수(1~5): 

## roboco-io/plugins

https://github.com/roboco-io/plugins

### 요약 A

Claude Code에서 /plugin 명령으로 설치할 수 있는 플러그인 모음으로, Development, Security, Workflow, Documentation, Memory 카테고리별로 스킬과 플러그인을 제공합니다. 코드 리뷰, API 설계, 테스트 생성, AWS Well-Architected 리뷰, 프로젝트 의도 문서화, LLM 위키 관리 등 다양한 기능을 포함합니다. 마켓플레이스 등록 후 카테고리별로 설치하거나 대화형 UI, 로컬 경로로 설치할 수 있습니다.

- 쓰임새: 코드 리뷰, API 설계, 테스트 생성 등 개발 작업 지원
- 쓰임새: OWASP Top 10 및 AWS Well-Architected Framework 기반 보안·아키텍처 리뷰
- 쓰임새: 프로젝트 의도(INTENT.md) 및 LLM 위키 문서 관리와 세션 간 컨텍스트 유지
- 요구사항: Claude Code 환경에서 /plugin 명령 사용 가능
- 요구사항: 플러그인 설치를 위해 roboco-io/plugins 마켓플레이스 등록 필요
- 요구사항: 로컬 설치 시 레포지토리 클론 필요 (git 사용)

점수(1~5): 

### 요약 B

roboco-io/plugins는 Claude Code의 `/plugin` 명령으로 설치해 사용하는 플러그인 모음입니다. Development, Security, Workflow, Documentation, Memory 카테고리로 코드 리뷰, API 설계, 테스트 생성, OWASP 및 AWS Well-Architected 리뷰, 의도 문서 관리, 위키 컴파일, 세션 간 컨텍스트 유지 등의 스킬을 제공합니다. 설치된 스킬은 자동으로 활성화되며 관련 작업을 요청하면 Claude가 해당 스킬을 사용합니다.

- 쓰임새: 코드 리뷰, API 설계, 테스트 생성 등 개발 작업을 Claude에게 요청할 때 해당 스킬 자동 활용
- 쓰임새: OWASP Top 10 기반 보안 검토 및 AWS Well-Architected Framework 6개 Pillar 리뷰 수행
- 쓰임새: INTENT.md 기반 프로젝트 의도 문서화, 프로젝트 문서의 위키 관리, 세션 간 컨텍스트 영속성 관리
- 요구사항: Claude Code 환경 (`/plugin` 명령 사용)
- 요구사항: 로컬 설치 시 git 필요

점수(1~5): 

## SimoneAvogadro/android-reverse-engineering-skill

https://github.com/SimoneAvogadro/android-reverse-engineering-skill

### 요약 A

(FAILED: 1 validation error for SummaryOut
  Invalid JSON: EOF while parsing a string at line 1 column 2370 [type=json_invalid, input_value='{"summary_ko":"APK/XAPK/...scripts/find-api-calls.', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/json_invalid)

점수(1~5): 

### 요약 B

APK/XAPK/JAR/AAR 파일을 디컴파일하여 앱이 사용하는 HTTP API(Retrofit, OkHttp, Ktor, Apollo GraphQL 등), 하드코딩된 URL, 인증 패턴을 추출하는 Claude Code 스킬입니다. R8로 난독화된 Kotlin 앱에서 Kotlin 메타데이터를 이용해 원래 클래스 이름을 복원하고, 디컴파일 전 프레임워크·HTTP 스택을 파악하는 Phase 0 핑거프린팅도 제공합니다. 보안 연구, 상호운용성 분석, 악성코드 분석 등 합법적 목적으로만 사용해야 한다는 고지가 포함되어 있습니다.

- 쓰임새: 원본 소스 없이 Android 앱의 API 엔드포인트와 인증 방식을 문서화하고 재현
- 쓰임새: R8 난독화된 Kotlin/KMP 앱에서 Repository/ViewModel/UseCase 클래스 이름 복원 및 호출 흐름 추적
- 쓰임새: 보안 연구, 허가된 침투 테스트, 악성코드 분석, CTF 등에서 APK 구조 분석
- 요구사항: Java JDK 17 이상
- 요구사항: jadx (CLI)
- 요구사항: 선택 사항: Vineflower 또는 Fernflower (복잡한 Java 코드에서 더 나은 출력)
- 요구사항: 선택 사항: dex2jar (APK/DEX 파일에 Fernflower를 사용할 때 필요)

점수(1~5): 

## danyuchn/asd-ste100-skill

https://github.com/danyuchn/asd-ste100-skill

### 요약 A

ASD-STE100 간소화 기술 영어 규칙을 적용해 모호하고 복잡한 영어 문장을 AI 에이전트가 오해 없이 읽을 수 있게 다시 써 주는 Claude Code 스킬입니다. 엄격(Strict) 모드와 STE 풍(STE-flavored) 모드를 지원하며, 사실·조건·범위 한정어를 빠뜨리지 않고 문장 단위로 위반 사항을 찾아 고칩니다. 구조적 규칙만 검사하는 결정론적 린터가 포함되어 있지만, 공식 ASD 승인 사전(약 900단어)은 재배포할 수 없어 포함하지 않습니다.

- 쓰임새: 에이전트 간 메시지, 도구/함수 설명, 시스템 프롬프트의 모호성 제거
- 쓰임새: 오류 메시지를 에이전트가 잘못 해석하지 않도록 명확하게 재작성
- 쓰임새: README나 PR 설명 같은 설명문에 짧은 문장 규율 적용(STE 풍 모드)
- 요구사항: Claude Code 환경
- 요구사항: npx 설치 시 skills CLI 사용 가능한 환경(Node.js/npx)
- 요구사항: 클론 설치 시 git
- 요구사항: 린터 실행을 위한 Python

점수(1~5): 

### 요약 B

이 스킬은 ASD-STE100 Simplified Technical English 규칙을 적용해 에이전트 출력, 도구 설명, 오류 메시지 등 모호한 영어 문장을 한 가지 의미로 명확하게 다시 씁니다. 구조적 규칙은 결정적 린터로 검사하며, 사전 기반 규칙은 권고 수준으로만 다룹니다. 의미와 요구 강도 보존은 검증하지 않으므로 결과를 직접 확인해야 합니다.

- 쓰임새: 에이전트 간 메시지, 도구·함수 설명, 시스템 프롬프트를 기계가 오해 없이 파싱하도록 정리
- 쓰임새: 오류 메시지를 다른 에이전트가 잘못 해석하지 않도록 명확하게 재작성
- 쓰임새: README나 PR 설명 같은 설명문을 STE 스타일의 문장 규칙에 맞춰 다듬기

점수(1~5): 

## zarazhangrui/codebase-to-course

https://github.com/zarazhangrui/codebase-to-course

### 요약 A

Codebase to Course는 임의의 코드베이스를 스크롤 기반 내비게이션, 애니메이션 시각화, 퀴즈, 용어 툴팁을 갖춘 단일 HTML 코스로 바꿔주는 Claude Code 스킬입니다. 결과물은 의존성 없이 오프라인에서 동작하며, 코드와 평이한 영어 설명을 나란히 보여줍니다. 주로 자연어로 AI 코딩 도구를 지시해 소프트웨어를 만드는 바이브 코더를 대상으로 합니다.

- 쓰임새: AI 코딩 도구에 더 나은 아키텍처 결정을 내리도록 방향을 잡기
- 쓰임새: AI가 만든 코드의 환각이나 잘못된 패턴을 알아채기
- 쓰임새: 버그 루프에 빠진 AI를 벗어나게 하고 디버깅하기
- 요구사항: Claude Code 환경에서 스킬을 사용해야 함
- 요구사항: 스킬 폴더 codebase-to-course를 ~/.claude/skills/ 경로에 복사해야 함

점수(1~5): 

### 요약 B

codebase-to-course는 어떤 코드베이스든 스크롤 기반 탐색, 애니메이션 시각화, 퀴즈, 코드와 쉬운 영어 대조 설명이 담긴 단일 HTML 코스로 변환해 주는 Claude Code 스킬입니다. 코딩 교육을 받지 않고 AI 도구로 개발하는 '바이브 코더'가 코드의 동작 원리를 이해하도록 돕는 것이 목적입니다. 결과물은 의존성 없이 오프라인에서 동작하는 HTML 파일 하나이며, 실제 코드를 수정 없이 그대로 사용합니다.

- 쓰임새: 직접 만들었거나 GitHub에서 찾은 프로젝트가 내부적으로 어떻게 동작하는지 학습하는 데 활용
- 쓰임새: AI 코딩 도구를 더 잘 조종하고 AI의 오류나 잘못된 패턴을 파악하며 버그 루프에서 벗어나는 데 활용
- 쓰임새: 엔지니어와 대화할 때 맥락을 따라갈 수 있도록 코드베이스 구조와 개념을 익히는 데 활용
- 요구사항: Claude Code 환경
- 요구사항: `codebase-to-course` 폴더를 `~/.claude/skills/`에 복사해야 함

점수(1~5): 

## chaseai-yt/claudex-loop

https://github.com/chaseai-yt/claudex-loop

### 요약 A

claudex-loop는 Claude Code와 Codex를 함께 사용해, 계획을 구현 전에 다른 공급자가 독립적으로 검토하고 구현 후에도 새 세션이 최종 코드를 점검하는 개발 워크플로 스킬입니다. 현재 호스트가 요구사항 정리와 조율을 맡고, 다른 공급자가 근거 기반으로 계획을 검토하며, PLAN.md와 PLAN-REVIEW-LOG.md에 결정과 증거를 기록합니다. 같은 저장소에는 모델 추천·단발성 위임용 claudex-route와 호환 명령인 codex-review, codex-build도 포함되어 있습니다.

- 쓰임새: 구현 전에 다른 모델(Codex 또는 Claude)에게 계획을 독립 검토받고 승인·수정 라운드를 거치는 작업
- 쓰임새: 계획 수립부터 구현, 최종 코드 독립 점검까지 하나의 교차 공급자 워크플로로 진행하는 개발
- 쓰임새: claudex-route로 작업에 적합한 모델 추천을 받거나 범위가 정해진 작업 하나를 위임하는 경우
- 요구사항: 전체 교차 공급자 워크플로를 위해 Codex CLI와 Claude CLI가 모두 설치·인증되어 있어야 함
- 요구사항: Python 3.10 이상 필요 (공유 어댑터 실행용)
- 요구사항: 런타임 pip 패키지나 별도 API 키는 필요 없음
- 요구사항: 위임 실행에는 선택한 CLI와 계정 접근 권한이 필요하며, 위임된 빌드는 깨끗한 체크아웃이 필요함
- 요구사항: claudex-route는 독립형 지침 스킬로 Python 의존성이 없음
- 요구사항: 호환 명령(codex-review, codex-build)은 claudex-loop 런타임을 공유하므로 스킬 디렉터리를 함께 복사해야 함

점수(1~5): 

### 요약 B

(FAILED: 1 validation error for SummaryOut
  Invalid JSON: EOF while parsing a string at line 1 column 1346 [type=json_invalid, input_value='{"summary_ko": "claudex-..., "런타임 pip 패키', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/json_invalid)

점수(1~5): 

## tradermonty/claude-trading-skills

https://github.com/tradermonty/claude-trading-skills

### 요약 A

Claude Trading Skills는 시간이 부족한 개인 투자자를 위해 Claude Skills 기반으로 시장 점검, 리스크 관리, 거래 계획, 매매 일지 작성과 지속적 개선을 구조화하는 워크플로 툴킷입니다. 매수·매도 결정을 AI에 맡기는 것이 아니며, 신호 서비스나 수익 보장이 아닌 교육·연구 목적의 도구입니다. 장기 투자와 ETF·배당주를 핵심으로 하고, 시장 여건이 좋을 때 스윙 트레이딩을 보조 전략으로 사용하는 투자자를 대상으로 합니다.

- 쓰임새: 매일 15분 시장 점검: market-regime-daily 워크플로로 시장 폭과 상승 추세를 확인하고 노출 한도를 점검
- 쓰임새: 주간 장기 포트폴리오 리뷰: portfolio-manager, kanchi-dividend-review-monitor, trader-memory-core를 활용한 보유 종목 점검
- 쓰임새: 거래 종료 후 기록과 학습: trader-memory-core와 signal-postmortem으로 매매 일지 작성 및 사후 분석
- 요구사항: Claude Web Skills: Free, Pro, Max, Team, Enterprise 계정에서 이용 가능하며 접근 조건은 변경될 수 있음
- 요구사항: Claude Code: Claude.ai Free 플랜에는 포함되지 않음
- 요구사항: Python 3.11~3.13 (Linux, Windows, macOS) 공유 프로젝트 환경; 패키지된 독립 스킬은 Python 3.9 소스 기준
- 요구사항: 선택 사항: FMP API 키 (무료 플랜 일 250회 요청, 일부 엔드포인트는 유료 플랜 필요)
- 요구사항: 선택 사항: FINVIZ Elite API 키 (월 $39.50 또는 연 $299.50)
- 요구사항: 선택 사항: Alpaca 계정 및 Alpaca MCP Server 설정 (무료 페이퍼 트레이딩 계정 제공)
- 요구사항: 무료 경로: 공개 CSV, 차트 스크린샷, 로컬 파일로 유료 데이터 API 없이 5개 스킬 실행 가능

점수(1~5): 

### 요약 B

Claude Trading Skills는 시간이 부족한 개인 투자자를 위한 Claude Skills 기반 트레이딩 워크플로 툴킷입니다. 장기 투자·ETF·배당주를 중심으로 하고 유리한 시장에서만 스윙 트레이딩을 보조 전략으로 쓰는 투자자를 대상으로, 시장 점검·리스크 관리·매매 계획·매매 일지·사후 개선을 구조화합니다. 매수·매도 판단을 AI에 맡기거나 신호를 제공하는 서비스가 아니며, 교육·연구·프로세스 개선용 오픈소스(MIT)입니다.

- 쓰임새: 시장 폭(breadth)과 상승 추세 참여도를 확인하는 15분 일일 시장 점검 및 노출도(Exposure) 판단
- 쓰임새: 리스크 허용 시에만 스윙 후보를 찾고 포지션 크기를 계산하며 매매 전 규율 게이트 점검
- 쓰임새: 청산된 거래를 일지로 기록하고 주간·월간 성과 리뷰와 사후 분석으로 규칙 개선
- 요구사항: Python 3.11~3.13 (Linux, Windows, macOS 지원), 패키지된 독립 스킬은 Python 3.9 이상
- 요구사항: Claude 웹 앱 사용 시 Settings > Capabilities에서 Code execution and file creation 활성화 필요 (Team/Enterprise는 조직 소유자의 Skills 활성화 필요)
- 요구사항: Claude Code 사용 시 별도 계정 요건이 있으며 Claude.ai Free 플랜에는 포함되지 않음
- 요구사항: 일부 스킬은 선택적으로 FMP API 키(무료 티어 일 250회, 일부 엔드포인트는 유료), FINVIZ Elite 구독(월 $39.50 또는 연 $299.50), Alpaca API 키 및 Alpaca MCP Server 설정 필요
- 요구사항: API 키 없는 기본 경로는 공개 CSV, 차트 스크린샷, 로컬 파일이 필요

점수(1~5): 

## karanb192/claude-code-hooks

https://github.com/karanb192/claude-code-hooks

### 요약 A

Claude Code와 Codex CLI에서 셸 명령과 파일 편집을 실행 전에 규칙으로 검사하는 가드레일 훅 모음입니다. 비밀 파일 읽기, 위험한 명령, 테스트 비활성화, 파괴적인 Git 작업을 차단하며, 차단 시 사유를 에이전트에게 돌려줍니다. 훅은 호스트가 보내는 이벤트만 볼 수 있고 패턴 검사는 샌드박스가 아니라는 한계가 문서에 명시되어 있습니다.

- 쓰임새: 비밀 파일(.env, SSH 키, 클라우드 자격증명 등) 읽기·수정·유출 방지
- 쓰임새: rm -rf ~, 포크 폭탄, curl|sh, main 강제 푸시 등 위험한 셸 명령 차단
- 쓰임새: 테스트 삭제·스킵으로 인한 가짜 green 방지 및 세션 로그, 알림 등 Claude Code 자동화
- 요구사항: Node ≥ 18 (테스트 실행 시, npm 의존성 없음)
- 요구사항: format-code 테스트 실행 시 Prettier 3, ruff, uv가 PATH에 필요
- 요구사항: Slack 알림(notify-permission)은 CCH_SLA_WEBHOOK(Slack 웹훅 URL) 필요
- 요구사항: format-code 플러그인은 uv와 npx가 PATH에 필요

점수(1~5): 

### 요약 B

claude-code-hooks는 Claude Code와 Codex CLI용 가드레일 훅 22개 플러그인 마켓플레이스입니다. 에이전트가 셸 명령을 실행하거나 파일을 수정하기 전에 비밀 파일 읽기, 위험한 명령, 테스트 비활성화, 파괴적인 Git 작업을 규칙에 따라 검사해 차단하며, 세션 로깅·알림·관측 플러그인과 OWASP 매핑도 포함합니다. guard-pack부터 설치하는 것을 권장하며, 훅은 호스트가 보내는 이벤트만 볼 수 있고 패턴 검사는 샌드박스가 아니라는 한계가 있습니다.

- 쓰임새: AI 에이전트가 rm -rf, curl|sh, 강제 푸시 같은 위험한 명령이나 .env·SSH 키 같은 민감 파일에 접근하지 못하도록 차단
- 쓰임새: 에이전트가 테스트를 삭제하거나 skip 처리해 가짜 통과를 만드는 행위와 자체 가드레일 설정(settings.json 등) 변조 방지
- 쓰임새: 세션 로그 기록, 컨텍스트 비용 리더보드, Slack 권한 요청 알림 등 Claude Code 작업 관측 및 자동화
- 요구사항: Claude Code 또는 Codex CLI (Codex에서는 /hooks에서 플러그인 승인 필요, 업데이트 후 재승인)
- 요구사항: Node ≥ 18 (훅 테스트 및 스크립트 실행, npm 의존성 없음)
- 요구사항: 설치 후 Claude Code 재시작
- 요구사항: format-code 플러그인은 uv와 npx가 PATH에 있어야 함
- 요구사항: notify-permission 플러그인은 CCH_SLA_WEBHOOK(Slack 웹훅 URL) 필요
- 요구사항: "onFailure": "block" 동작은 Claude Code v2.1.295 이상 필요

점수(1~5): 

## shanraisshan/claude-code-hooks

https://github.com/shanraisshan/claude-code-hooks

### 요약 A

이 문서는 Claude Code의 훅(Hooks) 기능을 설명하는 저장소로, 세션 시작, 도구 사용, 에이전트 응답 등 이벤트마다 소리가 재생되는 데모 훅을 소개합니다. 설치 방법은 Claude Code를 실행한 뒤 프롬프트를 보내는 것이며, 사전 요구 사항을 지키지 않으면 SessionStart 훅 오류가 발생할 수 있습니다. 또한 훅 종류가 추가된 변경 이력 표를 포함합니다.

- 쓰임새: 세션 시작, 도구 사용, 에이전트 응답 등 주요 이벤트에 소리 알림을 붙이기
- 쓰임새: 새로 추가된 훅 이벤트(예: PostToolBatch, PermissionDenied 등)를 변경 이력으로 확인하기
- 쓰임새: 여러 CLI(Codex CLI, Gemini CLI)의 훅 저장소와 비교 참고하기
- 요구사항: 사전 요구 사항(prerequisites)을 충족해야 하며, 그렇지 않으면 SessionStart:startup hook error가 발생함

점수(1~5): 

### 요약 B

Claude Code의 훅(hook) 기능을 소리 알림 등으로 시연하는 저장소 문서입니다. 세션 시작, 도구 사용, 에이전트 응답 등 이벤트 시점에 소리가 재생되며, 훅이 최초 4개에서 30개까지 추가된 변경 이력을 표로 정리하고 있습니다. 사전 요구 사항을 지키지 않으면 시작 시 SessionStart:startup hook 오류가 발생한다고 안내합니다.

- 쓰임새: 세션 시작, 도구 사용, 에이전트 응답 등 Claude Code 이벤트 발생 시 소리 알림 받기
- 쓰임새: Claude Code에 추가된 훅 종류와 도입 버전의 변경 이력 확인하기
- 쓰임새: /workflows:workflow-changelog 및 /workflows:workflow-add-hook 워크플로로 새 훅 확인 및 추가하기
- 요구사항: 문서에 사전 요구 사항(prerequisites)이 있다고 언급되지만 구체적인 내용은 본문에 나와 있지 않음
- 요구사항: 사전 요구 사항 미충족 시 시작할 때 SessionStart:startup hook 오류가 발생함

점수(1~5): 

## win4r/claude-code-hooks

https://github.com/win4r/claude-code-hooks

### 요약 A

Claude Code(Agent Teams 포함) 작업이 끝나면 Stop Hook이 자동 실행되어 결과를 latest.json에 기록하고, 지정한 채팅 그룹으로 알림을 보내며, AGI 메인 세션이 읽을 pending-wake.json 파일을 생성합니다. dispatch-claude-code.sh로 작업을 派발하고 ~/.claude/settings.json에 Stop/SessionEnd 훅을 등록하는 구조입니다. 30초 내 중복 실행은 .hook-lock 파일로 방지합니다.

- 쓰임새: Claude Code 작업 완료 결과를 채팅 그룹으로 자동 알림
- 쓰임새: Agent Teams 기반 대규모 작업(예: 테스트 리팩터링)을 백그라운드로 실행 후 결과 수집
- 쓰임새: AGI 메인 세션이 pending-wake.json을 통해 작업 완료를 감지
- 요구사항: Claude Code 설치 및 실행 환경
- 요구사항: openclaw CLI (openclaw message send로 채팅 그룹에 메시지 전송)
- 요구사항: claude_code_run.py 실행을 위한 Python 환경
- 요구사항: ~/.claude/hooks/notify-agi.sh 스크립트 배치 및 ~/.claude/settings.json에 훅 등록
- 요구사항: 채팅 그룹 ID (-g 옵션)

점수(1~5): 

### 요약 B

Claude Code(Agent Teams 포함)가 작업을 마치면 Stop Hook이 자동으로 실행되어 결과를 JSON 파일에 저장하고, 채팅 앱 그룹에 알림을 보내며, AGI 메인 세션이 읽을 pending-wake 파일을 작성하는 도구입니다. dispatch-claude-code.sh 스크립트로 작업을 한 번에 배포하고, ~/.claude/settings.json에 Stop 및 SessionEnd 훅을 등록해 사용합니다. .hook-lock 파일로 30초 내 중복 실행을 방지합니다.

- 쓰임새: 장시간 실행되는 Claude Code 작업이 끝났을 때 채팅 그룹으로 자동 알림 받기
- 쓰임새: Agent Teams로 대규모 리팩터링 작업을 맡기고 결과를 JSON 파일로 확인하기
- 쓰임새: AGI 메인 세션이 pending-wake 파일을 통해 작업 완료를 감지하고 후속 작업 진행하기
- 요구사항: Claude Code 설치 및 ~/.claude/settings.json에 Stop/SessionEnd 훅 등록 필요
- 요구사항: ~/.claude/hooks/notify-agi.sh 훅 스크립트 배치 필요
- 요구사항: dispatch-claude-code.sh와 claude_code_run.py(PTY 러너) 스크립트 필요
- 요구사항: 채팅 앱 알림 전송을 위한 openclaw message send 명령 사용
- 요구사항: Python 실행 환경 필요(claude_code_run.py 실행용)

점수(1~5): 

## BotchetDig/workout-gate

https://github.com/BotchetDig/workout-gate

### 요약 A

Workout Gate는 Claude Code와 Codex의 UserPromptSubmit 훅으로, 웹캠이 실시간으로 세는 푸시업이나 스쿼트를 마치기 전까지 프롬프트를 막는 도구입니다. 랜덤 횟수, 세션을 넘어 유지되는 운동 부채, 연속 기록 통계, 세 가지 트리거 모드(프롬프트 횟수·시간·확률)를 제공합니다. 웹캠이 없거나 오류가 나면 프롬프트를 통과시키는 fail-open 방식이며, `workout off` 등 잠금 방지 장치도 있습니다.

- 쓰임새: AI 프롬프트를 쓸 때마다 푸시업·스쿼트를 하게 해서 코딩 중 운동 습관 만들기
- 쓰임새: 프리셋(chill/demo/hardcore)이나 빈도·시간·확률 설정으로 챌린지 강도 조절하기
- 쓰임새: 상태 표시줄에 오늘의 운동 횟수와 연속 일수를 표시하거나, detector.py에 새 운동 종목을 추가해 확장하기
- 요구사항: Python 3.9~3.13 (macOS 시스템 Python 3.9 포함)
- 요구사항: 웹캠 및 인터넷 연결 (첫 실행 시 MediaPipe/OpenCV와 약 9MB 포즈 모델 다운로드)
- 요구사항: 플러그인의 자동 온보딩은 macOS 기준 (Linux/Windows는 bootstrap.sh를 수동 실행)
- 요구사항: PATH에 git과 python3 필요

점수(1~5): 

### 요약 B

Workout Gate는 Claude Code와 Codex에서 프롬프트 입력 시 웹캠으로 푸시업이나 스쿼트를 수행해야 프롬프트가 전달되도록 막는 훅 플러그인입니다. 무작위 반복 횟수와 세션 간 유지되는 부채, 연속 기록 통계, 세 가지 트리거 모드를 제공합니다. 중단 시 부채는 디스크에 저장되며, 웹캠이나 의존성 문제 등 오류 발생 시에는 프롬프트가 통과되도록 설계되었습니다.

- 쓰임새: 프롬프트를 보내기 전 운동을 강제해 AI 사용 중 건강한 습관을 유지하기
- 쓰임새: Claude Code와 Codex 사용량을 함께 관리하고 공유 부채로 우회를 막기
- 쓰임새: 상태표시줄에 오늘의 반복 횟수와 연속 기록을 표시해 동기 부여하기
- 요구사항: Python 3.9–3.13 (macOS 시스템 Python 3.9 포함)
- 요구사항: 웹캠과 인터넷 연결 (최초 실행 시 MediaPipe/OpenCV 및 약 9 MB 포즈 모델 다운로드)
- 요구사항: macOS에서는 자동 온보딩 지원, Linux/Windows에서는 bootstrap.sh를 수동 실행
- 요구사항: git 및 python3가 PATH에 있어야 함

점수(1~5): 

## cso1z/claude-ip-guard

https://github.com/cso1z/claude-ip-guard

### 요약 A

claude-ip-guard는 Claude Code에서 IP 지리적 위치 이상으로 인한 계정 차단을 막는 Hook 플러그인입니다. 매 요청의 출구 IP를 검사해 제한 국가면 차단하고, 새 IP에는 빈도에 따라 단계별 경고를 주며 검사 실패 시에는 요청을 통과시킵니다. SessionStart와 UserPromptSubmit 훅에 연결되어 동작합니다.

- 쓰임새: 제한 국가에서 접속될 때 Claude Code 요청을 차단해 계정 제재를 예방
- 쓰임새: 최근 30일 내 새 IP 출현 빈도에 따라 주의·경고·심각 단계의 소프트 차단 안내
- 쓰임새: 프록시·VPN 분류 환경에서도 오탐 없이 네트워크 상태를 점검
- 요구사항: bash, curl, python3(또는 python) 필요
- 요구사항: 지원 환경: macOS, Linux, WSL, Windows(Git Bash)

점수(1~5): 

### 요약 B

claude-ip-guard는 IP 지리적 위치 이상으로 Claude Code 계정이 차단되는 것을 막기 위한 Hook 플러그인입니다. SessionStart와 UserPromptSubmit 훅으로 요청마다 출구 IP를 검사해 제한 국가의 IP는 차단하고, 새 IP는 최근 30일 내 서로 다른 IP 수에 따라 단계별 경고(주의/경고/심각 경고)를 줍니다. 프록시·VPN 환경은 자동 인식하고, 네트워크 오류로 검사에 실패하면 차단하지 않고 통과시킵니다.

- 쓰임새: 제한 국가 IP에서 Claude Code 요청이 나가는 것을 사전에 차단
- 쓰임새: 잦은 IP 변경을 단계별 경고로 알려 네트워크 환경의 안정성을 점검
- 쓰임새: 전역 또는 프로젝트 단위로 설치해 VPN·프록시 사용 시 계정 차단 위험을 관리
- 요구사항: bash, curl, python3(또는 python)
- 요구사항: 지원 환경: macOS, Linux, WSL, Windows(Git Bash)

점수(1~5): 

## Fluff421/custom-claude-skills

https://github.com/Fluff421/custom-claude-skills

### 요약 A

(INSUFFICIENT: 정보 부족)

점수(1~5): 

### 요약 B

(INSUFFICIENT: 정보 부족)

점수(1~5): 

## Skywork1234/claude-skills

https://github.com/Skywork1234/claude-skills

### 요약 A

이 저장소는 Claude Code 개인 스킬(~/.claude/skills/)을 여러 머신 간에 git으로 동기화하기 위한 용도입니다. 새 머신에서는 저장소를 클론하고, 기존 스킬이 있는 머신에서는 git 초기화 후 원격에 푸시하는 방법을 안내합니다. 현재 포함된 스킬은 testcase-to-robot 하나입니다.

- 쓰임새: 새 머신에 개인 Claude Code 스킬 설정 및 동기화
- 쓰임새: 기존 스킬 디렉터리를 git 저장소로 등록해 원격에 백업
- 쓰임새: testcase-to-robot: 평문 테스트 케이스를 Robot Framework + Appium 테스트로 변환·실행하고 PR 생성

점수(1~5): 

### 요약 B

claude-skills는 Claude Code의 개인 스킬 디렉터리(~/.claude/skills/)를 Git 저장소로 관리해 여러 기기에서 동기화하는 저장소입니다. 현재 포함된 스킬 testcase-to-robot은 일반 언어로 작성된 테스트 케이스(채팅, Excel/CSV, 문서)를 Robot Framework + Appium 테스트로 변환하고, 실행한 뒤 PR까지 열어 줍니다. 코드를 작성하지 않는 테스터를 위해 만들어졌으며 태국어 가이드가 포함되어 있습니다.

- 쓰임새: 여러 컴퓨터 간에 Claude Code 개인 스킬을 git clone/pull/push로 동기화
- 쓰임새: 비개발자 테스터가 작성한 자연어 테스트 케이스를 Robot Framework + Appium 테스트 코드로 자동 변환
- 쓰임새: 변환된 테스트를 QA 저장소에 맞게 실행하고 PR로 제출
- 요구사항: Git 설치 및 GitHub SSH 접근 설정(git@github.com 주소 사용)
- 요구사항: Claude Code 스킬 디렉터리(~/.claude/skills/)

점수(1~5): 

## michaelmarconi/marketplace

https://github.com/michaelmarconi/marketplace

### 요약 A

Michael Marconi가 제공하는 Claude Code 플러그인 카탈로그(마켓플레이스)입니다. 한 번 추가하면 목록에 있는 플러그인을 설치할 수 있으며, 현재는 코딩 에이전트로 소프트웨어를 엄밀하게 만드는 에이전틱 엔지니어링용 스킬 모음인 `agentic` 플러그인이 등록되어 있습니다. 각 플러그인은 별도 저장소에서 문서와 이슈를 관리합니다.

- 쓰임새: Claude Code에 마켓플레이스를 등록해 Michael Marconi의 플러그인을 한곳에서 설치
- 쓰임새: `agentic` 플러그인으로 코딩 에이전트 기반 에이전틱 엔지니어링 스킬 활용
- 쓰임새: Claude Code 내부 슬래시 명령으로 마켓플레이스 추가 및 플러그인 설치
- 요구사항: Claude Code 설치 필요

점수(1~5): 

### 요약 B

Michael Marconi가 만든 Claude Code 플러그인 카탈로그 마켓플레이스입니다. 한 번 추가하면 목록에 있는 플러그인을 설치할 수 있습니다. 현재 목록에는 coding agent로 엔지니어링 원칙을 지키며 소프트웨어를 만드는 Agentic Engineering 스킬을 담은 agentic 플러그인이 있습니다.

- 쓰임새: 마켓플레이스를 한 번 추가해 카탈로그의 플러그인을 설치하기
- 쓰임새: agentic 플러그인으로 coding agent를 활용한 Agentic Engineering 스킬 사용하기
- 쓰임새: 플러그인별 문서와 이슈는 각 플러그인의 저장소에서 확인하기

점수(1~5): 

## KangRyun/jasoseo-plugin

https://github.com/KangRyun/jasoseo-plugin

### 요약 A

jasoseo는 자기소개서 작성을 기업 조사부터 초안 작성, 글자 수 조정, 전문가 리뷰, 다듬기, 최종 검증까지 8단계로 자동화하는 Claude Code 플러그인입니다. 특히 여러 회사에 동시에 지원하는 신입·인턴을 위해 소재 중복, 경험 과장, 글자 수 미달·초과, 문항 누락 같은 반복 실수를 막도록 설계되었습니다. 이력서에 있는 사실만 사용하며, 실제 지원 폼 자동 제출은 하지 않습니다.

- 쓰임새: 여러 회사에 동시에 지원할 때 자소서 소재 중복과 문항 누락을 자동으로 점검
- 쓰임새: 문항별 글자 수를 실측해 제한의 95%에 맞추고 회사별 폴더를 마감일과 함께 정리
- 쓰임새: 이력서 사실만 바탕으로 한 자소서 초안 작성과 인사 담당자 관점의 리뷰
- 요구사항: Claude Code가 설치되어 있어야 함
- 요구사항: 본인 이력서를 텍스트(마크다운, 이력서.md)로 정리한 파일이 필요함
- 요구사항: 선택 사항으로 PROFILE.md 파일을 작성할 수 있음
- 요구사항: Codex에서 사용할 경우 Codex Skills 기능과 SKILL.md 포맷을 사용함

점수(1~5): 

### 요약 B

jasoseo는 기업 조사부터 문항 분석, 초안 작성, 글자 수 조정, 전문가 리뷰, 다듬기, 최종 검증까지 자기소개서 작성을 8단계로 자동화하는 Claude Code 플러그인입니다. 이력서.md에 있는 사실만 소재로 쓰고, 소재 중복·경험 과장·글자 수 오류·문항 누락을 잡아내며, 여러 회사를 병렬로 처리하고 회사별 폴더에 마감일을 붙여 정리합니다. 실제 지원 폼에 자동 제출하지는 않으며, Codex(OpenAI)에서는 스킬 폴더를 복사해 사용할 수 있습니다.

- 쓰임새: 여러 회사에 동시에 지원하는 신입·인턴 지원자가 회사별 자소서를 병렬로 작성할 때
- 쓰임새: 이력서에 근거한 사실 대조로 경험 과장과 소재 중복을 걸러내며 초안을 쓸 때
- 쓰임새: 문항별 글자 수를 제한의 95%로 맞추고 문체와 가독성을 합격작 분포 기준으로 검사할 때
- 요구사항: Claude Code 설치 필요
- 요구사항: 본인 이력서를 정리한 텍스트 파일 이력서.md 필수 (학력·경력·프로젝트·수상·스킬 등 사실)
- 요구사항: PROFILE.md는 선택이지만 권장 (이력서에 없지만 자소서에 쓸 수 있는 정보)
- 요구사항: 지원 준비용 작업 폴더를 만들고 그 안에서 Claude Code 실행
- 요구사항: 회사명과 직무를 모두 입력해야 함 (직무가 없으면 Claude가 되물음)
- 요구사항: 글자 수 검증 스크립트(verify.py, style_check.py)는 Python으로 실행됨
- 요구사항: Codex에서 사용하려면 스킬 폴더를 ~/.agents/skills에 복사해야 하며, 경로는 버전에 따라 다를 수 있음

점수(1~5): 

## amondnet/yoonmoon

https://github.com/amondnet/yoonmoon

### 요약 A

yoonmoon은 한글 글의 AI 티·번역투·맞춤법 문제를 다듬고 문체를 바꾸며 AI 작성 여부를 판별하는 Claude Code 플러그인이다. 전과정 풀코스(polish-all), 윤문(humanize), 번역투 교정(translate-polish), 교정·교열(proofread), 문체 변환(restyle), 탐지(detect) 여섯 스킬로 목적별로 나뉘어 있다. 내용(고유명사·수치·주장)은 보존하는 것을 원칙으로 한다.

- 쓰임새: ChatGPT·Claude 등이 쓴 한국어 글의 AI 티(번역투, 피동 남용, 상투적 표현 등)를 사람처럼 윤문
- 쓰임새: 번역서·MT 결과의 번역투를 교정하고 맞춤법·띄어쓰기 등 객관적 오류를 바로잡기
- 쓰임새: 격식·매체에 맞게 문체·톤을 바꾸거나 글이 AI가 작성되었을 가능성을 진단
- 요구사항: Claude Code 환경에서 플러그인으로 설치해 사용 (문서에 별도 런타임·API 키 요구 사항은 명시되지 않음)

점수(1~5): 

### 요약 B

yoonmoon(윤문)은 한글 글을 사람처럼 윤문하고, 번역투와 맞춤법을 교정하며, 문체를 변환하고, AI 작성 여부를 판별하는 Claude Code 플러그인입니다. 풀코스(polish-all), 윤문(humanize), 번역투 교정(translate-polish), 교정·교열(proofread), 문체 변환(restyle), 탐지(detect)의 여섯 스킬로 구성되며 description으로 자동 트리거됩니다. 고유명사·수치·인용·날짜 등 내용은 보존하며 11대 AI 티 분류와 8대 번역투 유형을 근거와 함께 제시합니다.

- 쓰임새: ChatGPT·Claude·Gemini 등이 쓴 한국어 글의 번역투, 피동 남용, 상투적 표현 같은 AI 티를 제거해 자연스럽게 윤문
- 쓰임새: 번역서·기계번역 결과의 번역체를 교정하고 맞춤법·띄어쓰기 등 객관적 오류를 바로잡기
- 쓰임새: 격식·매체에 맞춰 문체를 변환하거나(예: 하십시오체 비즈니스 이메일) 글의 AI 작성 가능성을 진단

점수(1~5): 
