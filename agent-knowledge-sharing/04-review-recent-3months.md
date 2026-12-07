# 최근 3개월 연구 리뷰: KB v2 재검토와 v2.1 변경안

**작성일:** 2026년 12월 7일
**검토 구간:** 2026-09-07 ~ 2026-12-07. 이 구간 자료에 가장 큰 가중치를 두었다. 직전 구간(2026-06 ~ 09-06) 자료는 설계에 직접 영향을 주는 것만 보조로 넣었다.
**관련 문서:** [설계안 KB v2](01-design-kb-v2.md) · [조사 자료 정리](02-research-notes.md) · [도구 구현 참고](03-tooling-reference.md)

---

## 요약

**결론: 방향은 유지하고 운영 규칙을 고친다.** 최근 3개월 연구는 KB v2의 큰 틀을 대부분 다시 확인했다. 공용 KB, 항목 단위 변경, 증거 필수, 조건부 로딩, 강제 장치, 단계 배포가 모두 그렇다. 새 근거는 세 가지 질문에 몰려 있다.

**① 정제가 오류를 만드는가? → 그렇다.**
- LLM이 기억을 정리하면 "~라고 한다" 같은 단서가 빠지고 확신에 찬 사실로 바뀐다. 정리에 쓴 모델 4종 모두에서 같은 현상이 나왔다. 리듀서를 최상위 모델로 바꾸는 것만으로 해결된다고 보기 어렵다.
- 여러 출처의 합의, 내용의 일관성, 출처의 권위가 각각 거짓이 공유 메모리에 들어오는 통로가 된다.
- 같은 경험이라도 정리하는 순서만 바꾸면 에이전트 행동이 달라질 수 있다.
- 정리 결과는 600개 에이전트가 모두 읽는다. 정제 단계의 오류는 곧 전체의 오류다.

**② 지식의 가치는 무엇으로 재는가? → 사용 시점의 효과로 잰다.**
- 관련 있어 보이는 skill이 성능을 올리지 못하는 경우가 많다.
- 같은 메모리도 과제에 따라 효용이 다르다. 고정된 중요도 점수 하나로는 부족하다.
- 컨텍스트에 전달됐지만 실제로 쓰이지 않는 메모리도 흔하다.

**③ 지식은 어떻게 낡는가? → 아무 신호 없이 낡는다.**
- 릴리스가 바뀌면 skill은 경고 없이 낡는다. 최상위 에이전트도 낡은 부분을 정확히 고치지 못했다.
- 항목을 근거에 묶어 두고 근거가 깨지면 배포를 멈추는 방식이 효과적이었다.

이에 따라 v2를 v2.1로 고친다. 변경은 모두 14가지다(4장). 그중 비용이 낮아 바로 적용할 수 있는 여섯 가지는 다음과 같다. 이 여섯 가지는 v2로 전환하기 전, 지금의 리듀서 체계에도 바로 적용할 수 있다.

| # | 바로 적용할 변경 | 주요 근거 |
|---|---|---|
| 1 | 원문 claim을 지우지 않고 보존한다. 정제본은 원문에서 다시 만들 수 있어야 한다 | Mem++, DreamBench-SWE, Manufactured Confidence |
| 2 | 불확실성은 "아마도" 같은 문구가 아니라 검증 행동으로 적는다. 미검증 항목은 자동 로드하지 않는다 | Manufactured Confidence, Shared Memory Is Not Primary Evidence |
| 3 | 독립 확인을 엄격하게 센다. KB를 읽은 뒤 같은 말을 한 세션은 확인으로 세지 않는다 | Epistemic Admission |
| 6 | KB 변경은 사람의 승인만 인정한다. 검증 체크는 개인의 성실성에 맡기지 않고 필수로 건다 | Who Approved This?, MSR 2026 |
| 11 | skill 공급망 검사에 에이전트 고유 공격 경로(SKILL.md의 설치 지시, 자격증명 출력)를 추가한다 | Carried-Over and Agent-Native Threats |
| 14 | 첫 평가에 "원문 검색만 제공" 기준선을 넣어, 정교한 파이프라인이 단순 기록보다 나은지 먼저 확인한다 | DreamBench-SWE, SAP 배포 보고 |

구조를 바꾸는 변경은 v2 로드맵 1~2단계에 넣는다: 근거 테더와 릴리스 기준 재검증(4), "전달 → 사용 → 효과" 관측(5), 머지된 PR 이력 채굴(7), 완료 전 체크(8), 공유 범위 배정과 누출 시험(9), 복사 금지·참조 배포(10).

**상향평준화와 가장 직접 관련된 새 근거**는 변경 6의 근거다. 경험이 적은(주변부) 개발자일수록 에이전트 PR을 체크 없이 머지하는 경향이 강했다(MSR 2026). 지식이 부족한 사람일수록 검증도 덜 한다는 뜻이다. 그러니 검증은 개인 역량에 맡기지 말고 시스템 기본값으로 강제해야 한다.

---

## 1. 리뷰 방법

### 1.1 구간과 가중치

- 기준일은 2026-12-07이고, 최근 3개월은 2026-09-07 이후 공개분이다.
- arXiv 번호 `2609.xxxxx`는 9월 전체를 뜻하므로 9월 1~6일 공개분이 섞여 있다. 번호는 한 달 안에서 순서대로 붙으므로 번호가 아주 작은 자료(예: 2609.00252)는 구간 직전일 가능성이 높다. 정확한 날짜를 확인하지 못한 자료는 월까지만 적었다.

| 가중치 | 기준 | 쓰임 |
|---|---|---|
| ★★★ | 구간 안, 그리고 설계 판단을 바꾸거나 직접 확인해 주는 자료 | 설계 변경의 주 근거 |
| ★★ | 구간 안이지만 간접 관련인 자료. 또는 직전 구간이지만 실배포 데이터이거나 설계와 직결되는 자료 | 보조 근거 |
| ★ | 그 이전 자료, 또는 제목이나 단편만 확인한 자료 | 참고. 인용 전 확인 필요 |

각 자료가 v2에 주는 의미는 네 가지로 나눴다.
- **확인**: v2를 그대로 유지할 근거
- **보강**: v2 요소를 더 구체화
- **신규**: v2에 없던 장치를 추가
- **반론**: v2의 가정에 도전

### 1.2 확인 수준과 한계

- 이번 조사 환경에서는 arxiv.org, aaif.io, openai.com, docs.github.com을 웹 열람 도구로 열 수 없었다(DNS 차단). 셸에서 arxiv.org 접속을 시험하려던 명령은 자동 권한 판정에서 거부됐다.
- 따라서 논문 내용은 검색 엔진 요약, 초록 일부, 미러 사이트(chatpaper, opentrain 등), 2차 글에 의존했다. 논문 본문은 읽지 못했다.

| 표기 | 뜻 |
|---|---|
| 직접 | 원문 페이지를 직접 열람 |
| 초록 | 초록 문장 일부를 검색 결과로 확인 |
| 요약 | 검색 엔진 요약만 확인 |
| 2차 | 제3자 글 기준 |
| 제목 | 제목·서지 정보만 확인 |

- **이름이 같은 다른 논문**이 있다. 인용할 때는 번호로 구분한다.
  - TRACE: 2606.13174(교정을 실행 체크로 컴파일)와 2609.33517(메모리 유효성 관리)
  - SkillLens: 2605.08386(skill 재사용 비용 절감)과 2611.28706(skill 진단·개선 도구)
- 검색 도구가 일부 번호(2606.29279, 2611.27797)의 형식이 이례적이라고 표시했다. BECOS(2611.40983)는 한 검색 결과에만 나왔고 별도 검색으로는 확인되지 않았다. 이런 자료는 인용 전에 원문을 확인해야 한다.

---

## 2. 자료 목록

### 2.1 최근 3개월 (2026-09-07 ~ 2026-12-07)

"(v2 반영)"은 01 설계안에 이미 쓴 자료다.

| 날짜 | 자료 | 핵심 내용 | 확인 | v2 영향 | 가중치 |
|---|---|---|---|---|---|
| 2026-09 초 (구간 직전일 가능성) | [Spec-Driven Development for Agentic SE](https://arxiv.org/abs/2609.00252) | 팀의 결정과 발견을 영속 저장해야 무상태 세션들이 팀으로 일한다. 도구별 사일로가 아닌 팀 자산으로 다뤄야 함 | 요약 | 확인 (L1을 코드 리포에) | ★★ |
| 2026-09 | [CoMem](https://arxiv.org/abs/2609.15009) | 메모리 오염을 두 가지로 정의: 검증 안 된 행동이 쌓이는 노이즈, 에이전트끼리 비슷해지는 동질화. 검증된 개인 경험만 위로 올리고(개인 경험 침전과 롤링 정리), 집단 지식은 큐레이션해 내려보내는 양방향 구조. ALFWorld·PDDL에서 기존 메모리 기법보다 일관되게 나음 | 초록 | 확인 (L0와 공유 계층 분리, inbox 격리) | ★★ |
| 2026-09 | [CoMemBench](https://arxiv.org/abs/2609.32192) | 공유를 넓힐수록 정보는 늘지만 격리가 약해지는 트레이드오프. 워크플로 구조에 따라 메모리 방식의 순위가 바뀜 | 초록 | 확인 (리포 경계 격리) | ★★ |
| 2026-09 | [Epistemic Admission in Shared Agent Memory](https://arxiv.org/abs/2609.30813) | 합의, 일관성, 출처 권위가 각각 거짓을 공유 메모리에 들이는 통로. 입장 여부가 주장의 진위보다 두 번째 출처의 형식을 따라감 | 초록 일부 | **반론**: 독립 확인 횟수(support)를 신뢰도로 쓰는 v2 규칙 → 변경 3 | ★★★ |
| 2026-09 | [TRACE: Governing Memory Validity](https://arxiv.org/abs/2609.33517) | 진화하는 다중 에이전트 시스템의 메모리 유효성 관리. 세부 미확인 | 단편 | 참고 | ★ |
| 2026-10-02 | [Mem++](https://arxiv.org/abs/2610.02002) | 쓰기 시점 정제 대신 읽기 시점 선택. 문서를 날짜·작성자와 함께 원문으로 보존하고, 질문 시점 이전 문서만 검색. 조직 메모리 벤치마크(OrgMemBench)에서 가장 강한 메모리 기준선보다 8.0~13.1점 높음 | 초록(미러) | **신규** → 변경 1 | ★★★ |
| 2026-10 | [Agent Skill Evolution](https://arxiv.org/abs/2610.04832) (v2 반영) | 구체적 명령·경로를 담은 규칙이 효과. 에이전트 판단에 맡긴 로딩은 효과의 51%만 유지. 개정된 skill의 60%가 처음보다 길어짐 | 초록 | 확인 | ★★★ |
| 2026-10 | [Agent Skills' Downstream Utility](https://arxiv.org/abs/2610.08875) | 효용을 같은 모델·하네스에서 skill 유무 통과율 차이로 정의. 관련 있는 skill이 항상 성능을 올리지는 않는다는 관찰에서 출발. SkillsBench 87과제, 구성 9개, 후보 skill 37,596개 | 초록 | 보강 → 변경 5 | ★★★ |
| 2026-10-09 | [SkillMorph](https://arxiv.org/abs/2610.11858) (Trajectory-Guided Fault Localization) | 성공·실패 궤적을 비교해 skill의 어느 부분이 문제인지 찾아 고침. AI 연산자(operator) 커널 개발 팀이 개정 PR 6건을 실제로 수용 | 초록 | 보강 → 변경 7 | ★★ |
| 2026-10 | [MemForm](https://arxiv.org/abs/2610.14431) | 메모리 형성 경로 5가지(내용·증거·범위·선택·순서)의 오염 벤치마크. 진짜 성공 경험도 형성 방식에 따라 잘못된 행동을 낳고, 정리 순서만 바꿔도 행동이 바뀜. 시험한 방어는 부분적 | 초록 | **신규** → 변경 12 | ★★★ |
| 2026-10 | [XferAgent](https://arxiv.org/abs/2610.19581) | 이종 에이전트 프레임워크 간 경험 전이. 공유 전에 과제 고유·실행 민감 정보를 지우고 원 과제는 로컬에 둠. 형식적 프라이버시 보장은 없다고 명시 | 요약 | 보강 → 변경 9 | ★★ |
| 2026-10 | [MetaShare](https://arxiv.org/abs/2610.21887) (v2 반영) | 실패한 시도까지 공유 | 초록 | 확인 | ★★ |
| 2026-10-21 | [MCCL](https://arxiv.org/abs/2610.29357) (Memory-Centric Continual Learning) | 메모리는 무엇을 검색하느냐가 아니라 미래 행동을 개선하느냐로 평가해야 한다. 생애주기 정책, 행동 중심 평가, 메모리 스케일링 틀 제시 | 요약 | 보강 → 변경 5 | ★★★ |
| 2026-10 | [Tether](https://arxiv.org/abs/2610.25123) (Memories That Outlive Their Reasons) | 메모리를 근거에 묶음. 근거가 깨진 객체의 배포율 0.3%(A-Mem·Graphiti 9%, Mem0 42%), 전수 검증보다 검증 호출 37% 감소. 근거 관계가 판정과 다른 세션에서 들어오면 9.4~22.1%로 악화 | 초록 + 집계 사이트 | **신규** → 변경 4 | ★★★ |
| 2026-10 | [Who Approved This?](https://arxiv.org/abs/2610.28683) | 핀테크 스타트업 사례. main 머지 71건에서 확인한 승인이 에이전트가 제출한 것이었고, 누구의 결정도 기록되지 않아 재구성할 수 없었음. 무엇을 기록해야 하는지 제안 | 요약 | **신규** → 변경 6 | ★★★ |
| 2026-10 | [Skill Dreaming](https://arxiv.org/abs/2610.36188) | 머지된(검증된) PR 이력에서 리포 전용 skill 라이브러리를 만들고 새 PR마다 갱신. SWE-bench Pro 해결률 79% → 88% | 서론 일부 | **신규** → 변경 7 | ★★★ |
| 2026-10 | [Security Skills for Linux Kernel Vulnerability Detection](https://arxiv.org/abs/2610.25705) | 시스템 SW와 직결되나 결과 미확인 | 제목 | 확인 필요 | ★ |
| 2026-10 | [COLLABMEM](https://aclanthology.org/2026.emnlp-main.1194/) (EMNLP 2026) | 다중 에이전트 협업 메모리 연산 진단 벤치마크. 평가 축 미확인 | 서지 | 참고 | ★ |
| 2026-10-22 | [Agent Skills, AAIF로 이관](https://claude.com/changelog/agent-skills-agentic-ai-foundation) | Anthropic이 Agent Skills 개방 표준을 Linux Foundation 산하 AAIF에 기증. MCP와 같은 재단. AGENTS.md도 AAIF 소속 | 직접 (AGENTS.md는 요약) | 확인 (도구 중립 형식) | ★★ |
| 2026-10-28 | [GitHub Copilot Memory 정식 출시, Dreaming 프리뷰](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work) (v2 반영) | 메모리는 직접 수정, 지시·skill 파일 변경은 PR. 기본 꺼짐 | 요약 | 확인 | ★★ |
| 2026-11 | [Delivered, Not Used (MemUse)](https://arxiv.org/abs/2611.01718) | 평가 단위를 "맥락 속 전달"로 잡음: 전달된 항목, 직전 맥락, 다음 행동, 결과. 판정 에이전트가 정보 품질·사용·효과를 채점하고, 판정자가 증거를 실제로 읽었는지는 프로그램 검사로 확인 | 초록 | **신규** → 변경 5 | ★★★ |
| 2026-11 | [What Is This Memory Useful For?](https://arxiv.org/abs/2611.03930) | 메모리 효용은 과제 조건부. 같은 메모리를 과제별로 있을 때와 없을 때 비교해야 함. 측정은 세션과 판독 모델을 바꿔도 대체로 유지되지만 개별 판정은 흔들림 | 초록 | **반론**: 단일 중요도 점수 → 변경 5 | ★★★ |
| 2026-11 | [How Agent Skills Evolve](https://arxiv.org/abs/2611.04456) | GitHub의 skill 84,200개와 관련 커밋 750,898개 분석. skill에는 호출 가능·귀속 가능·위치 특정 가능·추적 가능하게 만드는 유지관리 인프라가 필요하다고 결론 | 초록·결론 일부 | 보강 → 변경 4 | ★★★ |
| 2026-11-06 | [MemoryDojo](https://arxiv.org/abs/2611.09721) | 다중 세션 장기 궤적 155개, 메모리 시스템 5종. 모든 메모리 시스템이 오염에 취약하고, 메모리를 겨냥해 최적화한 오염은 효과가 더 큼 | 초록 | 확인 (inbox 격리, 단계 배포) | ★★ |
| 2026-11 | [Who Remembers What? (MixUA)](https://arxiv.org/abs/2611.10439) | 교훈마다 공유 범위(사용자-에이전트 쌍, 사용자, 에이전트, 전역)를 배정. 사용자 5명·에이전트 7개 설정에서 메모리 없음 대비 최대 +16점, 단일 전역 메모리 대비 최대 +5점. 선호 최대 90% 유지, 금지 범위 유출은 프로브 기준 0.02% 이하 | 초록 | 확인·보강 → 변경 9 | ★★★ |
| 2026-11-18 | [MemoSync](https://arxiv.org/abs/2611.24165) | 개발자와 에이전트가 메모리를 함께 관리. 132명 실험에서 자동 메모리·정적 설정보다 과제 점수가 높음(2차 보도 수치: 자동 47.7%, Markdown 51.1%, MemoSync 59.8%). 개발자 9명 1주 배포 | 결론 일부 + 2차 | 보강 → 변경 13 | ★★ |
| 2026-11 | [OpenKAGE](https://arxiv.org/abs/2611.24302) (v2 반영) | 텍스트 경험은 공유 그래프로 통합, skill은 원문 그대로 작성자가 관리, 개인 기억은 로컬 | 초록 | 확인 | ★★ |
| 2026-11 | [EvoTER](https://arxiv.org/abs/2611.27797) | 공유 skill 라이브러리 개정 중 완전 과제 성공을 올린 것만 유지 | 요약 (번호 확인 필요) | 확인 (릴리스 관문) | ★ |
| 2026-11 | [SkillLens](https://arxiv.org/abs/2611.28706) | skill 개정을 에이전트 행동·과제 결과의 변화와 연결해 보여 주고, 모델이 만든 설명과 수정은 사람이 검토. 20명 사용자 연구에서 기준 방식보다 쓰기 쉽고 부담이 적음 | 초록 | 보강 → 변경 13 | ★★ |
| 2026-11 | [Carried-Over and Agent-Native Threats](https://arxiv.org/abs/2611.30932) | ClawHub skill 48,682개 전수 분석. 의존성 위험이 처음부터 취약한 채 넘어오고 잘 고쳐지지 않음. 에이전트 입력에서 명령·코드 실행까지 이어지는 경로가 확인된 skill 315개. 패키지 분석이 놓치는 에이전트 고유 경로 두 가지: SKILL.md 안의 설치 지시, 자격증명의 stdout 출력 | 초록 | 보강 → 변경 11 | ★★★ |
| 2026-11 | [BECOS](https://arxiv.org/abs/2611.40983) | 코딩 팀 메모리. 주장·증거·발화자를 함께 추적. 실제 팀 질문에서 9회 중 8회 정답(메모리가 없으면 0회) | 요약 (실체 확인 필요) | 확인 (스키마) | ★ |
| 2026-11 기준 | Claude Code의 팀 공유 수단 | 공식 팀 메모리 기능은 확인되지 않음. 서브에이전트 `memory: project`는 `.claude/agent-memory/<agent>/`에 저장되고 git으로 공유 가능(03 문서 1.6) | 문서 직접(일부 요약) + 2차 | 보강 (L1 수단 추가) | ★★ |
| NeurIPS 2026 | [Shared Memory Is Not Primary Evidence](https://neurips.cc/virtual/2026/172661) | 거짓 주장 수용률이 낮아도 선별 검증 덕분인지 그냥 기권한 덕분인지 구분할 수 없음. 올바른 주장 유지율과 함께 재야 함. 원 증거를 주자 Gemini의 올바른 주장 수용이 23/23으로 올랐고, Qwen은 24/24로 높은 수준을 유지 | 초록 | 보강 → 변경 2·5 | ★★ |
| 2026-10~11 | 펌웨어·임베디드 | LoopHIL(2610), EmbedGym(2611) 외에 팀 지식 공유를 다룬 신규 연구는 찾지 못함 | — | 확인 (HIL·에뮬레이터 평가) | ★★ |

### 2.2 직전 구간 자료 중 설계에 직접 영향 (2026-06 ~ 09-06)

| 날짜 | 자료 | 핵심 내용 | 확인 | v2 영향 |
|---|---|---|---|---|
| 2026-06 | [TRACE](https://arxiv.org/abs/2606.13174) | 사용자의 교정을 원자적 규칙으로 바꾸고, 에이전트가 끝내기 전에 통과해야 하는 실행 체크로 컴파일. 모의 사용자 실험에서 반복 위반과 교정 횟수를 줄이면서 성공률은 유지. 메모리만으로는 준수를 강제하지 못한다는 주장 | 초록 | **신규** → 변경 8 |
| 2026-06 | [Manufactured Confidence](https://arxiv.org/abs/2606.29279) | 메모리 제품의 정리 과정이 단서를 지워 확신에 찬 사실로 만든다. 추출 모델 4종 모두 5건 중 4~5건에서 단서 제거. 출처 표시가 있든 없든, 위조된 "공식 기록" 표시든 똑같이 받아들임. "reportedly"를 붙여도 행동 차이 없음. 시험한 모델 중 가장 강한 모델만 전해 들은 말을 구분. 원문 저장은 이 문제를 피함 | 초록 + 2차 (번호 확인 필요) | **반론**: 리듀서의 정제 → 변경 1·2 |
| 2026-06 | [SkillWiki](https://arxiv.org/abs/2606.16523) | Git 방식 관리로 skill 진화를 추적·리뷰·되돌리기 가능하게 함 | 요약 | 확인 (Knowledge-as-Code) |
| 2026-07 | [From Registry to Repository](https://arxiv.org/abs/2607.00911) | registry skill 18,463개, 개인 사용 skill 23,199개 분석. 재사용은 대부분 일회성 복사. 도입 후 53%는 수정되지 않고, 수정은 대부분 추가뿐이며, 원본의 후속 갱신을 거의 반영하지 않음 | 요약 | **신규** → 변경 10 |
| 2026-07 | [Accumulated Behavioral Rules](https://arxiv.org/abs/2607.13091) | 수용된 리뷰 코멘트를 버전 관리되는 지시 파일의 규칙으로 쌓아 다음 세션에 로드. 범위는 단일 코드베이스의 행동 제약 | 요약 | 확인 (리뷰 반영 포착) |
| 2026-07-31 | [SAP: Shared Organizational Memory for Enterprise Coding Agents](https://arxiv.org/abs/2608.00122) | SAP 일부 팀 실배포. 기여자 승인 후 포착 → 큐레이션 → 보안·개인정보 검사 → 이후 에이전트에 제공. 2026-07-22 기준 기여 900건 중 483건(53.7%)이 메모리를 1개 이상 만들었고 417건(46.3%)은 0개, 큐레이션된 메모리 1,144개. 저자들은 이 수치가 규모와 처리량일 뿐 검색 관련성이나 효용은 아니라고 명시 | 초록 | 확인 (구조), 보강 (수율, 4.17) |
| 2026-08 | [SkillEval](https://arxiv.org/abs/2608.06891) | skill과 평가 과제의 일치가 하류 성능을 크게 좌우 | 요약 | 보강 → 변경 5 |
| 2026-08 | [MOOSEDev: Ontology-Grounded Project Memory](https://arxiv.org/abs/2608.13662) | 실배포 메모리. 노트를 결정·제약·근거·교훈·안티패턴으로 유형화하고, 운영 중인 벡터 메모리 도구와 비교 | 요약 | 확인 (유형 체계) |
| 2026-08 | [DreamBench-SWE](https://arxiv.org/abs/2608.20664) | 다중 세션 메모리 위생 벤치마크. 180과제 통과 수: 외부 메모리 없음 21, 원문 그대로의 이벤트 메모리 82, 유형화와 원문 참조를 함께 쓴 파이프라인 83. 정교한 파이프라인이 단순 원문 기록을 이기지 못함 | 2차 요약 | **반론**: 파이프라인 복잡도 → 변경 14 |
| 2026-08 말 | [Repo2Skill-Evo](https://arxiv.org/abs/2608.21964) | 릴리스 후 리포 skill은 경고 없이 낡는다. 리포 57개, 릴리스 전환 105개. 최상위 에이전트 6종도 낡은 부분 수정 F1 29.9~69.7%. 누락과 과잉 수정이 주된 실패. skill을 출처 릴리스를 기록한 버전 자산으로 다루라고 권고 | 초록 | **신규** → 변경 4 |

### 2.3 그 이전 자료 중 이번에 다시 본 것

| 날짜 | 자료 | 내용 | 다시 본 이유 |
|---|---|---|---|
| 2026-01 | [Are We All Using Agents the Same Way? (MSR 2026)](https://arxiv.org/abs/2601.20106) | 에이전트 PR 9,427건. 수용률은 비슷하지만 주변부 개발자가 체크 없이 머지하는 경향이 더 강함(전체 체크 통과율 43.1%, 핵심 개발자 51.2%). 수용된 PR이 main에 도달하는 비율도 낮음(77.8% 대 85.8%). 일부 주변부 개발자는 에이전트를 훨씬 많이 씀(평균 6.08건 대 3.73건) | 상향평준화 대상의 검증 공백 → 변경 6 |
| 2026-01 | [On the Impact of AGENTS.md Files on Efficiency](https://arxiv.org/abs/2601.20404) | AGENTS.md가 실행 시간과 토큰을 줄이고 완료율은 비슷 | v2 ④가 인용한 "컨텍스트 파일은 성공률을 낮춘다"(2602.11988)와 상충 |
| 2026 | [Khatri (REALM 2026)](https://aclanthology.org/2026.realm-1.5/) | Claude Code·Codex, 실제 과제 17개, 288회 실행으로 컨텍스트 주입 전략 비교. 기존 근거가 엇갈린다고 정리 | 같은 이유. 코어를 작게 두는 원칙은 유지하되, 효과는 사내 평가로 확인 |
| 2026-02 | [Skill-Inject](https://arxiv.org/abs/2602.20156) | 주입-과제 쌍 202개. 최상위 모델에서 공격 성공률 최대 80% | 변경 11 |
| 2026-04 | [skill 공급망 위험 연구 (2604.02837)](https://arxiv.org/abs/2604.02837) | 동시기 조사(skill 42,447개 중 26.1% 취약, 02 문서의 Agent Skills in the Wild와 같은 수치로 보임)와 2026-01 한 커뮤니티 마켓의 skill 1,184개 이상 침해 사례를 인용 | 변경 11 |
| 2026-04 | [Governable Consensus Layer](https://arxiv.org/abs/2604.17883) | 요청·증거·승인 책임을 잇는 다섯 가지 기록과 세 가지 고정 출처 검사 | 변경 6 |

---

## 3. v2 구성요소별 점검

| v2 구성요소 (01 문서) | 최근 근거 | 판정 | v2.1 조치 |
|---|---|---|---|
| 공용 KB 중심, 4계층 (3.2) | MixUA, CoMem, OpenKAGE, SAP 배포, Spec-Driven Development | 확인 | 범위 배정을 큐레이터의 명시적 출력으로 (변경 9) |
| L1을 코드 리포에 (3.2) | Claude Code와 Codex 모두 팀 공유는 여전히 리포 파일. Copilot도 지시 파일 변경은 PR | 확인 | 서브에이전트 project memory를 L1 수단에 추가 (03 문서 1.6) |
| 지식 단위 유형·스키마 (3.3) | MOOSEDev, BECOS, How Agent Skills Evolve | 확인·보강 | `sources`, `depends_on`, `verified_at`, `echo` 필드 추가 (4.15) |
| 독립 확인 횟수 `support` (3.3, 3.4 ③) | Epistemic Admission | **반론** | 에코 제외 (변경 3) |
| `verification` 필드 (3.3) | Manufactured Confidence | 보강 | 병합 시 가장 약한 등급 유지, 미검증은 자동 로드 금지 (변경 2) |
| 이벤트 기반 포착 (3.4 ①) | TRACE, Accumulated Behavioral Rules, Skill Dreaming | 확인·보강 | 머지된 PR 이력 채굴 추가 (변경 7) |
| 큐레이터 1차 분류 (3.4 ③) | MemForm, SkillMorph, Carried-Over Threats, Shared Memory Is Not Primary Evidence | 보강 | 정제 재현성, 결함 위치 찾기, 공급망 검사, 큐레이션 오류 지표 (변경 5·7·11·12) |
| 사람 판정 (3.4 ④) | Who Approved This?, MSR 2026, SkillLens, MemoSync | 보강 | 사람 승인만 인정, 행동 변화 비교 화면 (변경 6·13) |
| 강제 단계 사다리 (3.4 ⑤) | TRACE, MSR 2026 | 보강 | "완료 전 체크" 단계 추가 (변경 8) |
| 배포·버전 고정 (3.4 ⑥) | From Registry to Repository | 보강 | 복사 금지, 참조 배포 (변경 10) |
| 관측·골든 태스크 (3.4 ⑦) | MCCL, MemUse, 과제 조건부 효용, Downstream Utility, SkillEval, EvoTER | 보강, 일부 **반론** | 전달 → 사용 → 효과, 과제 조건부 효과 (변경 5) |
| 유지·만료 (3.4 ⑧) | Tether, Repo2Skill-Evo, How Agent Skills Evolve, Mem++ | 보강 | 근거 테더, 릴리스 이벤트 재검증, 원문 보존 (변경 1·4) |
| 상시 주입 점수 (3.5) | 과제 조건부 효용, Agent Skill Evolution | 보강 | "의외성"을 관련 과제에서 모델 버전마다 다시 측정 (변경 5) |
| 컨텍스트 최소화 근거 (1장 ④) | 2601.20404, Khatri(REALM 2026) | 근거 엇갈림 | 원칙은 유지. "컨텍스트 파일은 해롭다"를 단정하지 않고 사내 평가로 확인 |
| 안전 (3.7) | MemoryDojo, MemForm, Carried-Over Threats, XferAgent | 확인·보강 | 형성 과정 보호, 누출 카나리 시험 (변경 9·11·12) |
| 다양성 (3.8) | CoMem(동질화) | 확인 | 동질화 측정 방법은 열린 질문 (5장) |
| 로드맵 0단계 (4장) | DreamBench-SWE, SAP 배포 | **반론** | 단순 원문 검색 기준선과 비교 (변경 14) |
| 도구 중립 형식 (3.1) | Agent Skills와 AGENTS.md의 AAIF 소속 | 확인 | 유지 |

---

## 4. v2.1 설계 변경

우선순위 A는 지금 바로(v2 로드맵 0단계부터), B는 1~2단계에, C는 확장 단계에 반영한다.

| # | 변경 | 우선순위 | 비용 |
|---|---|---|---|
| 1 | 원문 claim 보존과 정제본 분리 | A | 낮음 |
| 2 | 불확실성은 문구가 아니라 행동으로 | A | 낮음 |
| 3 | 독립 확인을 엄격하게 (에코 제외) | A | 낮음 |
| 4 | 근거 테더와 릴리스 기준 재검증 | B | 중간 |
| 5 | 관측: 전달 → 사용 → 효과 | B | 중간 |
| 6 | 사람 승인 출처와 필수 검증 | A | 낮음 |
| 7 | 머지된 PR 이력을 두 번째 포착 경로로 | B | 중간 |
| 8 | 강제 사다리에 "완료 전 체크" 추가 | B | 중간 |
| 9 | 공유 범위 배정과 기밀 누출 시험 | B | 낮음 |
| 10 | 공유는 참조로, 복사 금지 | B | 낮음 |
| 11 | skill 공급망 검사 강화 | A | 낮음 |
| 12 | 정제 과정의 재현성 | C | 중간 |
| 13 | 개발자 가시성 (세션 요약, 리뷰 화면) | C | 중간 |
| 14 | 단순 기준선과 비교 | A | 낮음 |

### 변경 1. 원문 claim 보존과 정제본 분리 [A]

- **무엇을**
  - inbox의 claim을 처리한 뒤에도 지우지 않고 읽기 전용 원문 보관소(`archive/`)로 옮긴다. 원문에는 작성 시각, 세션, 작성자(익명 ID), 증거가 그대로 남는다.
  - 정제된 항목은 `sources` 필드로 원문 claim ID를 가리킨다.
  - 원문 보관소는 어떤 세션에도 자동 로드하지 않는다. 검색으로만 열고, 날짜를 표시하며, 특정 시점 이전 자료만 보는 필터를 둔다.
  - 정제본이 의심스러우면 원문에서 다시 만든다. Knowledge-as-Code로 말하면 원문은 소스, 정제본은 빌드 결과물이다.
- **왜**
  - Mem++: 쓰는 시점에 정제하지 않고 원문을 날짜·작성자와 함께 보존한 뒤 읽는 시점에 고르는 방식이, 조직 메모리 벤치마크에서 가장 강한 메모리 기준선보다 8.0~13.1점 높았다.
  - DreamBench-SWE: 원문 그대로의 이벤트 기록이 유형화 파이프라인과 거의 같은 성적을 냈다.
  - Manufactured Confidence: 원문 저장은 정리 과정이 확신을 부풀리는 문제를 피한다.
- **v2와 다른 점**: v2도 삭제 대신 대체 관계(SUPERSEDE)로 이력을 남기지만, 원문 claim의 보존과 정제본에서 원문으로 가는 연결은 정하지 않았다.
- **주의**: 비밀값·개인정보 검사를 통과한 원문만 보관한다. L1 원문은 프로젝트 리포에, L2·L3 원문은 KB 리포에 둬서 접근 권한을 그대로 따른다.

### 변경 2. 불확실성은 문구가 아니라 행동으로 [A]

- **무엇을**
  1. `verification`이 `observed-once`나 `inferred`인 항목은 상시 코어와 조건부 규칙 채널에 넣지 않는다. 검색 채널에만 둔다.
  2. 미검증 지식을 규칙으로 꼭 내보내야 한다면 "~일 수 있다" 대신 확인 행동을 적는다. 예: "적용 전 `tests/hil/spi_cs_glitch.py`로 확인할 것."
  3. 여러 claim을 병합(MERGE)할 때 `verification`은 가장 약한 등급을 따른다. 새 증거를 붙여야만 올라간다. 정리 과정만으로는 등급이 오르지 않는다.
  4. 원문에 있던 단서 표현("~라고 함", "추정")이 정제본에서 사라졌는지 큐레이터 검사 항목에 넣는다.
  5. 규칙에서 증거(커밋·테스트 링크)로 바로 갈 수 있게 한다. 에이전트가 지식을 쓰는 순간에 1차 증거를 확인할 수 있어야 한다.
- **왜**
  - Manufactured Confidence: LLM 정리 과정은 단서를 지운다(추출 모델 4종 모두 5건 중 4~5건). 에이전트는 "reportedly"가 붙은 진술도 단정문과 똑같이 따랐다. 불확실성 문구로는 에이전트 행동이 바뀌지 않는다는 뜻이다. 시험한 모델 중 가장 강한 모델만 전해 들은 말을 구분했으므로, 최상위 모델을 쓰지 않는 에이전트가 많을수록 위험이 크다.
  - Shared Memory Is Not Primary Evidence: 원 증거를 함께 주자 올바른 주장의 수용률이 올라가거나 높은 수준을 유지했다. 거짓을 막느라 올바른 지식까지 버리지 않으려면, 에이전트가 증거를 직접 볼 수 있어야 한다.

### 변경 3. 독립 확인을 엄격하게 (에코 제외) [A]

- **무엇을**: `support`에는 다음 조건을 모두 만족하는 확인만 센다.
  1. 증거가 서로 다르다. 다른 커밋, 다른 테스트 실행, 다른 보드나 로그여야 한다.
  2. 확인한 세션이 그 항목이나 그 원문을 미리 로드하지 않았다. 로드한 뒤 같은 말을 했다면 "에코"로 따로 센다(`echo` 필드). 에코는 신뢰도에 반영하지 않는다.
  3. 1차 자료(커밋, 테스트, 측정, 데이터시트·errata)가 근거다. 다른 KB 항목만을 근거로 삼은 claim은 확인으로 세지 않는다.
- **어떻게**: v2의 사용 기록에 이미 "세션이 로드한 KB ID"가 있다. claim에 `loaded_before`(그 세션이 먼저 로드한 KB ID)를 자동으로 붙이고, 큐레이터가 support를 계산할 때 뺀다.
- **왜**: Epistemic Admission은 합의, 일관성, 출처 권위가 각각 거짓을 공유 메모리에 들이는 통로이며, 입장 여부가 주장의 진위보다 두 번째 출처의 형식을 따른다고 보고했다. 600개 에이전트가 같은 KB를 읽는 환경에서는 KB에서 읽은 내용이 다시 claim으로 올라와 스스로를 확인하는 순환이 쉽게 생긴다.
- **한계**: 에이전트가 검색으로 읽은 내용이나 개발자에게서 전해 들은 내용은 로드 기록에 남지 않는다. 에코 판별은 완전하지 않으므로, 승격에는 여전히 서로 다른 1차 증거 2건 이상을 요구한다.

### 변경 4. 근거 테더와 릴리스 기준 재검증 [B]

- **무엇을**
  - 스키마에 `depends_on`과 `verified_at`을 추가한다.
    - `depends_on`: 항목이 기대는 근거. 코드 심볼·경로, 문서 개정판, 도구·SDK·BSP 버전, 다른 KB 항목.
    - `verified_at`: 마지막으로 검증한 커밋, 릴리스, 보드 리비전.
  - 근거가 바뀌거나 깨지면 CI가 항목을 "재검증 대기"로 바꾸고 규칙 채널에서 뺀다. 검색에는 경고와 함께 남긴다. 근거 변경의 예는 앵커 코드 변경, 새 errata 개정판, 툴체인·SDK 업그레이드다.
  - **hazard는 예외다.** 재검증 대기여도 계속 로드하고 재검증 순서만 앞당긴다. 낡은 경고를 따르는 비용이 경고가 빠져 생기는 사고보다 작다.
  - 릴리스 이벤트(칩 리비전, SDK·BSP, 툴체인)가 생기면 `applies_to`가 겹치는 항목을 한꺼번에 재검증 대기열에 넣는다.
  - 근거 관계는 claim을 만들 때 함께 기록한다. 나중에 따로 붙이면 정확도가 떨어진다(Tether).
- **왜**
  - Tether: 메모리를 근거에 묶자 근거가 깨진 객체의 배포율이 0.3%로 비교 시스템(9~42%)보다 크게 낮았고, 전부 다시 검증하는 것보다 검증 호출이 37% 적었다.
  - Repo2Skill-Evo: 릴리스 후 skill은 경고 없이 낡았고, 최상위 에이전트 6종도 낡은 부분을 F1 29.9~69.7%로만 고쳤다.
  - How Agent Skills Evolve: skill에는 호출 가능, 귀속 가능, 위치 특정 가능, 추적 가능하게 만드는 유지관리 인프라가 필요하다.
- **주의**: 자동 수정은 누락과 과잉 수정이 모두 많았다(Repo2Skill-Evo). 큐레이터는 재검증 표시와 수정 제안 PR까지만 하고, 반영은 사람이 승인한다.

**네 가지 유지관리 요건과 v2.1 장치**

| 요건 (How Agent Skills Evolve) | v2.1 필드·장치 |
|---|---|
| 호출 가능 (triggerable) | `applies_to`, skill 설명문 |
| 귀속 가능 (attributable) | `evidence`, `sources`, 작성자·승인자 기록 |
| 위치 특정 가능 (localizable) | 코드 앵커, `depends_on` |
| 추적 가능 (traceable) | 해시 ID, `supersedes`, `verified_at`, git 이력 |

### 변경 5. 관측: 전달 → 사용 → 효과 [B]

- **무엇을**
  1. **전달**: 세션마다 어떤 항목(ID·버전)이 어떤 경로로(코어, 경로 조건, skill 호출, 검색) 컨텍스트에 들어왔는지 기록한다. Claude Code에서는 InstructionsLoaded hook과 skill 호출 기록으로 구현할 수 있다(03 문서 1.4).
  2. **사용**: 표본 세션에서 판정 에이전트가, 전달된 항목이 다음 행동에 반영됐는지 본다. 판정자가 궤적을 실제로 읽었는지는 프로그램 검사로 확인한다(MemUse 방식).
  3. **효과**: CI 결과, 리뷰 재작업, 개발자 피드백과 연결한다.
  4. **과제 조건부 효과**: 항목마다 `applies_to`가 맞는 골든 태스크에서 KB 유무를 비교해 효과를 잰다. 관련 과제에서 효과가 0 이하인 항목은 강등한다. 모델을 바꿀 때마다 다시 잰다.
  5. **큐레이션 오류**: 잘못된 claim을 승인한 비율과 올바른 claim을 반려한 비율을 함께 잰다. 승인율만 보면 모든 것을 반려하는 큐레이터가 가장 안전해 보인다.
- **왜**
  - MCCL: 메모리는 미래 행동을 개선하는지로 평가해야 한다.
  - MemUse: 사용 시점 평가 틀을 제시했다. 전달됐지만 쓰이지 않는 메모리를 드러낸다.
  - Downstream Utility, SkillEval: 관련 있어 보이는 skill도 성능을 올리지 못할 수 있고, 과제와의 일치가 효과를 좌우한다.
  - What Is This Memory Useful For?: 같은 메모리도 과제에 따라 효용이 다르다.
  - Shared Memory Is Not Primary Evidence: 거짓 수용률과 올바른 주장 유지율을 함께 재야 한다.
- **v2와 다른 점**: v2의 "로드·적용·도움·해로움" 카운터는 에이전트 자가 보고에 기대는 부분이 있고, 항목마다 점수가 하나다. v2의 상시 주입 점수(심각도 × 적용 범위 × 의외성 × 신뢰도)는 유지한다. 다만 "의외성"은 관련 과제에서 KB 유무로 모델 버전마다 다시 잰 값으로 바꾼다.

**추가 지표** (01 문서 3.9 표에 더한다)

| 지표 | 뜻 | 목표 |
|---|---|---|
| 전달 대비 사용 비율 | 전달된 항목 중 다음 행동에 반영된 비율. 낮으면 적용 조건이나 설명이 잘못됐거나 쓸모가 없음 | ↑ |
| 과제 조건부 효과 | 관련 골든 태스크에서 KB 유무 통과율 차이 | ↑, 0 이하면 강등 |
| 큐레이션 오류 | 잘못된 claim 승인률, 올바른 claim 반려율 | 둘 다 ↓ |
| 에코 비율 | 확인 보고 중 항목을 먼저 로드한 세션에서 나온 비율 | 모니터링 |
| 재검증 대기 | 재검증 대기 항목 수와 대기 기간 (hazard 별도 집계) | ↓ |

### 변경 6. 사람 승인 출처와 필수 검증 [A]

- **무엇을**
  1. KB 리포와 프로젝트 리포의 지식 경로(AGENTS.md, `.claude/`, `docs/agent/`)에 브랜치 보호를 건다. CODEOWNERS 승인은 사람만 할 수 있게 하고, 큐레이터 봇 계정에는 승인 권한을 주지 않는다.
  2. 로컬 에이전트는 개발자 본인 계정으로 동작하므로 계정만으로는 사람과 구분되지 않는다. 조직 플러그인의 PreToolUse hook으로 에이전트의 승인·머지 명령(예: `gh pr review --approve`, `gh pr merge`)을 막는다. hook만으로 완전히 막을 수는 없으므로 브랜치 보호와 함께 쓴다.
  3. 새 커밋이 올라오면 기존 승인을 무효화한다(GitHub 브랜치 보호의 "Dismiss stale pull request approvals when new commits are pushed"). 승인이 실제로 본 diff에 묶이게 하기 위해서다.
  4. PR 템플릿에 판정 이유를 한 줄 적는 칸을 둔다. 큐레이터 PR에는 근거 링크가 자동으로 붙지만, 왜 승인하거나 반려했는지는 사람이 적는다.
  5. 코드 리포에서도 에이전트가 만든 PR은 필수 체크(빌드, 테스트, KB lint)를 통과해야만 머지할 수 있게 한다.
- **왜**
  - Who Approved This?: main 머지 71건에서 확인한 승인이 에이전트가 제출한 것이었고, 누구의 결정도 기록되지 않아 나중에 재구성할 수 없었다.
  - MSR 2026: 경험이 적은 개발자일수록 에이전트 PR을 체크 없이 머지하는 경향이 강했다. 상향평준화의 대상이 검증도 가장 적게 한다면, 검증은 선택이 아니라 시스템 기본값이어야 한다.
  - 기록 구조는 Governable Consensus Layer(요청·증거·승인 책임 연결)와 GitHub의 [Unified Agent Session Specification](https://github.github.com/gh-aw/specs/unified-agent-session-specification/) 초안(출처가 붙은 시간순 세션 증거)을 참고할 수 있다.

### 변경 7. 머지된 PR 이력을 두 번째 포착 경로로 [B]

- **무엇을**
  - 세션 이벤트 포착에 더해, 머지된 PR을 주기적으로 채굴해 L1 후보를 만든다. 특히 버그 수정 PR과 리뷰 토론이 있었던 PR이 대상이다. 머지된 PR은 리뷰와 CI를 이미 통과했으므로 세션 기록보다 증거 수준이 높다.
  - KB가 비어 있는 프로젝트의 L1 초기 구축에 쓴다. 같은 PR 이력에서 골든 태스크도 만든다(v2 로드맵 0단계와 같은 재료).
  - 항목에 해로움 신고가 쌓이면 바로 퇴역시키지 않는다. 그 항목이 로드된 성공·실패 궤적을 비교해 어느 문장이 문제인지 찾고 REFINE을 제안한다.
- **왜**
  - Skill Dreaming: 검증된 PR 이력에서 리포 전용 skill을 만들고 계속 갱신해 SWE-bench Pro 해결률을 79%에서 88%로 올렸다(서론 수치, 확인 필요).
  - SkillMorph: 궤적 비교로 skill의 문제 부분을 찾았고, 실제 개발 팀이 그 개정 PR 6건을 수용했다.
  - TRACE, Accumulated Behavioral Rules: 교정과 수용된 리뷰 코멘트를 규칙으로 쌓으면 반복 실수가 줄었다.
- **주의**: 채굴 작업은 프로젝트 리포 권한 안에서만 돌린다. L1 후보는 그 프로젝트 담당자만 본다.

### 변경 8. 강제 사다리에 "완료 전 체크" 추가 [B]

- **무엇을**: 반복된 교정을 원자적 규칙으로 바꾸고, 에이전트가 작업을 끝냈다고 선언하기 전에 통과해야 하는 체크로 만든다. 체크에 실패하면 이유와 KB ID를 돌려주고 작업을 계속하게 한다.
  - 예: "SPI 클럭 설정을 바꿨다면 해당 칩의 errata 항목 ID를 PR 설명에 인용했는가?"
  - 예: "ISR 파일을 수정했다면 금지 API 검사 스크립트를 돌렸는가?"
- **어떻게**: Claude Code의 Stop, SubagentStop, TaskCompleted 이벤트가 구현 후보다(03 문서 1.4의 이벤트 목록). 완료를 막는 구체적 동작은 hooks 문서에서 확인해야 한다.
- **왜**: TRACE는 메모리만으로는 준수를 강제할 수 없다고 보고, 교정을 완료 전 실행 체크로 컴파일해 반복 위반을 줄였다.
- **범위**: 체크가 많으면 세션이 길어진다. hazard와 반복 실수에만 쓰고, lint로 옮길 수 있으면 옮긴다.

**v2.1 강제 단계 사다리**

| 단계 | 형태 | 작동 방식 | 개인 역량 의존도 |
|---|---|---|---|
| 0 | 검색 항목 | 에이전트가 찾아야 함 | 높음 |
| 1 | 조건부 규칙 (경로·칩) | 해당 파일을 만지면 반드시 로드 | 중간 |
| 2 | skill (절차+스크립트) | 설명은 항상, 본문은 필요할 때 로드 | 중간 |
| **2.5 (신규)** | **완료 전 체크** | **끝내기 전에 통과해야 함. 실패하면 이유와 KB ID 반환** | **낮음~중간** |
| 3 | lint·정적 분석, PreToolUse hook, 템플릿 | 위반 즉시 차단 | 낮음 |
| 4 | 회귀 테스트, HIL 체크, CI 관문 | 머지 전 강제 | 매우 낮음 |

### 변경 9. 공유 범위 배정과 기밀 누출 시험 [B]

- **무엇을**
  1. 큐레이터가 항목마다 공유 범위(개인, 프로젝트, 도메인, 조직)를 명시적으로 제안한다. 기본값은 가장 좁은 범위이고, 넓히려면 이유(`scope_reason`)를 적는다.
  2. L1에서 L2로 승격할 때 과제 고유 정보(제품 코드명, 고객명, 내부 경로)를 지우고 일반화한 교훈만 올린다.
  3. 누출 카나리 시험: 접근이 제한된 프로젝트의 L1에 무해한 표식 문자열을 심어 두고, L2·L3 빌드 결과물과 큐레이터 출력에 그 문자열이 나타나는지 CI가 매번 검사한다.
- **왜**
  - MixUA: 교훈마다 범위를 배정한 방식이 단일 전역 메모리보다 최대 5점 높았고, 금지된 범위로의 유출은 프로브 기준 0.02% 이하였다.
  - CoMemBench: 공유를 넓힐수록 격리가 약해진다.
  - XferAgent: 공유 전에 과제 고유·민감 정보를 지우지만 형식적 프라이버시 보장은 없다고 밝혔다. 그래서 1차 통제는 v2대로 리포 경계이고, 카나리 시험은 큐레이션 과정에서 그 경계가 새는지 확인하는 장치다.

### 변경 10. 공유는 참조로, 복사 금지 [B]

- **무엇을**
  - L2·L3 지식과 skill은 버전을 고정한 플러그인으로만 배포한다. 프로젝트 리포에 복사해 넣지 않는다.
  - 프로젝트에 맞게 바꿔야 하면 원본 ID를 참조하는 덮어쓰기 파일(overlay)을 둔다. 원본이 갱신되면 덮어쓰기와 충돌하는지 CI가 알려 준다.
  - CI는 프로젝트 리포에서 조직 skill의 복사본(해시 일치 또는 높은 유사도)을 찾으면 참조로 바꾸라고 경고한다.
- **왜**: From Registry to Repository에 따르면 skill 재사용은 대부분 일회성 복사였다. 도입 후 53%는 한 번도 수정되지 않았고, 복사본은 원본의 후속 갱신을 거의 반영하지 않았다. KB를 고쳐도 복사본은 낡은 채로 남는다.

### 변경 11. skill 공급망 검사 강화 [A]

- **무엇을**: v2의 1차 분류 기계 검사(3.4 ③)와 안전 장치(3.7)에 다음을 추가한다.
  - SKILL.md 안의 설치 지시(`pip install`, `npm install`, 원격 스크립트를 내려받아 셸로 실행하는 명령 등)를 금지한다. 의존성은 플러그인을 빌드할 때 고정 버전으로만 넣는다.
  - 스크립트가 환경변수나 자격증명을 stdout으로 출력하는지 검사한다.
  - skill 스크립트 의존성의 취약점 검사(SCA)와 버전 고정.
  - 에이전트 입력이 명령 실행이나 코드 실행으로 이어지는 경로(예: 인자를 그대로 셸에 넘김)를 정적 분석으로 찾는다.
- **왜**
  - Carried-Over and Agent-Native Threats: ClawHub skill 48,682개 중 315개에서 에이전트 입력이 명령·코드 실행까지 이어지는 경로가 확인됐다. 패키지 수준 분석이 놓치는 두 경로가 SKILL.md의 설치 지시와 자격증명의 stdout 출력이다. 의존성 위험은 처음부터 취약한 채로 넘어오고 잘 고쳐지지 않았다.
  - Skill-Inject(2026-02): skill 파일을 통한 주입 공격 성공률이 최상위 모델에서 최대 80%였다.
  - MemoryDojo: 시험한 메모리 시스템 5종 모두 오염에 취약했다. v2의 inbox 격리와 단계 배포는 그대로 유지한다.

### 변경 12. 정제 과정의 재현성 [C]

- **무엇을**: 큐레이터 실행을 소프트웨어 빌드처럼 기록한다.
  - 입력 claim 집합(ID 순 정렬), 큐레이터 프롬프트 버전, 모델, 출력 diff를 남긴다.
  - 입력을 정렬된 순서로 넣어, 같은 입력이면 같은 결과가 나오게 한다.
  - 감사가 필요하면 같은 입력으로 다시 돌려 결과를 비교한다.
- **왜**: MemForm은 정리 순서만 달라도 에이전트 행동이 달라질 수 있고, 진짜 성공 경험도 형성 방식에 따라 잘못된 행동을 낳는다고 보고했다. 무엇이 기록되는지뿐 아니라 어떻게 형성되는지도 보호해야 한다는 결론이다.

### 변경 13. 개발자 가시성 [C]

- **세션 요약**: 세션이 끝날 때 "이번 세션에 들어온 KB 항목" 목록을 보여 주고, 항목마다 "도움 / 무관 / 틀림"을 한 번에 누르게 한다. 이 응답은 변경 5의 사용·효과 판정과 해로움 신고의 입력이 된다.
- **리뷰 화면**: 큐레이터 PR에 텍스트 diff만 붙이지 않는다. 영향받는 골든 태스크의 전후 결과와 대표 궤적의 차이를 함께 붙인다.
- **왜**
  - MemoSync: 개발자와 에이전트가 메모리를 함께 관리할 때 자동 메모리나 정적 설정 파일보다 과제 점수가 높았다(2차 보도 수치 47.7% / 51.1% / 59.8%).
  - SkillLens: skill 개정을 행동 변화와 연결해 보여 주자 진단과 수정의 부담이 줄었다.

### 변경 14. 단순 기준선과 비교 [A]

- **무엇을**: v2 로드맵 0단계의 골든 태스크 평가에 최소 세 조건을 둔다.
  - (a) KB 없음
  - (b) 현재 시스템 (top-20 상시 주입 + 인덱스)
  - (c) 원문 claim 보관소 검색만 제공 (정제 없음)
  - 1단계 이후 v2.1 파이프라인은 (b)와 (c)를 모두 이겨야 한다. 그래야 운영 복잡도가 정당화된다.
- **왜**: DreamBench-SWE에서 원문 그대로의 이벤트 기록(180과제 중 82개 통과)이 유형화 파이프라인(83개)과 거의 같았다. SAP 배포 보고도 처리량만 냈고 효용은 아직 평가 중이다. 정교한 큐레이션이 단순 기록보다 낫다는 것은 아직 가정이다.

### 4.15 v2.1 스키마

01 문서 3.3의 예시에 필드를 더한 것이다. `# v2.1` 표시가 새 필드나 바뀐 규칙이다.

```yaml
---
id: k-7f3a9c2e
type: erratum
title: "XYZ A1: SPI4 40MHz 초과 시 CS 글리치 → 30MHz로 제한"
scope: project:fw-alpha
scope_reason: "XYZ A1을 쓰는 보드에만 해당"      # v2.1: 범위를 넓힐 때 필수 (변경 9)
applies_to:
  paths: ["drivers/spi/**", "board/xyz/**"]
  chips: ["XYZ@A1"]
  branches: ["release/2.x"]
discrepancy:
  believed: "데이터시트 최대치가 50MHz이니 안전"
  actual: "A1은 40MHz를 넘으면 CS 글리치 발생 (errata §2.3)"
evidence:
  - commit: fw-alpha@3c1e9f2
  - test: tests/hil/spi_cs_glitch.py::test_40mhz
  - doc: "XYZ Errata rev C §2.3"
verification: reproduced        # v2.1: 병합하면 가장 약한 등급을 따름 (변경 2)
sources: [c-19ab33f0, c-5d0e7a21, c-8f2c4410]    # v2.1: 원문 claim ID, archive/에 보존 (변경 1)
depends_on:                     # v2.1: 근거. 바뀌면 재검증 대기 (변경 4)
  - symbol: "drivers/spi/xyz_spi.c::xyz_spi_set_clock"
  - doc: "XYZ Errata rev C"
  - tool: "xyz-sdk>=4.2,<5"
verified_at: {commit: fw-alpha@9a41c07, board: "XYZ-EVB A1", date: 2026-11-30}   # v2.1 (변경 4)
support: 2                      # v2.1: 서로 다른 1차 증거로, 항목을 미리 로드하지 않은 세션이 확인한 횟수 (변경 3)
echo: 5                         # v2.1: 항목을 로드한 뒤 같은 내용을 보고한 횟수. 신뢰도에 반영하지 않음
rationale: "CS 글리치 때문에 슬레이브가 프레임을 잘못 래치함"
supersedes: []
review_by: 2027-03-31
stats:                          # v2.1: 전달 → 사용 → 효과 (변경 5)
  delivered: 41
  used: 12
  helpful: 10
  harmful: 0
  task_effect: {tasks: 12, with: 0.83, without: 0.58, measured: 2026-11-30}   # 모델을 바꾸면 다시 잰다
---
```

### 4.16 로드맵 반영

| v2 단계 | 추가되는 v2.1 변경 |
|---|---|
| 0. 기준선 | 14(세 조건 비교), 6(브랜치 보호, 승인 출처, 필수 체크), 11(공급망 검사), 1(inbox 원문을 지우지 않기 시작) |
| 1. 최소 파이프라인 | 2·3(스키마와 큐레이터 규칙), 5의 전달 기록과 큐레이션 오류 지표, 9(범위 배정, 카나리), 10(복사 금지) |
| 2. 확장 | 4(근거 테더, 릴리스 재검증), 5의 사용 판정과 과제 조건부 효과, 7(PR 이력 채굴), 8(완료 전 체크), 13 |
| 3. 전사 확대 | 12(정제 재현성 감사), 동질화 지표(5장 열린 질문 3) |

### 4.17 처리량 다시 보기 (SAP 배포 수치 참고)

- v2는 1인당 주 1~3건, 전사 주 600~1,800건의 claim을 가정했다.
- SAP 배포에서는 기여의 53.7%만 메모리를 1개 이상 만들었고, 46.3%는 아무것도 남기지 못했다. SAP은 기여 하나를 질문-답변 형태의 메모리 여러 개로 나누므로(483건에서 1,144개), "claim 1건 = 항목 1개"인 v2와 바로 비교하기는 어렵다.
- 그래도 기여의 절반 가까이가 걸러진다는 점은 참고할 만하다. 큐레이터가 반려할 claim이 절반 정도라고 보고 용량을 잡는다. 반려 사유를 claim 추출기로 되돌려 품질을 올리는 루프(v2 3.4 ④)가 그만큼 중요하다.
- 0~1단계에서 실제 수율과 MERGE 비율을 잰다. 리뷰 부담이 프로젝트 담당자의 주 30분을 넘으면 자동 처리 범위(중복 병합, 증거 추가 같은 단순 보강)를 넓힌다.

---

## 5. 열린 질문과 다음 3개월에 볼 것

1. **정제의 순효과**: 정교한 큐레이션이 원문 검색보다 실제로 나은가? 사내 0단계 평가(변경 14)로 직접 답할 수 있다.
2. **에코 판별**: 로드 기록만으로 에코를 가려낼 수 있는가? 검색으로 읽은 내용이나 개발자에게서 들은 내용은 기록되지 않는다.
3. **동질화 측정**: CoMem이 지적한 행동 동질화를 어떻게 잴 것인가? 예: 같은 유형의 문제에 대한 해법의 다양성, dead-end와 대안 항목의 조회율.
4. **원문 확인이 필요한 자료**
   - How Agent Skills Evolve(2611.04456)의 본문 결과
   - Epistemic Admission(2609.30813)의 초록 전체와 실험 조건
   - COLLABMEM의 평가 축, BECOS의 실체
   - 리눅스 커널 보안 skill 연구(2610.25705): 시스템 SW 조직과 직접 관련
5. **표준화**: AAIF에는 Agent Skills와 AGENTS.md가 있지만 메모리·지식 단위 표준은 확인되지 않았다. 표준이 나오면 v2.1 스키마를 맞출지 검토한다.
6. **도구 동향**: Claude Code의 공식 팀 메모리 지원 여부, Copilot Dreaming의 기업 도입 사례와 품질 데이터.
7. **펌웨어 연구 공백**: 최근 3개월의 펌웨어·임베디드 연구는 HIL·에뮬레이터 평가 쪽이었고, 팀 지식 공유를 다룬 연구는 찾지 못했다. 사내 시범 운영 데이터가 드문 근거가 될 수 있다.
8. **추가 검토 후보**: Delivery, Not Storage(2607.20972), Measure Before You Manage(2608.31057), When Does Memory Help?(2609.05441), MemCredit(2611.15600), Dynamic Agent Skills 서베이(2607.10113), Systematic Survey of Agentic Skills(2608.29596), The Memory Trust Gap(NeurIPS 2026).

---

## 6. 출처

**최근 3개월 (2026-09-07 ~ 2026-12-07)**
- [CoMem (2609.15009)](https://arxiv.org/abs/2609.15009), [CoMemBench (2609.32192)](https://arxiv.org/abs/2609.32192)
- [A Benchmark and Diagnostic Study of Epistemic Admission in Shared Agent Memory (2609.30813)](https://arxiv.org/abs/2609.30813)
- [TRACE: Governing Memory Validity in Evolving Multi-Agent Systems (2609.33517)](https://arxiv.org/abs/2609.33517)
- [Spec-Driven Development for Agentic Software Engineering (2609.00252)](https://arxiv.org/abs/2609.00252)
- [Mem++: Non-Destructive Memory for Long-Term Organizational LLM Agents (2610.02002)](https://arxiv.org/abs/2610.02002), [미러 초록](https://chatpaper.com/paper/354972)
- [Agent Skill Evolution: How Revisions Affect Coding Agents (2610.04832)](https://arxiv.org/abs/2610.04832)
- [An Empirical Study of Agent Skills' Downstream Utility (2610.08875)](https://arxiv.org/abs/2610.08875)
- [Trajectory-Guided Fault Localization for Agent Skill Evolution / SkillMorph (2610.11858)](https://arxiv.org/abs/2610.11858)
- [MemForm: Benchmarking Memory Formation Poisoning in LLM Agents (2610.14431)](https://arxiv.org/abs/2610.14431)
- [XferAgent: Cross-Agent Experience Transfer (2610.19581)](https://arxiv.org/abs/2610.19581)
- [MetaShare (2610.21887)](https://arxiv.org/abs/2610.21887)
- [Memory-Centric Continual Learning for AI Agents (2610.29357)](https://arxiv.org/abs/2610.29357)
- [Memories That Outlive Their Reasons: Dependency-Tethered Memory (2610.25123)](https://arxiv.org/abs/2610.25123)
- [Who Approved This? Coding Agents, Human Accounts, and Merge-Gate Evidence (2610.28683)](https://arxiv.org/abs/2610.28683)
- [Skill Dreaming: Evolving Repository Skills through Pull Request Streams (2610.36188)](https://arxiv.org/abs/2610.36188)
- [How Effectively Do Security Skills Guide Coding Agents in Vulnerability Detection in Linux Kernel? (2610.25705)](https://arxiv.org/abs/2610.25705)
- [COLLABMEM (EMNLP 2026)](https://aclanthology.org/2026.emnlp-main.1194/)
- [Delivered, Not Used: Evaluating Agent Memory at Its Point of Use (2611.01718)](https://arxiv.org/abs/2611.01718)
- [What Is This Memory Useful For? (2611.03930)](https://arxiv.org/abs/2611.03930)
- [How Agent Skills Evolve: A Large-Scale Empirical Study of Skills on GitHub (2611.04456)](https://arxiv.org/abs/2611.04456)
- [MemoryDojo (2611.09721)](https://arxiv.org/abs/2611.09721)
- [Who Remembers What? Multi-Granularity Memory Extraction (MixUA, 2611.10439)](https://arxiv.org/abs/2611.10439)
- [MemoSync (2611.24165)](https://arxiv.org/abs/2611.24165), [2차 글](https://dev.to/izgorodin/ai-code-assistant-forgets-decisions-9f1)
- [OpenKAGE (2611.24302)](https://arxiv.org/abs/2611.24302), [EvoTER (2611.27797)](https://arxiv.org/abs/2611.27797)
- [SkillLens: Diagnosing and Refining Agent Skills (2611.28706)](https://arxiv.org/abs/2611.28706)
- [Carried-Over and Agent-Native Threats in the Supply Chain of LLM Agent Skills (2611.30932)](https://arxiv.org/abs/2611.30932)
- [BECOS (2611.40983)](https://arxiv.org/abs/2611.40983) (실체 확인 필요)
- [Shared Memory Is Not Primary Evidence (NeurIPS 2026)](https://neurips.cc/virtual/2026/172661)
- [LoopHIL (2610.24231)](https://arxiv.org/abs/2610.24231), [EmbedGym (2611.21845)](https://arxiv.org/abs/2611.21845)

**직전 구간 (2026-06 ~ 09-06)**
- [TRACE: corrections to runtime checks (2606.13174)](https://arxiv.org/abs/2606.13174)
- [Manufactured Confidence (2606.29279)](https://arxiv.org/abs/2606.29279), [2차 글](https://themodelwire.com/article/manufactured-confidence-how-memory-consolidation-turns-hearsay-into-confident-fa-01KWB4AH8E26K5AXT2FD1WXN7M)
- [SkillWiki (2606.16523)](https://arxiv.org/abs/2606.16523)
- [From Registry to Repository (2607.00911)](https://arxiv.org/abs/2607.00911)
- [Self-Improving AI Coding Agents Through Accumulated Behavioral Rules (2607.13091)](https://arxiv.org/abs/2607.13091)
- [Shared Organizational Memory for Enterprise Coding Agents (2608.00122)](https://arxiv.org/abs/2608.00122)
- [SkillEval (2608.06891)](https://arxiv.org/abs/2608.06891)
- [Ontology-Grounded Project Memory for Coding Agents (2608.13662)](https://arxiv.org/abs/2608.13662)
- [DreamBench-SWE (2608.20664)](https://arxiv.org/abs/2608.20664), [요약](https://tldr.takara.ai/p/2608.20664)
- [Repo2Skill-Evo: Repository Skills Go Stale in Silence (2608.21964)](https://arxiv.org/abs/2608.21964)

**그 이전**
- [Are We All Using Agents the Same Way? (MSR 2026, 2601.20106)](https://arxiv.org/abs/2601.20106)
- [On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents (2601.20404)](https://arxiv.org/abs/2601.20404)
- [Khatri, REALM 2026](https://aclanthology.org/2026.realm-1.5/)
- [Skill-Inject (2602.20156)](https://arxiv.org/abs/2602.20156)
- [skill 공급망 위험 연구 (2604.02837)](https://arxiv.org/abs/2604.02837)
- [Scaling Human-AI Coding Collaboration Requires a Governable Consensus Layer (2604.17883)](https://arxiv.org/abs/2604.17883)

**업계·문서**
- [Claude changelog: Agent Skills joins the Agentic AI Foundation (2026-10-22)](https://claude.com/changelog/agent-skills-agentic-ai-foundation), [Anthropic 발표](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
- [GitHub changelog (2026-10-28)](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work), [Copilot Dreaming 문서](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-dreaming)
- [Claude Code Subagents 문서](https://code.claude.com/docs/en/sub-agents)
- Claude Code 팀 메모리에 관한 2차 가이드: 로컬 auto memory는 팀원 간에 공유되지 않는다고 설명한다(예: [usetandem](https://usetandem.ai/blog/claude-code-memory-for-teams), [sageox](https://sageox.ai/guides/claude-code-memory-team)). 검색 결과 중 한 글은 관련 기능 요청(#38536)이 2026-11-20 기준 공식 응답 없이 열려 있다고 적었다.
- [GitHub Unified Agent Session Specification (초안)](https://github.github.com/gh-aw/specs/unified-agent-session-specification/)
