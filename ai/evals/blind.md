# 한국어 요약 품질 블라인드 채점 (1~5점)

## jarrodwatts/claude-hud

https://github.com/jarrodwatts/claude-hud

### 요약 A

Claude HUD는 Claude Code 입력창 아래에 컨텍스트 사용량, 사용량 제한(rate limit), 활성 도구, 실행 중인 에이전트, 할 일 진행 상황을 항상 표시해 주는 플러그인입니다. 설치 후 /hud 명령이나 Claude에게 요청하는 방식으로 레이아웃과 옵션을 바꾸고, 문제 해결 및 버그 리포트 작성까지 할 수 있습니다. HUD 로직은 Node의 권한 모델로 제한된 프로세스에서 실행됩니다.

- 쓰임새: 컨텍스트 사용량과 구독 사용량 제한을 실시간으로 확인하며 세션 관리
- 쓰임새: 실행 중인 도구, 에이전트, 할 일 진행 상황을 한눈에 모니터링
- 쓰임새: /hud로 표시 항목과 레이아웃을 대화형으로 변경하거나 문제 진단 및 버그 리포트 작성
- 요구사항: Claude Code v2.1.260 이상
- 요구사항: Node.js 22.18 이상 (Bun으로 HUD를 시작할 수 있으나 실제로는 Node에서 실행됨)

점수(1~5): 3

### 요약 B

claude-hud는 Claude Code 세션 하단에 컨텍스트 사용량, 속도 제한, 실행 중인 도구와 에이전트, 할 일 진행 상황을 항상 표시하는 플러그인입니다. /hud 명령으로 설정을 점검하고 상태 줄을 HUD로 연결하며, 설정 변경·되돌리기·버그 보고도 지원합니다. 보안을 위해 HUD 로직은 권한이 제한된 Node 프로세스에서 실행됩니다.

- 쓰임새: 컨텍스트 사용량과 구독 속도 제한을 입력창 아래에서 실시간으로 확인
- 쓰임새: 실행 중인 도구, 에이전트, 할 일 진행률을 한눈에 모니터링
- 쓰임새: /hud 명령으로 레이아웃 등 설정을 대화형으로 변경하고 문제를 진단·보고
- 요구사항: Claude Code v2.1.260 이상
- 요구사항: Node.js 22.18 이상 (Bun으로 HUD를 시작할 수 있으나 실행은 Node에서 수행)

점수(1~5): 4

## tamaratran/fast-jev-compaction

https://github.com/tamaratran/fast-jev-compaction

### 요약 A

fast-jev-compaction은 Claude Code의 기본 컴팩션 요약을 대체하는 플러그인이자 npm 라이브러리입니다. 모든 도구 호출과 결과를 Jev에 한 번의 빠른 요청으로 점수화해 오래된 것은 삭제하거나 잘라내고, 남기는 내용은 원문 그대로 유지하며 요약으로 다시 쓰지 않습니다. Jev 실패나 키 누락, 히스토리가 맞지 않는 경우에는 예외를 던지고 호출자나 훅이 기본 요약으로 폴백합니다.

- 쓰임새: /compact 및 자동 컴팩션 시 파일 경로, 정확한 에러, 제약 조건, 명령어 같은 정보를 손실 없이 보존하면서 컨텍스트 줄이기
- 쓰임새: npm 라이브러리로 메시지 배열에 compactMessages를 적용해 불필요한 도구 호출과 결과 제거하기
- 쓰임새: 긴 세션에서 오래된 도구 결과를 앞부분만 남기고 잘라 토큰 사용량 줄이기
- 요구사항: TYPESAFE_API_KEY (환경 변수 또는 플러그인 옵션의 API 키)
- 요구사항: Node.js 및 npm 환경
- 요구사항: Claude Code (플러그인 설치 후 재시작 또는 /reload-plugins 필요)
- 요구사항: 체크아웃에서 직접 실행 시 CLAUDE_CODE_ENABLE_FUNCTION_HOOKS=1 설정
- 요구사항: 애니메이션 데모는 macOS 필요 (SwiftUI 앱)

점수(1~5): 3

### 요약 B

fast-jev-compaction은 Claude Code의 내장 컴팩션 요약을 Jev 판단 기반의 원본 메시지 정리로 대체하는 플러그인이자 npm 라이브러리입니다. 도구 호출과 결과만 Jev의 판단으로 삭제하거나 잘라내며, 사용자와 어시스턴트의 텍스트는 원문 그대로 순서대로 유지됩니다. 요약문을 새로 만들지 않아 파일 경로나 오류 메시지 같은 정보가 사라지지 않습니다.

- 쓰임새: Claude Code의 /compact 및 자동 컴팩션을 요약 대신 원본 기반 가지치기로 대체
- 쓰임새: 요약 과정에서 파일 경로, 정확한 오류, 제약 조건 등이 손실되는 문제 방지
- 쓰임새: npm 라이브러리로 compactMessages를 호출해 메시지 목록을 직접 정리
- 요구사항: TYPESAFE_API_KEY 환경 변수(Jev API 키)
- 요구사항: Jev 요청 한도 32k 이내에서 동작 (maxRequestTokens 기본값 30k)
- 요구사항: Claude Code 플러그인 사용 시 Claude Code 재시작 또는 /reload-plugins 실행
- 요구사항: 데모 실행 시 TypeSafe 네트워크 접근 필요, 애니메이션 데모는 macOS 전용

점수(1~5): 4

## agenticnotetaking/arscontexta

https://github.com/agenticnotetaking/arscontexta

### 요약 A

Ars Contexta는 대화를 통해 사용자의 도메인과 작업 방식을 파악하여 폴더 구조, 컨텍스트 파일, 처리 파이프라인, 훅, 네비게이션 맵, 노트 템플릿을 자동 생성하는 Claude Code 플러그인입니다. 생성된 시스템은 마크다운 파일과 위키 링크로 연결된 지식 그래프를 만들며, 249개의 연구 주장으로 설정 결정을 뒷받침합니다. 설치 후 /arscontexta:setup으로 약 20분간 대화형 설정을 진행합니다.

- 쓰임새: 에이전트가 세션마다 초기화되지 않도록 지속적인 사고 시스템(두 번째 뇌) 구축
- 쓰임새: 학술 연구, 문헌 검토, 종합 작업을 위한 원자적 주장 및 MOC 기반 지식 관리
- 쓰임새: 개인 기록, 목표 추적, 관계 관리를 위한 성찰형 노트 시스템 구성
- 요구사항: Claude Code v1.0.33 이상
- 요구사항: tree 명령어 (워크스페이스 구조 주입에 필요)
- 요구사항: ripgrep (rg) (YAML 쿼리 및 스키마 검증에 필요)
- 요구사항: qmd (선택 사항, 시맨틱 검색용; npm 또는 bun으로 설치)

점수(1~5): 4

### 요약 B

Ars Contexta는 사용자와의 대화를 통해 폴더 구조, 컨텍스트 파일, 처리 파이프라인, 훅, 탐색 지도(MOC), 노트 템플릿 등 개인 지식 시스템 전체를 생성하는 Claude Code 플러그인입니다. 249개의 연구 주장에 근거해 도메인에 맞는 구조를 도출하며, 위키 링크로 연결된 일반 마크다운 파일로 구성되어 별도의 데이터베이스나 클라우드가 필요 없습니다. 설치 후 /arscontexta:setup으로 약 20분간 온보딩을 진행하면 시스템이 생성됩니다.

- 쓰임새: 학술 연구, 문헌 검토, 종합을 위한 원자적 주장 및 인용 추적 지식 베이스 구축
- 쓰임새: 일상 관리, 저널링, 인간관계 관리를 위한 개인 성찰 노트 시스템
- 쓰임새: 실험, 반복, 빠른 프로토타이핑을 위한 가벼운 구조의 빠른 캡처 환경
- 요구사항: Claude Code v1.0.33 이상 (필수, 플러그인 호스트)
- 요구사항: tree (필수, 워크스페이스 구조 주입용)
- 요구사항: ripgrep(rg) (필수, YAML 쿼리 및 스키마 검증용)
- 요구사항: qmd (선택, 시맨틱 검색용이며 npm 또는 bun으로 설치)
- 요구사항: 설치 및 setup 후 Claude Code 재시작 필요, 설정 과정은 약 20분이 걸리며 토큰 소모가 큼

점수(1~5): 3

## EpicGames/unreal-engine-skills-for-claude-code-plugin

https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin

### 요약 A

Claude Code에서 MCP를 통해 Unreal Editor를 직접 제어하게 해주는 플러그인입니다. ToolsetRegistry를 통해 노출되는 30개 이상의 툴셋(액터, 블루프린트, 머티리얼, Niagara, Control Rig, Sequencer 등)과 `unreal-mcp` 스킬, 그리고 UE 프로젝트 컨텍스트를 주입하는 SessionStart 훅을 제공합니다. 실행 중인 에디터에 광범위한 접근 권한을 주므로 보안과 소스 컨트롤 관리에 주의해야 합니다.

- 쓰임새: 액터 생성·변환·삭제와 블루프린트 그래프 편집, 머티리얼·Niagara·UMG 위젯 제작 등 에디터 작업을 Claude로 자동화
- 쓰임새: Level Sequence 키프레임 편집, Control Rig 구성, 에셋 검색·이동·복제 등 콘텐츠 관리
- 쓰임새: C++ 자동화 테스트 탐색·실행과 결과 확인, 스크린샷·로그 점검 등 에디터 검사
- 요구사항: Unreal Editor에 ModelContextProtocol 및 AllToolsets 플러그인 활성화 (AllToolsets가 없으면 서버가 툴을 노출하지 않음)
- 요구사항: 도구 실행을 위해 에디터가 실행 중이고 MCP 서버가 시작되어 있어야 함 (ModelContextProtocol.StartServer 실행 또는 bAutoStartServer 활성화)
- 요구사항: SessionStart 훅을 위해 PATH에 bash 필요 (macOS·Linux는 기본 지원, Windows는 Git Bash 또는 WSL 필요)
- 요구사항: 기본 포트 8000, URL 경로 /mcp 사용 (포트 사용 중이면 다른 포트로 서버 시작)
- 요구사항: 정적 .mcp.json이 포함되어 있지 않으므로 에디터 콘솔에서 클라이언트 설정을 생성해야 함

점수(1~5): 4

### 요약 B

이 플러그인은 MCP를 통해 Claude Code에서 Unreal Editor를 직접 제어할 수 있게 해주며, ToolsetRegistry 기반으로 액터, 블루프린트, 머티리얼, Niagara, Sequencer, 위젯, GAS, 자동화 테스트 등 30개 이상의 툴셋에 걸친 수백 개의 도구를 노출합니다. unreal-mcp 스킬과 SessionStart 훅(Unreal 프로젝트 컨텍스트 주입)을 포함합니다. 편집기가 실행 중이고 MCP 서버가 시작되어 있어야 도구가 동작하며, 보안상 임의 Python 실행과 권한 우회 옵션에 주의가 필요합니다.

- 쓰임새: Claude Code에서 자연어로 레벨의 액터를 조회·생성·수정하기 (예: 현재 레벨의 모든 액터 나열)
- 쓰임새: 블루프린트 그래프 편집, 머티리얼 작성, Sequencer 시퀀스 및 Niagara 시스템 제작 등 에디터 작업 자동화
- 쓰임새: C++ 자동화 테스트 탐색·실행 및 결과 확인, 에디터 로그 조회와 스크린샷 촬영
- 요구사항: Unreal Editor 설치 및 ModelContextProtocol, AllToolsets 플러그인 활성화 (AllToolsets가 있어야 도구가 노출됨)
- 요구사항: 도구 실행 시 Unreal Editor가 실행 중이고 MCP 서버가 시작되어 있어야 함 (기본 포트 8000, 경로 /mcp)
- 요구사항: SessionStart 훅 실행을 위해 macOS/Linux 또는 Windows의 Git Bash/WSL 등 PATH 상의 bash 필요
- 요구사항: 선택 사항: 엔진 빌드에 포함된 unreal_mcp_proxy 실행 파일 (Engine/Plugins/Experimental/ModelContextProtocol/Extras/Proxy)

점수(1~5): 3

## roboco-io/plugins

https://github.com/roboco-io/plugins

### 요약 A

Claude Code에서 /plugin 명령으로 설치할 수 있는 플러그인 모음으로, Development, Security, Workflow, Documentation, Memory 카테고리에 걸쳐 코드 리뷰, AWS Well-Architected 리뷰, 프로젝트 의도 문서화, 위키 컴파일, 세션 간 컨텍스트 영속성 등 다양한 스킬과 플러그인을 제공합니다. 설치는 Marketplace 등록 후 설치, 대화형 UI 사용, 로컬 경로 등록의 세 가지 방법으로 할 수 있습니다. 설치된 스킬은 관련 작업을 요청하면 자동으로 활성화됩니다.

- 쓰임새: 보안·성능·유지보수성 관점의 코드 리뷰 및 OWASP Top 10 기반 보안 취약점 검토
- 쓰임새: AWS Well-Architected Framework 기준의 인프라 아키텍처 리뷰
- 쓰임새: 프로젝트 문서를 컴파일 위키로 유지하고 Ralph Loop 기반 세션 간 컨텍스트를 관리

점수(1~5): 3

### 요약 B

roboco-io/plugins는 Claude Code에서 /plugin 명령으로 설치해 사용하는 플러그인 모음입니다. Development, Security, Workflow, Documentation, Memory 카테고리로 코드 리뷰, API 설계, 테스트 생성, OWASP 및 AWS Well-Architected 리뷰, 프로젝트 의도 문서화, 위키 컴파일, 세션 간 컨텍스트 유지 등의 스킬을 제공합니다. 설치된 스킬은 자동 활성화되어 관련 작업을 요청하면 Claude가 해당 스킬을 사용합니다.

- 쓰임새: 코드 리뷰, API 설계, 테스트 생성, 다이어그램 작성 등 개발 작업 지원
- 쓰임새: OWASP Top 10 기반 보안 검토 및 AWS Well-Architected Framework 리뷰
- 쓰임새: INTENT.md 기반 프로젝트 의도 관리, LLM 위키 구축, 세션 간 컨텍스트 영속성 관리
- 요구사항: Claude Code 필요 (/plugin 명령 사용)
- 요구사항: 로컬 설치 시 git 필요

점수(1~5): 5

## SimoneAvogadro/android-reverse-engineering-skill

https://github.com/SimoneAvogadro/android-reverse-engineering-skill

### 요약 A

APK, XAPK, JAR, AAR 파일을 디컴파일하고 Retrofit, OkHttp, Ktor, Apollo(GraphQL) 등에서 사용하는 HTTP API 엔드포인트, 하드코딩된 URL, 인증 패턴을 추출하는 Claude Code 스킬입니다. R8 난독화된 Kotlin 바이너리에서 원래 클래스 이름을 복원하는 기능도 제공합니다.

- 쓰임새: 원본 소스 코드 없이 Android 앱이 사용하는 HTTP API를 문서화하고 재현하기
- 쓰임새: R8 난독화된 Kotlin/KMP 앱에서 Repository, ViewModel, UseCase 등 원래 클래스 이름 찾기
- 쓰임새: Activity에서 ViewModel, Repository를 거쳐 HTTP 호출까지 이어지는 호출 흐름 추적하기
- 요구사항: Java JDK 17 이상 (필수)
- 요구사항: jadx CLI (필수)
- 요구사항: Vineflower 또는 Fernflower (선택, 복잡한 Java 코드에 대해 더 나은 출력)
- 요구사항: dex2jar (선택, APK/DEX 파일에 Fernflower를 사용할 때 필요)

점수(1~5): 4

### 요약 B

APK/XAPK/JAR/AAR 파일을 디컴파일하고 앱이 사용하는 HTTP API(Retrofit 엔드포인트, OkHttp 호출, 하드코딩된 URL, 인증 패턴 등)를 추출하는 Claude Code 스킬입니다. R8으로 난독화된 Kotlin 앱에서 Kotlin 메타데이터를 이용해 원래 클래스 이름을 복원하고, Ktor, Apollo(GraphQL), Koin 같은 최신 스택도 지원합니다. 디컴파일 전 프레임워크·HTTP 스택·난독화 수준을 파악하는 Phase 0 핑거프린팅과 호출 흐름 추적 기능도 제공합니다.

- 쓰임새: 원본 소스 코드 없이 Android 앱의 HTTP API 엔드포인트와 인증 방식을 문서화하고 재현하기
- 쓰임새: R8 난독화된 Kotlin/KMP 앱에서 Repository, ViewModel, UseCase 등의 원래 클래스 이름을 복원해 분석하기
- 쓰임새: 보안 연구, 악성코드 분석, CTF 등 합법적인 목적으로 APK나 AAR 라이브러리의 구조와 호출 흐름 분석하기
- 요구사항: Java JDK 17 이상 (필수)
- 요구사항: jadx CLI (필수)
- 요구사항: Vineflower 또는 Fernflower (선택, 복잡한 Java 코드에서 더 나은 결과)
- 요구사항: dex2jar (선택, APK/DEX 파일에서 Fernflower를 사용할 때 필요)

점수(1~5): 4

## danyuchn/asd-ste100-skill

https://github.com/danyuchn/asd-ste100-skill

### 요약 A

asd-ste100-skill은 모호하고 복잡한 영어 문장을 항공·방위 산업의 통제 언어 표준인 ASD-STE100 단순화 기술 영어로 다시 써 주는 Claude Code 스킬입니다. 사람의 확인 없이 다른 에이전트의 출력, 도구 설명, 오류 메시지, 에이전트 간 지시문을 해석해야 하는 AI 에이전트를 독자로 상정하며, 원문의 사실·조건·범위 한정어를 빠뜨리지 않고 문장을 재작성합니다. 구조 규칙을 검사하는 결정론적 린터(scripts/ste-lint.py)도 포함하지만, 의미 보존 여부는 검증하지 않고 ASD 공식 승인 사전도 포함하지 않습니다.

- 쓰임새: 도구/함수 설명과 오류 메시지를 에이전트가 오해하지 않도록 명확하게 재작성
- 쓰임새: 에이전트 간 메시지, 시스템 프롬프트, 인터-에이전트 지시문의 모호성 제거
- 쓰임새: README나 PR 설명 같은 설명문을 STE 스타일(문장 규율 유지)로 정리
- 요구사항: Claude Code 환경
- 요구사항: npx skills CLI 사용 시 Node.js/npx 필요 (문서에 명시적 버전 언급은 없음)
- 요구사항: git clone 설치 시 Git 필요
- 요구사항: 린터 실행 시 Python 필요
- 요구사항: skills CLI는 익명 설치 텔레메트리를 전송하며 DISABLE_TELEMETRY=1로 비활성화 가능

점수(1~5): 5

### 요약 B

이 스킬은 에이전트 출력, 도구 설명, 오류 메시지, 에이전트 간 지시문처럼 사람의 추가 설명 없이 기계가 파싱하는 영어 텍스트를 ASD-STE100 Simplified Technical English 규칙에 맞춰 모호함을 줄여 다시 씁니다. 구조적 규칙은 린터로 검사하며, 문장의 의미나 요구 강도가 보존되었는지는 검증하지 않습니다. ASD 공식 사전은 재배포되지 않으므로 원칙만 적용합니다.

- 쓰임새: 에이전트 간 지시문이나 도구·함수 설명을 모호함 없이 다시 작성하기
- 쓰임새: 에이전트가 오해하기 쉬운 오류 메시지를 명확하게 고치기
- 쓰임새: 절차나 시스템 프롬프트의 영어 문장을 한 문장에 한 지시로 단순화하기

점수(1~5): 3

## zarazhangrui/codebase-to-course

https://github.com/zarazhangrui/codebase-to-course

### 요약 A

Claude Code 스킬 codebase-to-course는 어떤 코드베이스든 스크롤 기반 내비게이션, 애니메이션 시각화, 퀴즈, 코드와 평이한 설명을 나란히 보여주는 단일 HTML 코스로 변환합니다. 결과물은 외부 의존성 없이 오프라인에서 동작하며, 주로 AI 도구로 소프트웨어를 만드는 바이브 코더를 대상으로 합니다.

- 쓰임새: AI 코딩 도구에 더 나은 아키텍처 결정을 내리도록 방향을 잡기 위해 코드 동작 원리를 이해
- 쓰임새: AI가 만든 코드의 환각이나 잘못된 패턴을 발견하고, 버그 루프에서 벗어나 디버깅하기 위해 활용
- 쓰임새: 엔지니어와 대화할 때 용어를 따라갈 수 있도록 프로젝트 구조를 학습
- 요구사항: Claude Code 환경 필요
- 요구사항: 결과물은 단일 HTML 파일로 외부 의존성이나 별도 설정이 필요 없음

점수(1~5): 

### 요약 B

codebase-to-course는 어떤 코드베이스든 스크롤 기반의 인터랙티브 단일 HTML 강의로 변환해 주는 Claude Code 스킬입니다. 코드와 쉬운 영어 설명의 나란히 보기, 애니메이션 시각화, 응용형 퀴즈, 용어 툴팁을 포함하며 의존성 없이 오프라인에서 동작합니다. AI 도구로 코딩하는 "바이브 코더"가 코드의 작동 원리를 이해하도록 돕는 것이 목적입니다.

- 쓰임새: 직접 만들었거나 GitHub에서 찾은 프로젝트가 내부적으로 어떻게 동작하는지 학습
- 쓰임새: AI 코딩 도구를 더 잘 다루기 위해 아키텍처 결정, AI의 오류와 환각 탐지, 버그 루프 디버깅 능력 키우기
- 쓰임새: 엔지니어와 소통할 때 필요한 코드베이스 이해도 높이기
- 요구사항: Claude Code
- 요구사항: `codebase-to-course` 폴더를 `~/.claude/skills/`에 복사
- 요구사항: 강의로 만들 프로젝트를 Claude Code에서 열어야 함

점수(1~5): 

## chaseai-yt/claudex-loop

https://github.com/chaseai-yt/claudex-loop

### 요약 A

claudex-loop는 Claude Code와 Codex를 함께 사용해, 한쪽 모델이 작성한 계획을 다른 쪽 제공자가 독립적으로 검토하고 구현 후에도 새 세션에서 최종 코드를 점검하는 개발 워크플로 스킬입니다. 요구사항 정리, 계획 검토, 구현, 최종 검사를 반복 횟수 제한 안에서 진행하며 PLAN.md와 PLAN-REVIEW-LOG.md에 결정과 근거를 기록합니다. 같은 저장소에는 모델 추천·일회성 위임용 claudex-route와 호환 명령(codex-review, codex-build)도 포함되어 있습니다.

- 쓰임새: 구현 전에 다른 제공자의 모델에게 계획을 독립적으로 검토받고 싶을 때
- 쓰임새: 계획 수립부터 구현, 최종 코드 점검까지 교차 검증 워크플로로 진행할 때
- 쓰임새: 특정 작업을 어떤 모델이 맡는 것이 적합한지 추천받거나 한 번만 위임하고 싶을 때(claudex-route)
- 요구사항: 전체 교차 제공자 워크플로에는 Codex CLI와 Claude Code CLI 둘 다 설치 및 인증되어 있어야 함
- 요구사항: Python 3.10 이상 필요(공유 어댑터 실행용)
- 요구사항: 런타임 pip 패키지나 별도 API 키는 필요하지 않음
- 요구사항: claudex-route는 독립형이며 Python이 필요 없고, 위임 실행 시에만 선택한 CLI와 계정 접근이 필요함
- 요구사항: 위임된 빌드는 깨끗한 체크아웃이 필요함
- 요구사항: 호환 명령(codex-review, codex-build)은 claudex-loop 스킬의 공유 런타임이 필요하므로 모든 스킬 디렉터리를 함께 복사해야 함

점수(1~5): 4

### 요약 B

Claudex Loop은 구현 전에 다른 제공자(Claude 또는 Codex)가 계획을 독립적으로 검토하고, 구현 후 최종 코드를 다시 검사하는 워크플로 스킬입니다. 요구사항 정리, 계획 검토, 빌드, 최종 검사 단계를 거치며 PLAN.md와 PLAN-REVIEW-LOG.md에 결정과 발견 사항을 기록합니다. 설치에는 Claude Code와 Codex CLI 및 Python 3.10+가 필요합니다.

- 쓰임새: 구현 전 계획을 다른 모델에게 독립적으로 검토받기
- 쓰임새: 구현된 코드를 다른 제공자가 새 세션에서 최종 검사하기
- 쓰임새: 요구사항, 계획, 구현, 검사를 반복 가능한 루프로 관리하기
- 요구사항: Claude Code와 Codex CLI가 모두 설치 및 인증되어 있어야 함 (전체 교차 제공자 워크플로 기준)
- 요구사항: Python 3.10 이상
- 요구사항: 런타임 pip 패키지 및 별도 API 키는 필요 없음

점수(1~5): 3

## tradermonty/claude-trading-skills

https://github.com/tradermonty/claude-trading-skills

### 요약 A

Claude Trading Skills는 시간이 부족한 개인 투자자를 위해 Claude Skills 기반으로 시장 점검, 리스크 관리, 거래 계획, 매매 기록 및 개선 워크플로를 구조화하는 오픈소스 도구모음입니다. 매수·매도 결정을 AI에 맡기지 않으며, 신호 서비스나 수익 보장이 아닌 교육·연구 목적의 의사결정 프로세스 개선 도구임을 명시합니다. 장기 투자와 ETF·배당주를 핵심으로 하고, 시장 여건이 좋을 때 스윙 트레이딩을 보조 전략으로 활용하는 것을 전제로 합니다.

- 쓰임새: 매일 15분 시장 상황 점검 및 시장 breadth·uptrend 분석 (market-regime-daily 워크플로)
- 쓰임새: 주간 장기 포트폴리오 리뷰 및 배당 포트폴리오 모니터링 (core-portfolio-weekly 샘플 워크플로)
- 쓰임새: 거래 기록(trader-memory-core)과 사후 분석(signal-postmortem)을 통한 매매 학습 및 월간 성과 점검
- 요구사항: Claude 웹 앱 Skills 사용 시 Free, Pro, Max, Team, Enterprise 계정 필요 (Settings > Capabilities에서 Code execution and file creation 활성화 필요)
- 요구사항: Claude Code 사용 시 별도 계정 요건 필요 (Claude.ai Free 플랜에는 미포함)
- 요구사항: Python 3.11~3.13 (Linux, Windows, macOS 공식 지원; 패키지 스킬은 Python 3.9 소스 하한 유지)
- 요구사항: FMP API 키 (선택; 일부 스크리너 등에 필요, 무료 플랜은 일부 엔드포인트 제한)
- 요구사항: FINVIZ Elite API 키 (선택; 월 $39.50 또는 연 $299.50)
- 요구사항: Alpaca API 키 및 Alpaca MCP Server 설정 (선택; 포트폴리오 매니저 등에 필요)
- 요구사항: 유료 시장 데이터 API 없이 사용하는 경로에서는 공개 CSV, 차트 스크린샷, 로컬 파일 필요

점수(1~5): 5

### 요약 B

Claude Trading Skills는 시간이 부족한 개인 투자자를 위한 Claude Skills 기반 트레이딩 워크플로 툴킷입니다. 장기투자·ETF·배당주를 중심으로 하고 유리한 시장 상황에서만 스윙 트레이딩을 보조 전략으로 쓰며, 시장 점검·리스크 관리·매매 계획·저널링·개선 과정을 구조화하는 것이 목표입니다. 매매 신호 제공이나 자동매매가 아닌 교육·연구·프로세스 개선용이며 투자 자문이 아닙니다.

- 쓰임새: 시장 breadth·상승추세 지표로 15분 일일 시장 점검 및 노출 수준 판단
- 쓰임새: 포트폴리오 주간 리뷰, 배당주 모니터링, 포지션 사이징 등 리스크 우선의 스윙 후보 탐색
- 쓰임새: 청산된 거래를 저널로 기록하고 사후 분석·월간 성과 리뷰로 규칙 개선
- 요구사항: Python 3.11~3.13 (Linux, Windows, macOS 지원; 단독 패키지 스킬은 Python 3.9 이상)
- 요구사항: Claude 웹 앱 사용 시 Settings > Capabilities에서 Code execution and file creation 활성화 (Team/Enterprise는 조직 소유자의 Skills 활성화가 필요할 수 있음)
- 요구사항: Claude Code 사용 시 별도 계정 요건 필요 (Claude.ai Free 플랜은 미포함); 스킬 폴더를 ~/.claude/skills/ 또는 프로젝트의 .claude/skills/에 복사
- 요구사항: FMP, FINVIZ Elite, Alpaca API는 일부 스킬·워크플로에서만 필요하며 선택 사항 (FMP 무료 티어 하루 250회, 일부 엔드포인트는 유료 플랜 필요; FINVIZ Elite 유료 구독; Alpaca는 MCP Server 설정 필요)
- 요구사항: API 키 없는 기본 경로는 공개 CSV, 차트 스크린샷, 로컬 파일 사용

점수(1~5): 3

## karanb192/claude-code-hooks

https://github.com/karanb192/claude-code-hooks

### 요약 A

Claude Code와 Codex CLI에서 셸 명령과 파일 편집을 실행 전에 규칙으로 검사하는 가드레일 훅 모음입니다. 비밀 파일 읽기, 위험한 명령, 테스트 비활성화, 파괴적 Git 작업을 차단하며, 훅은 호스트가 보내는 이벤트만 볼 수 있고 패턴 검사는 샌드박스가 아니라는 한계가 명시되어 있습니다. 22개 플러그인 마켓플레이스로 배포됩니다.

- 쓰임새: 비밀 파일(.env, SSH 키 등) 읽기·수정·유출을 도구 호출 전에 차단
- 쓰임새: rm -rf ~, 포크 폭탄, force push 등 위험한 셸 명령 차단
- 쓰임새: 테스트 삭제·스킵으로 인한 가짜 green 상태 방지 및 파괴적 Git 작업 차단
- 요구사항: Claude Code 또는 Codex CLI 환경
- 요구사항: Node 18 이상 (테스트 실행 시, npm 의존성 없음)
- 요구사항: format-code 테스트 실행 시 Prettier 3, ruff, uv가 PATH에 필요
- 요구사항: format-code 플러그인 사용 시 uv와 npx가 PATH에 필요
- 요구사항: notify-permission 사용 시 CCH_SLA_WEBHOOK(Slack 웹훅 URL) 필요
- 요구사항: Codex 사용 시 guard-pack 및 가드 동작 확인을 위해 /hooks에서 훅 승인 필요

점수(1~5): 4

### 요약 B

claude-code-hooks는 Claude Code와 Codex CLI용 22개 플러그인 마켓플레이스로, 에이전트가 셸 명령을 실행하거나 파일을 수정하기 전에 모델 외부 규칙으로 검사하는 가드레일 훅 모음입니다. 핵심인 guard-pack은 비밀 파일 접근, 위험한 명령, 테스트 비활성화, 파괴적 Git 작업을 차단하며, 세션 로깅, 알림, 컨텍스트 비용 분석 같은 자동화·관측 플러그인도 포함합니다. 훅은 호스트가 보내는 이벤트만 볼 수 있고 패턴 검사는 샌드박스가 아니라는 한계가 있으며, Codex에서는 일부 플러그인만 지원됩니다.

- 쓰임새: 에이전트가 rm -rf, force push, .env/SSH 키 읽기 등 위험한 작업을 실행하기 전에 차단
- 쓰임새: 테스트 삭제·skip 처리나 설정 파일(settings.json, hooks 등) 변조 방지
- 쓰임새: 세션 로그 기록, 컨텍스트 토큰 비용 분석, Slack 알림 등 관측 및 자동화
- 요구사항: Node 18 이상 (테스트 기준, npm 의존성 없음)
- 요구사항: Claude Code 또는 Codex CLI (설치 후 Claude Code 재시작, Codex는 /hooks에서 승인 필요하며 업데이트 후 재승인)
- 요구사항: "onFailure": "block" 사용 시 Claude Code v2.1.295 이상
- 요구사항: format-code 플러그인은 PATH에 uv와 npx 필요 (테스트에는 Prettier 3, ruff, uv 필요)
- 요구사항: notify-permission 플러그인은 CCH_SLA_WEBHOOK(Slack 웹훅 URL) 필요

점수(1~5): 3

## shanraisshan/claude-code-hooks

https://github.com/shanraisshan/claude-code-hooks

### 요약 A

이 문서는 Claude Code 훅(hooks) 플러그인의 설치 방법과 훅 추가 이력을 정리합니다. 세션 시작, 도구 사용, 에이전트 응답 등 이벤트 발생 시 사운드가 재생되도록 설정하며, 2025년 6월 이후 추가된 훅 목록을 버전별로 보여줍니다. 전제 조건을 따르지 않으면 Claude Code 시작 시 SessionStart 훅 오류가 발생할 수 있습니다.

- 쓰임새: 세션 시작, 도구 사용, 에이전트 응답 등 주요 이벤트를 소리로 알림 받기
- 쓰임새: Claude Code 훅 종류(PreToolUse, SessionStart 등)의 추가 이력 확인하기
- 쓰임새: 훅 관련 시작 오류(SessionStart:startup hook error) 원인 파악하기
- 요구사항: 문서에 명시된 전제 조건(prerequisites)을 충족해야 함, 구체적 항목은 문서에 명시되지 않음

점수(1~5): 5

### 요약 B

Claude Code의 훅(hooks) 기능을 소개하는 저장소 문서로, 세션 시작·도구 사용·에이전트 응답 등 이벤트 시 소리가 나도록 하는 데모를 제공합니다. 2025년 6월 초기 4개 훅부터 2026년 6월 30개 훅까지 새로 추가된 훅의 변경 이력을 날짜와 Claude Code 버전별로 정리하고 있습니다. 사전 요건을 지키지 않으면 시작 시 SessionStart:startup hook 오류가 발생할 수 있다고 안내합니다.

- 쓰임새: Claude Code 세션 시작, 도구 사용, 에이전트 응답 시점에 소리 알림 받기
- 쓰임새: Claude Code에 새로 추가된 훅 종류와 도입 버전 변경 이력 확인하기
- 쓰임새: /workflows:workflow-changelog 및 /workflows:workflow-add-hook 워크플로로 새 훅 확인 및 추가하기
- 요구사항: 문서에 구체적인 사전 요건(prerequisites)은 명시되어 있지 않으나, 따르지 않으면 'SessionStart:startup hook error' 오류가 발생한다고 안내함
- 요구사항: Claude Code 실행 환경 필요

점수(1~5): 4

## win4r/claude-code-hooks

https://github.com/win4r/claude-code-hooks

### 요약 A

이 문서는 Claude Code(Agent Teams 포함) 작업이 끝나면 Stop Hook으로 notify-agi.sh가 실행되어 결과를 latest.json에 저장하고, 지정한 채팅 그룹에 알림을 보내며, pending-wake.json을 작성해 AGI 주 세션이 읽도록 하는 구조를 설명합니다. dispatch-claude-code.sh로 작업을 派발하고 ~/.claude/settings.json에 Stop/SessionEnd 훅을 등록하며, .hook-lock 파일로 30초 내 중복 실행을 막습니다.

- 쓰임새: Claude Code 작업 완료 결과를 채팅 그룹으로 자동 알림
- 쓰임새: 완료된 작업 결과를 JSON 파일로 저장해 AGI 세션이 후속 처리
- 쓰임새: Agent Teams 기반 대규모 작업(예: 테스트 리팩터링)을 백그라운드로 派발
- 요구사항: Claude Code 실행 환경
- 요구사항: openclaw 명령(메시지 전송용, openclaw message send)
- 요구사항: 채팅 그룹 ID(-g 옵션)
- 요구사항: ~/.claude/hooks/notify-agi.sh 및 ~/.claude/settings.json에 훅 등록

점수(1~5): 1 (중간에 한자가 껴잇음.)

### 요약 B

Claude Code(Agent Teams 포함)가 작업을 마치면 Stop Hook이 자동으로 실행되어 결과를 JSON 파일에 기록하고, 지정한 채팅 그룹에 알림을 보내며, AGI 메인 세션이 읽을 pending-wake 파일을 작성합니다. dispatch-claude-code.sh 스크립트로 작업을 한 번에 배정할 수 있고, Stop과 SessionEnd 중복 트리거는 .hook-lock 파일로 30초 내 중복 실행을 막습니다.

- 쓰임새: 장시간 실행되는 Claude Code 작업이 끝났을 때 채팅 그룹으로 결과 알림 받기
- 쓰임새: Agent Teams로 대규모 작업(예: 프로젝트 테스트 리팩터링)을 배정하고 완료 결과를 자동 수집하기
- 쓰임새: AGI 메인 세션이 pending-wake.json과 latest.json을 읽어 작업 완료 후 후속 처리를 이어가기
- 요구사항: Claude Code 설치 및 ~/.claude/settings.json에 Stop·SessionEnd 훅 등록 필요
- 요구사항: ~/.claude/hooks/notify-agi.sh 스크립트 배치 필요
- 요구사항: scripts/claude_code_run.py(PTY 러너)와 scripts/dispatch-claude-code.sh 필요
- 요구사항: 채팅 알림 전송을 위한 openclaw message send 명령 사용 가능해야 함
- 요구사항: Agent Teams의 tmux 모드를 쓰려면 tmux 필요(문서에 teammate-mode 옵션으로만 언급)

점수(1~5): 3

## BotchetDig/workout-gate

https://github.com/BotchetDig/workout-gate

### 요약 A

Workout Gate는 Claude Code와 Codex의 UserPromptSubmit 훅으로, 웹캠이 실시간으로 세는 푸시업이나 스쿼트를 마칠 때까지 프롬프트를 막습니다. 무작위 횟수, 세션을 넘어 유지되는 운동 빚, 연속 기록 통계, 세 가지 트리거 모드를 제공하며, 웹캠이나 의존성에 문제가 생기면 프롬프트를 통과시키는 fail-open 방식입니다. 플러그인, 한 줄 스크립트, git clone으로 설치할 수 있고 `workout` 명령과 대시보드로 설정합니다.

- 쓰임새: AI 코딩 도구를 쓸 때마다 푸시업·스쿼트를 하도록 해 운동 습관 만들기
- 쓰임새: 프롬프트 N회마다, 일정 시간마다, 확률(룰렛)로 운동 챌린지를 발동하도록 설정하기
- 쓰임새: Claude Code와 Codex 사용량을 하나의 운동 빚·통계·연속 기록으로 함께 관리하기
- 요구사항: Python 3.9~3.13 (macOS 시스템 Python 3.9 포함)
- 요구사항: 웹캠과 인터넷 연결 (첫 실행 시 MediaPipe/OpenCV와 약 9MB 포즈 모델 다운로드)
- 요구사항: macOS에서 제로 설정 플러그인 온보딩 지원 (Linux/Windows는 bootstrap.sh를 직접 한 번 실행)
- 요구사항: PATH에 git과 python3 필요

점수(1~5): 

### 요약 B

Workout Gate는 Claude Code와 Codex에서 프롬프트를 웹캠으로 측정한 푸시업이나 스쿼트를 마칠 때까지 차단하는 UserPromptSubmit 훅입니다. 미완료 반복 횟수(debt)는 세션 간 유지되며 연속 기록(streak) 통계와 세 가지 트리거 모드를 제공합니다. 웹캠·카메라 등 문제가 생기면 프롬프트를 통과시키는 fail-open 방식으로 동작합니다.

- 쓰임새: Claude Code 또는 Codex 사용 중 일정 주기(프롬프트 수·시간·확률)마다 푸시업이나 스쿼트를 하도록 강제하기
- 쓰임새: 웹캠 기반 자세 인식으로 반복 횟수를 기록하고 운동 통계와 연속 기록을 확인하기
- 쓰임새: 플러그인 또는 커스텀 레지스트리(detector.EXERCISES)를 통해 새로운 운동 종목을 추가하기
- 요구사항: Python 3.9–3.13 (macOS 시스템 Python 3.9 포함)
- 요구사항: 웹캠과 인터넷 연결 (최초 실행 시 MediaPipe/OpenCV 및 약 9MB 자세 모델 다운로드)
- 요구사항: macOS에서는 플러그인 온보딩 자동 실행 가능 (Linux/Windows는 bootstrap.sh 수동 실행)
- 요구사항: PATH에 git과 python3 설치

점수(1~5): 

## cso1z/claude-ip-guard

https://github.com/cso1z/claude-ip-guard

### 요약 A

claude-ip-guard는 Claude Code에서 IP 지리적 위치 이상으로 계정이 차단되는 것을 막기 위한 Hook 플러그인입니다. 매 요청 전 출구 IP를 검사해 제한 국가면 요청을 차단하고, 새 IP는 최근 30일 누적 개수에 따라 단계별 경고를 제공합니다. 검사 실패 시에는 정상 사용을 위해 요청을 허용합니다.

- 쓰임새: 제한 국가 IP에서 Claude Code 사용 시 계정 차단 위험을 사전에 막기
- 쓰임새: 잦은 IP 변경을 감지해 네트워크 환경 안정성 점검 유도
- 쓰임새: 프록시·VPN 분流 환경에서도 오탐 없이 정상 사용 유지
- 요구사항: bash, curl, python3(또는 python) 필요
- 요구사항: 지원 OS: macOS, Linux, WSL, Windows(Git Bash)

점수(1~5): 

### 요약 B

claude-ip-guard는 IP 지리적 위치 이상으로 Claude Code 계정이 차단되는 것을 막기 위한 Hook 플러그인입니다. SessionStart와 UserPromptSubmit 훅으로 요청마다 출구 IP를 검사해 제한 국가의 IP는 차단하고, 새 IP는 최근 30일간 등장한 서로 다른 IP 수에 따라 단계별 경고(주의/경고/심각)를 줍니다. 프록시·VPN 환경은 자동 인식하며, 네트워크 오류로 검사에 실패하면 차단하지 않고 통과시킵니다.

- 쓰임새: 제한 국가(중국 본토, 러시아 등)의 IP로 Claude Code를 사용해 계정이 차단되는 상황을 사전에 막기
- 쓰임새: 잦은 IP 변경으로 인한 계정 정지 위험을 단계별 경고로 파악하고 네트워크 환경 안정성 점검하기
- 쓰임새: 서드파티 중계 API나 VPN 분할 터널링 환경에서도 오탐 없이 IP 지역 검사 적용하기
- 요구사항: bash, curl, python3(또는 python) 필요
- 요구사항: macOS, Linux, WSL, Windows(Git Bash) 지원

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

이 저장소는 Claude Code 개인 스킬(~/.claude/skills/)을 여러 기기 간에 git으로 동기화하기 위한 문서입니다. 새 기기에서는 저장소를 클론하고, 기존 스킬이 있는 기기에서는 git 초기화 후 원격 저장소에 푸시하는 방법을 안내합니다. 포함된 스킬 testcase-to-robot은 평문 테스트 케이스를 Robot Framework + Appium 테스트로 변환하고 실행한 뒤 PR을 여는 기능을 설명합니다.

- 쓰임새: 여러 기기에서 Claude Code 개인 스킬을 git으로 동기화
- 쓰임새: 평문 테스트 케이스(채팅, Excel/CSV, 문서)를 Robot Framework + Appium 테스트로 변환
- 쓰임새: 변환한 테스트를 실행하고 PR 생성

점수(1~5): 

### 요약 B

claude-skills는 Claude Code의 개인 스킬 디렉터리(~/.claude/skills/)를 Git 저장소로 관리하여 여러 기기 간에 동기화하는 저장소입니다. 현재 포함된 스킬인 testcase-to-robot은 자연어 테스트 케이스(채팅, Excel/CSV, 문서)를 Robot Framework + Appium 테스트로 변환하고 실행한 뒤 PR까지 생성합니다. 코드를 작성하지 않는 테스터를 위해 만들어졌으며 태국어 가이드가 포함되어 있습니다.

- 쓰임새: 여러 컴퓨터에서 동일한 Claude Code 개인 스킬 세트를 git clone/pull로 동기화
- 쓰임새: 코드를 작성하지 않는 테스터가 자연어 테스트 케이스를 Robot Framework + Appium 테스트로 자동 변환
- 쓰임새: 변환된 테스트를 QA 저장소에 맞게 실행하고 PR을 자동으로 여는 워크플로 구성
- 요구사항: Git 설치 및 GitHub SSH 접근 설정 (git@github.com 주소 사용)
- 요구사항: Claude Code 사용 환경 (~/.claude/skills/ 디렉터리)

점수(1~5): 

## michaelmarconi/marketplace

https://github.com/michaelmarconi/marketplace

### 요약 A

Michael Marconi가 만든 Claude Code 플러그인 카탈로그(마켓플레이스)입니다. 한 번 추가하면 목록에 있는 플러그인을 설치할 수 있으며, 현재 에이전트 기반 소프트웨어 개발을 위한 스킬 모음인 `agentic` 플러그인이 등록되어 있습니다. 각 플러그인은 별도 저장소에서 문서와 이슈를 관리합니다.

- 쓰임새: Claude Code에 Michael Marconi의 마켓플레이스를 추가해 플러그인을 한곳에서 설치
- 쓰임새: 코딩 에이전트로 소프트웨어를 개발할 때 엔지니어링 엄밀성을 갖춘 Agentic Engineering 스킬(`agentic` 플러그인) 활용

점수(1~5): 

### 요약 B

Michael Marconi가 만든 Claude Code 플러그인 카탈로그입니다. 마켓플레이스를 한 번 추가하면 목록에 있는 플러그인을 설치할 수 있습니다. 현재 목록에는 에이전트 기반 소프트웨어 엔지니어링 스킬을 제공하는 agentic 플러그인이 있습니다.

- 쓰임새: 마켓플레이스를 한 번 등록한 뒤 카탈로그의 플러그인을 설치
- 쓰임새: coding agent로 소프트웨어를 개발하는 Agentic Engineering 스킬 활용

점수(1~5): 

## KangRyun/jasoseo-plugin

https://github.com/KangRyun/jasoseo-plugin

### 요약 A

jasoseo는 자기소개서 작성을 기업 조사, 문항 분석, 초안 작성, 글자 수 조정, 전문가 리뷰, 다듬기, 최종 검증의 8단계 파이프라인으로 자동화하는 Claude Code 플러그인입니다. 특히 여러 회사에 동시에 지원하는 신입·인턴을 대상으로 하며, 소재 중복과 경험 과장을 걸러내고 글자 수를 실측합니다. 이력서.md에 있는 사실만 사용하며 자동 제출은 하지 않습니다.

- 쓰임새: 여러 회사에 지원할 때 같은 프로젝트나 수치를 문항마다 반복하는 소재 중복을 자동으로 잡아냄
- 쓰임새: 이력서에 없는 성과나 팀 프로젝트의 타인 기여를 내 성과로 쓰는 경험 과장을 사실 대조로 걸러냄
- 쓰임새: 문항별 글자 수를 Python으로 실측해 제한의 95%를 맞추고, 문항이 묻는 요소에 답하는지 체크리스트로 확인함
- 요구사항: Claude Code가 설치되어 있어야 함
- 요구사항: 본인 이력서를 텍스트로 정리한 이력서.md 파일이 필수
- 요구사항: PROFILE.md는 선택 사항(권장)
- 요구사항: 회사명과 직무를 함께 입력해야 함

점수(1~5): 

### 요약 B

jasoseo는 기업 조사부터 문항 분석, 초안 작성, 글자 수 조정, 전문가 리뷰, 다듬기, 최종 검증까지 자기소개서 작성 과정을 8단계로 자동화하는 Claude Code 플러그인입니다. 이력서에 있는 사실만 소재로 쓰고 소재 중복, 경험 과장, 글자 수 미달·초과, 문항 누락을 검사하며 회사별 폴더에 마감일을 붙여 정리합니다. 실제 지원 폼에 자동 제출하지는 않으며, Codex에서도 SKILL.md 스킬 폴더를 복사해 사용할 수 있습니다.

- 쓰임새: 여러 회사에 동시에 지원하는 신입·인턴 지원자가 회사별 자소서를 병렬로 작성하고 마감일 기준으로 관리할 때
- 쓰임새: 이력서 사실과 대조해 경험 과장이나 소재 중복을 걸러내며 자소서 초안을 쓰고 검토할 때
- 쓰임새: 문항별 글자 수를 제한의 95%로 맞추고 문체와 가독성을 합격작 분포 기준으로 점검할 때
- 요구사항: Claude Code가 설치되어 있어야 함
- 요구사항: 작업 폴더에 텍스트(마크다운)로 정리한 이력서.md 파일 필수
- 요구사항: PROFILE.md는 선택 사항이지만 권장됨
- 요구사항: 회사명과 직무를 함께 입력해야 함(직무가 없으면 Claude가 되물음)
- 요구사항: verify.py와 style_check.py 실행을 위해 Python이 필요함
- 요구사항: Codex에서 사용하려면 Codex의 Skills 기능과 git이 필요함(/plugin 명령은 Claude Code 전용)

점수(1~5): 

## amondnet/yoonmoon

https://github.com/amondnet/yoonmoon

### 요약 A

yoonmoon은 한글 글을 사람처럼 윤문하고 번역투를 교정하며 맞춤법과 문체를 바로잡고 AI 작성 여부를 판별하는 Claude Code 스킬/플러그인이다. 전과정 풀코스(polish-all)와 윤문(humanize), 번역투 교정(translate-polish), 교정·교열(proofread), 문체 변환(restyle), 탐지(detect) 등 목적별로 나뉜 여섯 스킬을 제공하며, 고유명사·수치·주장 등 내용은 보존한다.

- 쓰임새: AI가 쓴 한국어 글의 AI 티(번역투, 피동 남용, 상투적 표현 등)를 제거해 자연스럽게 다듬기
- 쓰임새: 번역서·MT·MTPE 결과의 번역투를 교정하고 맞춤법·띄어쓰기 등 규범 오류 바로잡기
- 쓰임새: 격식·매체(이메일, 보도자료, SNS 등)에 맞춰 글의 문체와 톤을 의도적으로 변환하기
- 요구사항: Claude Code 환경에서 플러그인 설치 가능해야 함
- 요구사항: 한글 텍스트 입력 필요
- 요구사항: 문서에 별도 API 키나 런타임 요구 사항은 명시되어 있지 않음

점수(1~5): 

### 요약 B

yoonmoon(윤문)은 한글 글을 사람처럼 윤문하고 번역투 교정, 맞춤법 교정, 문체 변환, AI 작성 여부 판별을 수행하는 Claude Code 플러그인/스킬 모음입니다. polish-all, humanize, translate-polish, proofread, restyle, detect 여섯 스킬이 목적별로 나뉘어 있으며 description으로 자동 트리거됩니다. 고유명사·수치·인용·날짜·주장은 보존하고, 11대 AI 티 분류와 8대 번역투 유형에 따라 규정 근거와 함께 내역을 제시합니다.

- 쓰임새: ChatGPT·Claude·Gemini 등이 쓴 한국어 글의 AI 티(상투적 표현, 접속사 남발, 불릿·이모지 과다 등)를 제거해 사람이 쓴 것처럼 윤문
- 쓰임새: 번역서·기계번역(구글번역·DeepL·파파고) 결과의 번역투를 교정하고, 맞춤법·띄어쓰기·문법 오류를 규정 근거와 함께 바로잡기
- 쓰임새: 이메일·보도자료·SNS 등 매체에 맞게 문체·격식(하십시오체, 해요체 등)을 변환하거나 글의 AI 작성 가능성을 진단
- 요구사항: Claude Code 환경(플러그인 마켓플레이스 사용)
- 요구사항: 탐지 결과는 확률적 추정이므로 표절·부정행위 등 불이익 판정의 단독 근거로 사용하지 말 것

점수(1~5): 
