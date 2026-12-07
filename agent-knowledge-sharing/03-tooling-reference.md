# 구현 참고: 에이전트 도구의 관련 기능

**조사일:** 2026년 12월 7일
**목적:** [KB v2 설계](01-design-kb-v2.md)를 실제 도구 기능에 매핑할 때 필요한 사실을 모아 둔다.
**출처 신뢰도:** Claude Code 항목은 공식 문서(code.claude.com)를 직접 열람했다. 일부는 페이지 본문 그대로, 일부는 문서 요약을 근거로 했으며 각 항목에 표시했다. GitHub Copilot 항목은 검색 요약 기준이다.
**갱신:** 2026-12-07 최근 3개월 리뷰([04 문서](04-review-recent-3months.md))에서 1.6절(서브에이전트 메모리)과 3장(표준 관리 주체, Codex)을 추가했다.

---

## 1. Claude Code

### 1.1 메모리와 지시 파일 ([Memory 문서](https://code.claude.com/docs/en/memory))

**CLAUDE.md 범위** (넓은 범위부터 좁은 범위 순으로 로드, 본문 확인)

| 범위 | 위치 | 공유 |
|---|---|---|
| Managed policy | Linux·WSL: `/etc/claude-code/CLAUDE.md` | 조직 전체 사용자 |
| User | `~/.claude/CLAUDE.md` | 본인, 모든 프로젝트 |
| Project | `./CLAUDE.md` 또는 `./.claude/CLAUDE.md` | 소스 관리로 팀 공유 |
| Local | `./CLAUDE.local.md` | 본인, 현재 프로젝트 (`.gitignore`에 추가) |

- 발견된 파일은 서로 덮어쓰지 않고 이어 붙여 컨텍스트에 넣는다.
- 상위 디렉터리의 파일은 시작 시 로드된다. 하위 디렉터리의 CLAUDE.md는 Claude가 그 하위 디렉터리의 파일을 읽거나 쓰거나 편집할 때 로드된다.
- `@path` 임포트를 지원한다. 단, 임포트해도 컨텍스트 비용은 줄지 않는다.

**크기 권고** (본문 확인)
- "CLAUDE.md 파일당 200줄 이하를 목표로 하라. 긴 파일은 컨텍스트를 더 쓰고 준수율을 낮춘다."
- 코드베이스 일부에만 해당하는 내용은 경로 조건부 규칙으로 옮기라고 권한다.

**경로 조건부 규칙** `.claude/rules/` (본문 확인)
- 프로젝트 `.claude/rules/`와 사용자 `~/.claude/rules/`를 지원한다.
- `paths`가 없는 규칙은 시작 시 `.claude/CLAUDE.md`와 같은 우선순위로 로드된다.
- `paths`가 있는 규칙은 YAML frontmatter로 지정한다. 예: `paths: ["src/api/**/*.ts"]`
- 경로 조건부 규칙은 Claude가 일치하는 파일에 Read·Write·Edit 도구를 쓸 때 로드된다. Bash의 `cat`·`head`로 일치하는 파일 하나를 읽을 때도 로드된다.
- **설계 매핑**: L1의 칩·경로 특화 errata와 pitfall → `.claude/rules/*.md` + `paths`. 해당 파일을 만지면 결정적으로 로드되므로 "에이전트가 필요하다고 판단할 때만 로드"보다 확실하다.

**Auto memory** (일부 문서 요약 기준)
- 저장 위치: `~/.claude/projects/<project>/memory/` (요약). 같은 리포의 worktree 간에는 공유된다(표).
- 기계 로컬이다. 다른 기계나 클라우드 환경과 공유되지 않는다(요약).
- 세션 시작 시 `MEMORY.md`의 처음 200줄 또는 25KB까지 로드된다(표). 주제별 파일은 필요할 때 로드된다.
- `/memory`(`autoMemoryEnabled`)나 `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`로 끌 수 있다.
- **설계 매핑**: L0(개인). 업로드하지 않되 claim 추출기의 재료로 쓴다.

**팀 메모리**: 공식 문서에 팀 공유 메모리 기능은 없다. 커밋된 프로젝트 CLAUDE.md, `@` 임포트, AGENTS.md가 팀 공유 수단이다. 비공식 분석에 플래그로 가려진 팀 메모리 동기화 기능 언급이 있으나 공식 확인되지 않았다.

### 1.2 Skills ([Skills 문서](https://code.claude.com/docs/en/skills))

**위치** (본문 표 확인)

| 범위 | 위치 |
|---|---|
| Enterprise | managed settings 디렉터리의 `.claude/skills/<name>/SKILL.md` |
| Personal | `~/.claude/skills/<name>/SKILL.md` |
| Project | `.claude/skills/<name>/SKILL.md` (리포에 커밋) |
| Nested | `<subdir>/.claude/skills/` (해당 하위 디렉터리 파일을 처음 읽거나 편집할 때 로드) |
| Plugin | `<plugin>/skills/<name>/SKILL.md`, `/plugin-name:skill-name`으로 호출 |

**점진적 공개와 예산** (문서 요약 기준)
- skill 설명(description)은 컨텍스트에 로드되어 Claude가 어떤 skill이 있는지 알고, 전체 내용은 호출될 때만 로드된다. 보조 파일은 참조될 때만 로드된다.
- SKILL.md는 500줄 이하 권장.
- 목록 예산은 모델 컨텍스트 창의 1% 수준이며, 넘치면 가장 덜 쓰는 skill의 설명부터 빠진다(이름은 유지). 항목당 description+when_to_use는 1,536자에서 잘린다. `skillListingBudgetFraction` 등으로 조정 가능.

**호출 제어** (문서 요약 기준)
- `paths` frontmatter로 경로를 제한할 수 있다.
- `disable-model-invocation: true`: 수동 호출 전용.
- `user-invocable: false`: `/` 메뉴에서 숨기되 Claude는 호출 가능.
- 설정의 `skillOverrides`, 권한 규칙 `Skill(deploy *)` 등.
- **설계 매핑**: procedure·tool 유형 → skill. 핵심 절차는 `paths`로 조건을 걸어 결정적으로 노출한다.

### 1.3 플러그인 마켓플레이스와 조직 배포 ([Plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces), 조직·호스팅 하위 문서)

본문 확인 사항:
- 마켓플레이스 리포는 비공개여도 된다. 사용자마다 읽기 권한이 필요하며, 사용자 git 자격증명으로 프롬프트 없이 클론한다.
- managed settings 제어:
  - `extraKnownMarketplaces`: 각 기계에 마켓플레이스를 등록한다.
  - `enabledPlugins`: `plugin-name@marketplace-name` 형식으로 `true`면 강제 활성, `false`면 모든 범위에서 차단.
  - `strictKnownMarketplaces`: 허용 목록. `[]`이면 공식 마켓을 포함해 모든 출처를 막는다. 항목 형식은 `github`, `git`, `url`, `file`, `directory`, `hostPattern`, `pathPattern`.
  - `blockedMarketplaces`: 차단 목록(먼저 검사).
  - `disableSideloadFlags`: `--plugin-dir` 같은 플래그를 거부.
- GitHub Enterprise Server는 `hostPattern` 허용 항목을 쓴다(문서에 GHES 예제 링크 있음).
- 업데이트: 백그라운드 자동 업데이트는 기본 꺼짐. 사용자가 `/plugin`에서 켜거나, 관리자가 managed `extraKnownMarketplaces` 항목에 `"autoUpdate": true`를 설정한다. managed `env`의 `DISABLE_AUTOUPDATER`로 전체 자동 업데이트를 끈다.
- 버전: 플러그인의 계산된 버전이 다를 때만 새 사본을 받는다. 릴리스마다 `version`을 올리거나, 생략해 커밋을 추적한다.
- 고정: 플러그인 항목의 `ref`·`sha`, 추가 명령의 `#<ref>`(예: `your-org/your-marketplace#stable`).
- **설계 매핑**: L2·L3 지식과 조직 하네스(hook·skill·MCP)를 플러그인으로 배포한다. canary/stable 채널은 브랜치 `ref`로 구분하고 버전을 고정한다.

### 1.4 Hooks ([Hooks 문서](https://code.claude.com/docs/en/hooks))

- 이벤트 34종: SessionStart, Setup, SessionEnd, UserPromptSubmit, UserPromptExpansion, PreSkillShellCommand, PreToolUse, PermissionRequest, PermissionDenied, PostToolUse, PostToolUseFailure, PostToolBatch, Notification, MessageDisplay, SubagentStart, SubagentStop, TaskCreated, TaskCompleted, Stop, StopFailure, TeammateIdle, InstructionsLoaded, ConfigChange, CwdChanged, DirectoryAdded, FileChanged, WorktreeCreate, WorktreeRemove, PreCompact, PostCompact, PreModelSwitch, PostModelSwitch, Elicitation, ElicitationResult.
- 컨텍스트 추가: PreToolUse의 `additionalContext`는 도구 결과와 함께 컨텍스트에 추가된다(본문). SessionStart·UserPromptSubmit의 `hookSpecificOutput.additionalContext`, 종료 코드 0의 일반 stdout도 컨텍스트로 들어간다(요약).
- 차단: PreToolUse의 `hookSpecificOutput.permissionDecision`은 `allow`·`deny`·`ask`·`defer`. `deny`는 도구 호출을 막는다. 여러 hook이 다르면 `deny > defer > ask > allow` 순으로 우선한다(본문). 종료 코드 2도 차단하며 stderr가 사유로 전달된다(요약).
- SessionEnd: matcher 값은 `clear`, `resume`, `logout`, `prompt_input_exit`, `other`. 입력에 `session_id`, `transcript_path`, `cwd`, `reason` 등이 있다(요약). 종료를 막을 수 없고 정리 작업만 한다. 기본 타임아웃 1.5초, hook별 또는 `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS`로 늘릴 수 있다.
- **설계 매핑**

| 설계 요소 | hook |
|---|---|
| KB 버전 고정·기록, 긴급 알림 주입 | SessionStart (`additionalContext`) |
| 작업 맞춤 주입 (선택) | UserPromptSubmit |
| hazard 차단 (eFuse 쓰기 등) | PreToolUse (`permissionDecision: deny`, 사유에 KB ID) |
| claim 추출 대기열 적재 | SessionEnd (경로만 적재, 추출은 백그라운드) |
| 지시 파일 로드 관측 | InstructionsLoaded |
| 로컬 지식 파일 변경 포착 (SAP 사례) | PostToolUse(지식 파일을 쓰면 표시) + Stop(작업이 끝나면 diff 생성 → 사용자 승인 → 제출) |
| 완료 전 체크 ([04 문서](04-review-recent-3months.md) 변경 8) | Stop, SubagentStop, TaskCompleted (완료를 막는 동작은 hooks 문서 확인 필요) |
| 에이전트의 승인·머지 명령 차단 (04 문서 변경 6) | PreToolUse (`gh pr review --approve`, `gh pr merge` 등 거부) |

- **SAP 배포 사례** ([2608.00122](https://arxiv.org/abs/2608.00122) 본문, 2026-12-07 추가): 코딩 어시스턴트에 PostToolUse와 Stop 두 hook을 준다. PostToolUse는 Write·Edit·MultiEdit 뒤 지식 파일이 바뀐 경우에만 "변경됨"으로 표시한다. Stop은 작업이 끝날 때 로컬 지식 파일과 기준 복제본을 비교해 diff를 만들고, 사용자 승인을 받은 뒤 큐레이션 파이프라인으로 보낸다. 에이전트에게 자기 변경을 설명하게 하지 않고 옆에서 관찰만 하는 방식이다. SessionEnd hook의 짧은 기본 타임아웃(1.5초)을 피하는 방법이기도 하다.

### 1.5 플러그인 평가 ([Plugin evals](https://code.claude.com/docs/en/plugin-evals))

- `claude plugin eval`은 테스트 케이스 묶음으로 플러그인을 실행하고 채점한다.
- 각 케이스는 프롬프트 + 채점기(regex, tool_used, file_exists, LLM 판정)다.
- 케이스마다 플러그인이 있을 때와 없을 때를 모두 실행해 기준선 대비 차이(Δ)를 보고한다.
- 사용: 플러그인 루트에서 `claude plugin eval .`, `claude plugin eval init`으로 묶음 생성, `--threshold`로 CI 통과 기준 설정.
- **설계 매핑**: skill·도메인 플러그인 단위 회귀 테스트와 릴리스 관문. 골든 태스크 평가셋의 일부를 이 형식으로 운영할 수 있다.

### 1.6 서브에이전트 영속 메모리 ([Subagents 문서](https://code.claude.com/docs/en/sub-agents))

2026-12-07 리뷰 때 추가했다. 페이지가 길어 본문은 앞부분만 그대로 읽었고, 나머지는 문서 요약을 근거로 했다.

- 서브에이전트 frontmatter의 `memory` 필드: "Persistent memory scope: `user`, `project`, or `local`. Enables cross-session learning."(본문)
- 범위별 저장 위치(요약)
  - `user`: `~/.claude/agent-memory/<에이전트 이름>/`
  - `project`: `.claude/agent-memory/<에이전트 이름>/`. 문서는 이것을 권장 기본값으로 소개하고, 버전 관리로 공유할 수 있다고 설명한다.
  - `local`: `.claude/agent-memory-local/<에이전트 이름>/`. 버전 관리에서 빼는 용도다.
- 로드(요약): 서브에이전트 시스템 프롬프트에 `MEMORY.md`의 처음 200줄 또는 25KB 중 먼저 닿는 만큼이 들어간다.
- 의존(요약): auto memory가 꺼져 있으면(`autoMemoryEnabled`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY`) `memory` 필드는 효과가 없다.
- **설계 매핑**: 프로젝트 전용 서브에이전트(예: 리뷰어)의 `project` 메모리는 L1 지식 수단이 될 수 있다. 다만 에이전트가 직접 쓰는 내용이므로 `.claude/` 경로의 브랜치 보호와 PR 리뷰를 거치게 하고([04 문서](04-review-recent-3months.md) 변경 6), 200줄·25KB 예산 안에서 관리한다.
- 공식 팀 공유 메모리 기능은 확인되지 않았다. 2차 가이드들은 로컬 auto memory가 팀원 간에 공유되지 않는다고 설명한다.

---

## 2. GitHub Copilot (검색 요약 기준)

- **Copilot Memory**: 메모리는 인용과 함께 저장되고 사용 전 현재 브랜치 기준으로 검증된다. 28일 미사용 시 자동 삭제되고, 검증·사용될 때 갱신된다. 2026-01 공개 프리뷰, 2026-10-28 정식 출시(2차 출처).
- **Copilot Dreaming** (2026-10-28 프리뷰): 세션과 PR 리뷰 피드백을 검토해 메모리를 추가·수정·중복 제거한다. 메모리는 직접 수정하고, 추적되는 지시·skill 파일(`AGENTS.md`, `CLAUDE.md`, `.github/skills/**` 등)의 변경은 PR로 제안한다. 기본 꺼짐, 엔터프라이즈 정책으로 제어한다.
- **Copilot code review**: 리포 AGENTS.md의 관련 지시를 리뷰에 사용한다(2026-06-18).
- **시사점**: 사내에서 GitHub Copilot을 함께 쓴다면 AGENTS.md와 `.github/skills/`가 공통 형식이 된다. Dreaming의 "메모리는 직접, 지시 파일은 PR" 분리는 KB v2의 L0 대 L1~L3 분리와 같은 발상이다.

---

## 3. 도구 중립 형식

- **AGENTS.md**: Claude Code는 CLAUDE.md에서 `@AGENTS.md`로 임포트해 같은 파일을 쓸 수 있다. Copilot code review, Codex 등도 AGENTS.md를 읽는다.
- **Agent Skills (SKILL.md)**: Claude Code의 skill 형식이며, 커뮤니티 skill 패키지가 Claude Code·Cursor·Codex용으로 함께 배포되는 사례가 많다.
- **표준 관리 주체 (2026-12-07 리뷰 때 추가)**: Anthropic은 2026-10-22 Agent Skills 개방 표준을 Linux Foundation 산하 Agentic AI Foundation(AAIF)에 기증했다. MCP와 같은 재단이다([Claude changelog](https://claude.com/changelog/agent-skills-agentic-ai-foundation), 직접 확인). AGENTS.md도 OpenAI가 AAIF에 기여했다(검색 요약 기준, 기여 날짜는 출처마다 다름). 메모리·지식 단위의 표준은 아직 확인되지 않았다.
- **OpenAI Codex (검색 요약·제3자 글 기준)**: 팀 공유는 AGENTS.md와 리포의 skill 파일로 하고, 메모리는 사용자별이며 기본 꺼짐으로 알려져 있다. Claude Code와 같은 구도다.
- **권장**: 지식 본문은 Markdown + YAML frontmatter로 도구 중립적으로 두고, 도구별 차이(hook, 설정)는 배포 단계의 어댑터로 처리한다.
