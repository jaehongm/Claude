# 조사 자료 정리: 에이전트 간 지식 공유·집단 학습

**조사일:** 2026년 12월 7일
**목적:** [KB v2 설계](01-design-kb-v2.md)의 근거 자료 전체를 날짜·유형·요지·신뢰도와 함께 보관한다. 설계에 직접 인용하지 않은 자료도 후속 리뷰를 위해 남긴다.

---

## 조사 방법과 한계

- 웹 검색 결과 요약과 일부 공식 문서 직접 열람으로 조사했다. 대부분의 논문은 초록과 검색 요약 수준으로 확인했으며 본문 전체를 읽지 않았다.
- Claude Code 공식 문서(code.claude.com)는 직접 열람했다.
- OpenAI(openai.com)와 GitHub 문서(docs.github.com)는 조사 환경의 네트워크 제한으로 직접 열 수 없어 검색 요약에 의존했다.
- 2026년 연구 상당수는 동료 심사 전 프리프린트이며, 수치는 저자 자체 보고다.
- 2026-12-07 최근 3개월 리뷰([04 문서](04-review-recent-3months.md))에서는 arxiv.org와 aaif.io도 웹 열람 도구로 열리지 않았다. 셸에서 arxiv.org 접속을 시험한 명령은 자동 권한 판정에서 거부됐다. 그래서 그 리뷰에서 추가한 논문 정보는 검색 요약, 초록 일부, 미러 사이트 기준이다.

**유형 표기**
- **논문**: 학회 게재(ICLR, NeurIPS, EMNLP 등)
- **프리프린트**: arXiv 등 심사 전 공개본
- **업계**: 기업 공식 블로그·문서·changelog
- **2차**: 언론·블로그 등 2차 보도 (원문 미확인)

**arXiv 번호로 날짜 읽기**: `YYMM.NNNNN` 형식이다. 예를 들어 `2610.21887`은 2026년 10월에 처음 공개됐다는 뜻이다.

---

## 1. 연대표

| 날짜 | 자료 | 유형 | 한 줄 요지 |
|---|---|---|---|
| 2025-06 | [EmbedBench](https://arxiv.org/abs/2506.11003) | 프리프린트 | 임베디드 프로그래밍·회로 설계·플랫폼 이식 벤치마크 |
| 2025-07 | [IFScale: How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538) | 논문 (NeurIPS 2025) | 동시 지시 수가 늘면 준수율 하락, 500개에서 최고 68% |
| 2025-10 | [ACE: Agentic Context Engineering](https://arxiv.org/abs/2510.04618) | 논문 (ICLR 2026) | 전체 재작성은 context collapse를 부름, 항목 단위 delta 갱신 |
| 2025-10 | [Measuring Epistemic Diversity in LLMs](https://arxiv.org/abs/2510.04226) | 프리프린트 | LLM 출력의 인식적 다양성 측정법 |
| 2025-12 | [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) | 프리프린트 (Google) | 독립 에이전트 오류 증폭 17.2배, 중앙 조정 시 4.4배 |
| 2025-12 | [Memory in the Age of AI Agents](https://arxiv.org/abs/2512.13564) | 프리프린트 | 에이전트 메모리 서베이 |
| 2025-12 | [Epistemic diversity mitigates knowledge collapse](https://arxiv.org/abs/2512.15011) | 프리프린트 | 모델 간 다양성이 지식 붕괴를 완화 |
| 2026-01 | [Agent Skills in the Wild](https://arxiv.org/abs/2601.10338) | 프리프린트 | 공개 skill 약 1/4에 취약점, 스크립트 포함 시 2.12배 |
| 2026-01 | [Memory Poisoning Attack and Defense](https://arxiv.org/abs/2601.05504) | 프리프린트 | 신뢰 점수 기반 검색, 정상 메모리가 많으면 공격 효과 감소 |
| 2026-01 | [Codified Human Expert Domain Knowledge](https://arxiv.org/abs/2601.15153) | 프리프린트 | 명시적 규칙은 코드로, 암묵적 판단은 프롬프트로 |
| 2026-01-09 | [GitHub: Building an agentic memory system for Copilot](https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/) | 업계 | 인용 + 사용 직전 검증 + 미사용 만료 |
| 2026-01 | [Cursor: Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents) | 업계 | 평면 구조 실패, planner/worker 계층 |
| 2026-01 | [Are We All Using Agents the Same Way? (MSR 2026)](https://arxiv.org/abs/2601.20106) | 논문 (MSR 2026) | 주변부 개발자가 에이전트 PR을 체크 없이 머지하는 경향이 더 강함 |
| 2026-01 | [On the Impact of AGENTS.md Files on Efficiency](https://arxiv.org/abs/2601.20404) | 프리프린트 | AGENTS.md가 실행 시간·토큰을 줄이고 완료율은 비슷 (2602.11988과 상충) |
| 2026-02 | [Group-Evolving Agents (GEA)](https://arxiv.org/abs/2602.04837) | 프리프린트 (ICLR·NeurIPS 2026 등재) | 그룹 단위 경험 공유, SWE-bench Verified 71.0% |
| 2026-02 | [Anthropic: C compiler with parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler) | 업계 | 16개 병렬 에이전트, 테스트가 정답 판정, git 락 |
| 2026-02-11 | [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/) | 업계 | 약 100줄 AGENTS.md 목차 + docs/ 시스템 |
| 2026-02 | [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) | 프리프린트 (ICLR 2026 워크숍) | 컨텍스트 파일이 성공률을 낮추고 비용 20%+ 증가 |
| 2026-02 | [SkillsBench](https://arxiv.org/abs/2602.12670) | 프리프린트 | 큐레이션 skill +16.2pp, 자가 생성 −1.3pp |
| 2026-02 | [Malicious Agent Skills](https://arxiv.org/abs/2602.06547) | 프리프린트 | 9.8만 개 중 악성 157개 확인 |
| 2026-02 | [SoK: Agentic Skills](https://arxiv.org/abs/2602.20867) | 프리프린트 | skill 체계 정리 (미분석) |
| 2026-02 | [ACTA 기반 암묵지 연구](https://arxiv.org/abs/2602.00496) | 프리프린트 | 시니어 엔지니어 대상 인지 과제 분석 |
| 2026-02 | [Skill-Inject](https://arxiv.org/abs/2602.20156) | 프리프린트 | skill 파일 주입 공격 성공률이 최상위 모델에서 최대 80% |
| 2026-03-09 | [Multi-Agent Memory, Computer Architecture Perspective](https://arxiv.org/abs/2603.10062) | 프리프린트 (UCSD) | 최대 난제는 일관성 |
| 2026-03-20 | [IoT-SkillsBench](https://arxiv.org/abs/2603.19583) | 프리프린트 (ACM CAIS 2026 데모) | HIL 378회, 전문가 skill 거의 100%, LLM skill은 불안정 |
| 2026-03 | [Meta-Harness](https://arxiv.org/abs/2603.28052) | 프리프린트 | 하네스 자동 최적화로 큰 차이 |
| 2026-03 | [Memory poisoning in MAS (Torra & Bras-Amorós)](https://arxiv.org/abs/2603.20357) | 프리프린트 | 다중 에이전트 메모리 오염 개관 |
| 2026-04 | [Forage V2](https://arxiv.org/abs/2604.19837) | 프리프린트 | append-only KB, 약한 모델 격차 6.6pp → 1.1pp |
| 2026-04 | [Karpathy: LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) | 업계 (gist) | 원자료를 위키로 "컴파일", 주기적 "lint" |
| 2026-04 | [SkillLearnBench](https://arxiv.org/abs/2604.20087) | 프리프린트 | 지속 학습은 명확한 워크플로에서만 효과 |
| 2026-04 | [HARBOR](https://arxiv.org/abs/2604.20938) | 프리프린트 | 하네스 설정을 베이지안 최적화 |
| 2026-04 | [Mesh Memory Protocol](https://arxiv.org/abs/2604.19540) | 프리프린트 | 공유 메모리 접근 프로토콜(권한·범위·단위) |
| 2026-04 | [skill 공급망 위험 연구 (2604.02837)](https://arxiv.org/abs/2604.02837) | 프리프린트 | 2026-01 커뮤니티 마켓의 skill 1,184개 이상 침해 사례 인용 |
| 2026-04 | [Governable Consensus Layer](https://arxiv.org/abs/2604.17883) | 프리프린트 | 요청·증거·승인 책임을 잇는 기록 구조 |
| 2026-05 | [SkillGenBench](https://arxiv.org/abs/2605.18693) | 프리프린트 | 재사용 가능한 skill 추출은 어렵다 |
| 2026-05 | [SkillEvolver](https://arxiv.org/abs/2605.10500) | 프리프린트 | 별도 에이전트가 후보 skill을 감사 |
| 2026-05 | [SkillEvolBench](https://arxiv.org/abs/2605.24117) | 프리프린트 | 에이전트는 국소 적응만, 견고한 skill 형성은 드묾 |
| 2026-05 | [Survey on Agent Skills](https://arxiv.org/abs/2605.07358) | 프리프린트 | skill 분류·기법 서베이 (미분석) |
| 2026-05 | [CODESKILL](https://arxiv.org/abs/2605.25430) | 프리프린트 | 코딩 에이전트 자가 진화 skill (미분석) |
| 2026-05 | [Misattribution Gap](https://arxiv.org/abs/2605.22842) | 프리프린트 | 공유 메모리 오염이 모델 정렬 실패로 오인됨 |
| 2026-05 | [Beyond Individual Intelligence (MAS 서베이)](https://arxiv.org/abs/2605.14892) | 프리프린트 | 협업·실패 귀속·자가 진화 서베이 (미분석) |
| 2026-05 | [다중 LLM 시스템의 다양성](https://arxiv.org/abs/2605.17193) | 프리프린트 | 폐루프 다중 LLM은 다양성 유지가 어렵다 |
| 2026-06 | [Socratic-SWE](https://arxiv.org/abs/2606.07412) | 프리프린트 | 궤적 기반 skill + 실행 검증, +7.8pp |
| 2026-06 | [Governed Shared Memory](https://arxiv.org/abs/2606.24535) | 프리프린트 | 범위·출처·시간적 대체·정책 전파 |
| 2026-06-17 | [GateMem](https://arxiv.org/abs/2606.18829) | 프리프린트 | 유용성·접근통제·삭제 동시 달성 방법 없음 |
| 2026-06 | [SMSR](https://arxiv.org/abs/2606.12703) | 프리프린트 | HMAC 출처 태깅으로 주입 방어 |
| 2026-06 | [Always-On Agents 서베이](https://arxiv.org/abs/2606.30306) | 프리프린트 | 지속 메모리·상태·거버넌스 서베이 |
| 2026-06-18 | [Copilot code review의 AGENTS.md 지원](https://github.blog/changelog/2026-06-18-copilot-code-review-agents-md-support-and-ui-improvements) | 업계 | 리뷰 봇도 AGENTS.md를 읽음 |
| 2026-06 | [TRACE (교정 → 실행 체크)](https://arxiv.org/abs/2606.13174) | 프리프린트 | 사용자 교정을 완료 전 실행 체크로 컴파일, 메모리만으로는 준수를 강제하지 못함 |
| 2026-06 | [SkillWiki](https://arxiv.org/abs/2606.16523) | 프리프린트 | Git 방식 관리로 skill 진화를 추적·리뷰·되돌리기 |
| 2026-06 | [Manufactured Confidence](https://arxiv.org/abs/2606.29279) | 프리프린트 | 메모리 정리가 단서를 지워 전해 들은 말을 확신에 찬 사실로 바꿈 (번호 확인 필요) |
| 2026-07 | [MetaSkill-Evolve](https://arxiv.org/abs/2607.05297) | 프리프린트 | 메타 skill과 task skill 공진화 |
| 2026-07-21 | [Knowledge-Centric Self-Improvement (KSI)](https://arxiv.org/abs/2607.19592) | 프리프린트 (Caltech) | 에이전트는 일회용, 개선은 KB에서만 |
| 2026-07 | [From Registry to Repository](https://arxiv.org/abs/2607.00911) | 프리프린트 | skill 재사용은 일회성 복사, 원본 갱신을 거의 반영하지 못함 |
| 2026-07 | [Accumulated Behavioral Rules](https://arxiv.org/abs/2607.13091) | 프리프린트 | 수용된 리뷰 코멘트를 버전 관리 규칙 파일로 누적 |
| 2026-07-31 | [SAP: Shared Organizational Memory for Enterprise Coding Agents](https://arxiv.org/abs/2608.00122) | 프리프린트 (실배포) | 기여 900건 중 53.7%가 메모리 생성, 큐레이션 메모리 1,144개 |
| 2026-08 | [Do Personalized Skills Help Coding Agents?](https://arxiv.org/abs/2608.10319) | 프리프린트 (UMass) | 풀링된 범용 skill이 개인화보다 우수 |
| 2026-08 | [PRAXIS](https://arxiv.org/abs/2608.19784) | 프리프린트 | 행동 불일치에서 암묵지 추출, 코드 요소에 앵커링 |
| 2026-08 | [MAPLE-Guard](https://arxiv.org/abs/2608.00426) | 프리프린트 | 쓰기·검색·승격·재사용 4지점 검사 |
| 2026-08 | [HarnessCompass](https://arxiv.org/abs/2608.01918) | 프리프린트 | 하네스 자동 진화 (미분석) |
| 2026-08-13 | [Tencent Team Memory 출시](https://www.aap.com.au/aapreleases/cision20260813ae25659/) | 업계 (보도자료) | 팀 공유 메모리, 접근통제 |
| 2026-08 | [SkillEval](https://arxiv.org/abs/2608.06891) | 프리프린트 | skill과 과제의 일치가 하류 성능을 좌우 |
| 2026-08 | [MOOSEDev: Ontology-Grounded Project Memory](https://arxiv.org/abs/2608.13662) | 프리프린트 (실배포) | 노트를 결정·제약·근거·교훈·안티패턴으로 유형화 |
| 2026-08 | [DreamBench-SWE](https://arxiv.org/abs/2608.20664) | 프리프린트 | 원문 이벤트 기록이 유형화 파이프라인과 거의 같은 성적 |
| 2026-08 말 | [Repo2Skill-Evo](https://arxiv.org/abs/2608.21964) | 프리프린트 | 릴리스 후 skill이 경고 없이 낡음, 최상위 에이전트의 수정 F1 29.9~69.7% |
| 2026 | [VentureBeat: Tencent Team Memory 비판](https://venturebeat.com/data/tencents-team-memory-shares-ai-agent-memory-across-a-team-with-no-governance-yet-for-when-its-wrong) | 2차 | 잘못된 사실의 정정·만료 절차 부재 |
| 2026 | [Tan & Zhang: 공유 메모리 주입 (EMNLP Findings 2026)](https://aclanthology.org/2026.findings-emnlp.1312.pdf) | 논문 | 질의 효율적 메모리 주입 공격 |
| 2026-09 초 | [Spec-Driven Development for Agentic SE](https://arxiv.org/abs/2609.00252) | 프리프린트 | 팀 결정·발견의 영속 저장소가 있어야 세션들이 팀으로 일함 |
| 2026-09 | [KUPAS MASTER](https://arxiv.org/abs/2609.37673) | 기술보고서 | 작업 기록 + 인터뷰로 암묵지 코퍼스 구축 |
| 2026-09 | [mimeo](https://arxiv.org/abs/2609.00453) | 프리프린트 | 공개 전문가 자료를 skill로 컴파일 (미분석) |
| 2026-09 | [AIM](https://arxiv.org/abs/2609.12320) | 프리프린트 | 다중 사용자 메모리 프라이버시 (미분석) |
| 2026-09 | [Kernel-Managed Shared Memory](https://arxiv.org/abs/2609.10144) | 프리프린트 | 시스템 단위 공유 메모리 (미분석) |
| 2026-09 | [Rep2Skill](https://arxiv.org/abs/2609.39149) | 프리프린트 | 표현 기반 skill 자가 진화 (미분석) |
| 2026-09 | [CoMem](https://arxiv.org/abs/2609.15009) | 프리프린트 | 메모리 오염 = 노이즈 축적 + 행동 동질화, 개인·집단 메모리 양방향 |
| 2026-09 | [Epistemic Admission in Shared Agent Memory](https://arxiv.org/abs/2609.30813) | 프리프린트 | 합의·일관성·출처 권위가 거짓이 들어오는 통로 |
| 2026-09 | [CoMemBench](https://arxiv.org/abs/2609.32192) | 프리프린트 | 공유 범위와 격리의 트레이드오프 |
| 2026-09 | [TRACE: Governing Memory Validity](https://arxiv.org/abs/2609.33517) | 프리프린트 | (미분석, 2606.13174와 다른 논문) |
| 2026-10 | [Agent Skill Evolution](https://arxiv.org/abs/2610.04832) | 프리프린트 | skill 개정 효과, 온디맨드 로딩 시 효과 51% 유지 |
| 2026-10 | [MetaShare](https://arxiv.org/abs/2610.21887) | 프리프린트 (NeurIPS 2026 등재) | 실패까지 공유하는 집단 자가 개선 |
| 2026-10 | [Skill∞](https://arxiv.org/abs/2610.35434) | 프리프린트 | 자동 최적화 skill이 사람 큐레이션 초과 |
| 2026-10-09 | [Trajectory-Guided Fault Localization for Skill Evolution (SkillMorph)](https://arxiv.org/abs/2610.11858) | 프리프린트 | 궤적 비교로 skill 결함 위치를 찾음, 개정 PR 6건이 실제 팀에 수용 |
| 2026-10 | [Hierarchical Skill Evolution for Coding Agent](https://arxiv.org/abs/2610.35616) | 프리프린트 | (미분석) |
| 2026-10 | [Security Skills for Linux Kernel Vulnerability Detection](https://arxiv.org/abs/2610.25705) | 프리프린트 | (미분석) |
| 2026-10 | [Two Perspectives on Recursive Self-Improvement](https://arxiv.org/abs/2610.14625) | 프리프린트 | (미분석) |
| 2026-10-21 | [Memory-Centric Continual Learning for AI Agents](https://arxiv.org/abs/2610.29357) | 프리프린트 | 메모리는 미래 행동을 개선하는지로 평가 (MCCL) |
| 2026-10 | [LoopHIL](https://arxiv.org/abs/2610.24231) | 프리프린트 | 무선 임베디드 HIL, 소형 모델은 검증 안 된 주장을 보고 |
| 2026-10-02 | [Mem++](https://arxiv.org/abs/2610.02002) | 프리프린트 | 원문 보존 + 읽기 시점 선택, 조직 메모리 벤치마크에서 +8.0~13.1점 |
| 2026-10 | [Agent Skills' Downstream Utility](https://arxiv.org/abs/2610.08875) | 프리프린트 | skill 유무 통과율 차이로 효용 정의, 관련 skill도 항상 돕지는 않음 |
| 2026-10 | [MemForm](https://arxiv.org/abs/2610.14431) | 프리프린트 | 메모리 형성 오염 5경로, 정리 순서만으로도 행동이 바뀜 |
| 2026-10 | [XferAgent](https://arxiv.org/abs/2610.19581) | 프리프린트 | 이종 에이전트 간 경험 전이, 공유 전 민감 정보 제거 |
| 2026-10 | [Memories That Outlive Their Reasons (Tether)](https://arxiv.org/abs/2610.25123) | 프리프린트 | 근거에 묶은 메모리, 근거가 깨진 항목의 배포율 0.3% |
| 2026-10 | [Who Approved This?](https://arxiv.org/abs/2610.28683) | 프리프린트 | 에이전트가 제출한 승인으로 main 머지 71건 |
| 2026-10 | [Skill Dreaming](https://arxiv.org/abs/2610.36188) | 프리프린트 | PR 이력으로 리포 skill을 계속 갱신, SWE-bench Pro 79% → 88% |
| 2026-10 | [COLLABMEM (EMNLP 2026)](https://aclanthology.org/2026.emnlp-main.1194/) | 논문 | 협업 메모리 연산 진단 벤치마크 (미분석) |
| 2026-10-22 | [Agent Skills, AAIF로 이관](https://claude.com/changelog/agent-skills-agentic-ai-foundation) | 업계 | Linux Foundation 산하 AAIF에 개방 표준 기증 |
| 2026-10-28 | [GitHub: Copilot Memory 정식 출시, Dreaming 프리뷰](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work) | 업계 | 배경 정리 프로세스, 지시 파일 변경은 PR |
| 2026-11 | [How Agent Skills Evolve (GitHub 실증)](https://arxiv.org/abs/2611.04456) | 프리프린트 | skill 84,200개·커밋 75만 건 분석, 유지관리 인프라 필요 |
| 2026-11 | [OpenKAGE](https://arxiv.org/abs/2611.24302) | 프리프린트 | 공유 지식 그래프 + 개인 메모리 분리 |
| 2026-11 | [EmbedGym](https://arxiv.org/abs/2611.21845) | 프리프린트 | 하드웨어 없이 MCU 에뮬레이터로 펌웨어 개발·채점 |
| 2026-11 | [Delivered, Not Used (MemUse)](https://arxiv.org/abs/2611.01718) | 프리프린트 | 메모리를 사용 시점(전달·사용·효과)에서 평가 |
| 2026-11 | [What Is This Memory Useful For?](https://arxiv.org/abs/2611.03930) | 프리프린트 | 메모리 효용은 과제 조건부 |
| 2026-11-06 | [MemoryDojo](https://arxiv.org/abs/2611.09721) | 프리프린트 | 시험한 메모리 시스템 5종 모두 오염에 취약 |
| 2026-11 | [Who Remembers What? (MixUA)](https://arxiv.org/abs/2611.10439) | 프리프린트 | 교훈별 공유 범위 배정, 전역 메모리 대비 +5점, 유출 0.02% 이하 |
| 2026-11-18 | [MemoSync](https://arxiv.org/abs/2611.24165) | 프리프린트 | 개발자-에이전트 공동 메모리 관리가 자동 메모리보다 우수 |
| 2026-11 | [EvoTER](https://arxiv.org/abs/2611.27797) | 프리프린트 | 과제 성공을 올린 skill 개정만 유지 (번호 확인 필요) |
| 2026-11 | [SkillLens](https://arxiv.org/abs/2611.28706) | 프리프린트 | skill 개정과 행동 변화를 연결해 사람이 검토 |
| 2026-11 | [Carried-Over and Agent-Native Threats](https://arxiv.org/abs/2611.30932) | 프리프린트 | skill 48,682개 전수 분석, 실행 경로 확인 315개, SKILL.md 설치 지시 위험 |
| 2026-11 | [BECOS](https://arxiv.org/abs/2611.40983) | 프리프린트 | 주장·증거·발화자를 추적하는 팀 메모리 (실체 확인 필요) |
| 2026 (NeurIPS) | [Embedded-Arena](https://neurips.cc/virtual/2026/poster/149789) | 논문 | 하드웨어 피드백 없이는 배포 성공 0% |
| 2026 (NeurIPS) | [Shared Memory Is Not Primary Evidence](https://neurips.cc/virtual/2026/172661) | 논문 | 거짓 수용률과 올바른 주장 유지율을 함께 재야 함 |

---

## 2. 주제별 상세

### A. 집단 지식 공유와 집단 진화

**Do Personalized Skills Help Coding Agents?** (프리프린트, 2026-08, UMass Amherst, Huang·Du·Lan)
- 13명의 개발자-에이전트 세션 206개에서 skill을 추출했다. 규칙 기반 초기화 후 각 개발자의 궤적으로 다듬는 2단계로 개인화 skill을 만들었다.
- 개인화 skill은 무(無) skill 대비 효과가 작고 불안정했다. 여러 개발자에서 풀링한 범용 skill이 가장 크고 일관된 개선을 냈다.
- 개인화는 선호가 자주 반복되고 관련 사례가 여러 개 있을 때만 효과적이었다.
- 저자 권고: 공용 skill 베이스 + 소수의 개발자별 선호.
- **설계 반영**: 공용 KB 중심 구조의 근거. 개인 선호는 L0에 남긴다.

**Forage V2: Knowledge Evolution and Transfer in Autonomous Agent Organizations** (프리프린트, 2026-04, Huaqing Xie)
- 실행 후 사후 검토(post-mortem)로 교훈을 추출해 영속 KB에 쌓는다. KB는 append-only이며 덮어쓰지 않는다.
- 약한 에이전트(Sonnet)에 강한 에이전트(Opus)의 지식을 넣자 커버리지 격차가 6.6pp에서 1.1pp로 줄고, 비용은 실행당 $9.40에서 $5.13으로 줄었다(요약 출처 기준).
- 에이전트는 서로의 파일을 볼 수 없도록 격리해 평가 무결성을 지켰다.
- 다른 과제 영역으로의 전이는 주장하지 않는다(후속 과제).
- **설계 반영**: 상향평준화 가능성의 직접 근거. append-only와 delta 갱신 원칙.

**Knowledge-Centric Self-Improvement (KSI)** (프리프린트, 2026-07-21, Caltech, Xuefei Julie Wang·Yisong Yue 등)
- 에이전트는 범용·무상태·일회용으로 두고, 개선은 큐레이션된 영속 KB에서만 일어나게 했다.
- 에이전트가 과제 하나를 시도한 뒤 증거 기반 insight를 과제별·과제 횡단 포럼에 올리고, 이어서 지식 증류(distillation)를 한다.
- 추상 추론·코딩·터미널 벤치마크에서 DGM, HyperAgents, Meta-Harness 같은 에이전트 중심 기법보다 해결률이 높고 비용이 낮았다.
- 증류된 지식은 보류된 과제와 다른 LLM 계열로도 전이됐다.
- 2차 요약에는 ARC-AGI-1에서 Haiku 4.5로 86.7%(HyperAgents 70%)라는 수치가 있으나 원문 미확인.
- 코드: github.com/recursive-knowledge/KSI
- **설계 반영**: "지식이 제품, 에이전트는 교체 가능" 원칙. 포럼은 claim inbox, 증류는 큐레이션에 대응한다.

**Group-Evolving Agents (GEA)** (프리프린트, 2026-02, UCSB, ICLR 2026·NeurIPS 2026 등재)
- 개별 계보(lineage)가 아니라 에이전트 그룹을 진화 단위로 삼고, 그룹 안에서 경험을 명시적으로 공유·재사용한다.
- 계보 분리는 탐색 다양성을 낭비한다고 지적한다.
- SWE-bench Verified 71.0%(기존 자가 진화 기법 56.7%), Polyglot 88.3%(68.3%). 프레임워크 버그를 평균 1.4회 반복으로 수정(기존 5회).
- 코드: github.com/UCSB-AI/GEA
- **설계 반영**: 팀(프로젝트) 단위 경험 공유가 개별 개선보다 효율적이라는 근거.

**MetaShare: Failure-Aware Collective Self-Improvement** (프리프린트, 2026-10, NeurIPS 2026 등재, Bhutani 외)
- 성공한 수정과 실패한 수정을 모두 부호 있는 성능 변화와 함께 기록한다. 매 세대 전에 다른 계보의 강한 전략과 신뢰도 높은 실패를 가져온다.
- 문제의식: 실패한 개선 시도는 계보 간 재사용 지식으로 거의 남지 않고, 탐색이 중복 전략으로 붕괴한다.
- 논문 리뷰·코딩·수학 채점·로봇 보상 설계·재무 감사 위험 평가에서 DGM-Hyperagents와 같거나 나은 성능을 더 적은 세대로 달성했다. Polyglot 0.917(5회 실행, GEA는 단일 실행 0.88).
- 메타 에이전트 3개로 자가 수정 비용은 단일 대비 약 3배다.
- **설계 반영**: dead-end(실패) 항목 유형, 실패 공유 장려.

**OpenKAGE** (프리프린트, 2026-11)
- 에이전트 그룹의 개방형 평생 학습 프레임워크. 텍스트 경험은 공유 지식 그래프에 합치고, 실행 가능한 skill은 그대로 공유하되 작성자가 계속 관리한다. 개인의 상황 기억은 비공개로 남긴다.
- 검색은 에이전트 자신의 로컬 그래프와 공유 그래프 양쪽에서 한다.
- 서론만 확인했다.
- **설계 반영**: L0(개인 비공개)과 L1~L3(공유)의 분리, skill 소유자 유지 관리 원칙과 일치.

### B. 지식 생성과 검증 (skill 연구)

**SkillsBench** (프리프린트, 2026-02)
- 11개 도메인 86개 과제, 결정적 검증기 포함. 7개 에이전트-모델 구성, 궤적 7,308개.
- 큐레이션 skill: 평균 +16.2pp. 도메인별 편차가 커서 SW 엔지니어링 +4.5pp에서 헬스케어 +51.9pp까지. 84개 과제 중 16개는 오히려 나빠졌다.
- 자가 생성 skill: 평균 −1.3pp.
- skill을 가진 작은 모델이 skill 없는 큰 모델과 비슷했다. 2~3개 모듈로 좁게 만든 skill이 포괄적 문서보다 나았다.
- **설계 반영**: 검증 없는 claim의 한계, 좁고 집중된 지식 단위.

**Skilled AI Agents for Embedded and IoT Systems Development (IoT-SkillsBench)** (프리프린트, 2026-03-20, Duke, ACM CAIS 2026 데모)
- HIL(하드웨어 연결) 벤치마크. ATmega2560+Arduino, ESP32-S3+ESP-IDF, nRF52840+Zephyr 세 조합, 42개 과제 × 3단계 난이도.
- 무 skill, LLM 생성 skill, 사람 전문가 skill 세 조건으로 실험했다. 하드웨어 검증 실험 378회.
- 간결한 전문가 skill은 플랫폼·난이도 전반에서 거의 100% 성공, 토큰 부담은 중간 수준.
- LLM 생성 skill은 효과가 들쭉날쭉하고 성능을 떨어뜨리기도 했다. 플랫폼 특화 잘못된 가정을 강화했고 토큰 사용이 크게 늘었다.
- 저자 결론: 효과는 skill 제공 여부가 아니라 실제 하드웨어 동작에 근거한 품질에 달렸다.
- **설계 반영**: 펌웨어 도메인에서 증거(HIL) 필수 원칙의 가장 직접적인 근거.

**Skill 자동 생성·진화 계열**
- **SkillEvolver** (2026-05): 고정된 메타 skill이 별도 에이전트에서 후보 skill을 감사한다. 자체 보고 SkillsBench 56.8%(사람 큐레이션 43.6%, 무 skill 29.9%). 다른 논문이 인용한 수치(54.5%)와 다르므로 실험 설정 차이로 보인다.
- **Skill∞** (2026-10): 메타 에이전트가 메타 skill을 따라 과제 skill을 최적화하고, 같은 절차로 메타 skill 자체도 다시 쓴다. SkillsBench 83개 과제에서 60.7%(사람 큐레이션 56.4%, SkillEvolver 54.5%), 2차 보도 기준.
- **MetaSkill-Evolve** (2026-07): 브랜치 수준 메타 skill과 과제 skill을 함께 진화시킨다.
- **Socratic-SWE** (2026-06): 풀이 궤적에서 skill을 추출하고, 그 skill로 수리 과제를 생성해 실행으로 검증한다. SWE-bench Verified 3회 반복 후 50.40%(기본 대비 +7.80, SSR 대비 +3.40).
- **SkillGenBench** (2026-05): skill 생성 자체를 평가 대상으로 삼는다. 재사용 가능한 skill 증류는 어렵고, 리포 기반과 문서 기반의 실패 양상이 다르다.
- **SkillLearnBench** (2026-04): 지속 학습은 명확하고 재사용 가능한 워크플로에서만 효과적이다. 더 강한 백본이 항상 더 좋은 skill을 만들지는 않는다.
- **SkillEvolBench** (2026-05): 현재 에이전트는 국소적으로 적응하지만 견고한 재사용 skill은 드물게 형성한다.
- **설계 반영**: 자동 생성이 효과를 내는 조건은 실행 검증 루프다. 큐레이터 자동화는 평가셋이 있어야 안전하다. "최상위 모델이면 된다"는 가정도 근거가 약하다(SkillLearnBench).

**Agent Skill Evolution: How Revisions Affect Coding Agents** (프리프린트, 2026-10, Univ. of Arizona 외)
- 856개 리포의 skill 3,159개 개정 이력을 재구성했다. 개정의 55%는 규칙이나 절차를 바꿨다.
- 규칙 추가 시 오픈 모델 16개의 단일 응답 준수율 평균 +0.41, 샌드박스 에이전트 4개에서 요구 행동 수행률 +0.23, 최종 정답률 +0.10.
- 이득은 주로 이전 skill에 없던 구체적 명령이나 경로를 명시한 규칙에서 나왔다.
- 에이전트가 필요하다고 판단할 때만 skill 본문을 로드하면 행동 개선의 51%만 유지됐다(오픈 모델 3개는 38%).
- skill 본문 로드는 토큰을 37~57% 늘렸다.
- **설계 반영**: 중요한 지식은 에이전트 판단이 아니라 경로·명령 같은 결정적 조건으로 로드해야 한다.

**기타 발견 (미분석)**: SoK: Agentic Skills(2602.20867), Survey on Agent Skills(2605.07358), CODESKILL(2605.25430), Self-Evolving Coding Agents(2608.03392), Rep2Skill(2609.39149), Hierarchical Skill Evolution for Coding Agent(2610.35616), Security Skills for Linux Kernel Vulnerability Detection(2610.25705).

**04 리뷰에서 검토**: Trajectory-Guided Fault Localization(SkillMorph, 2610.11858), How Agent Skills Evolve on GitHub(2611.04456, 초록·결론 수준).

### C. 컨텍스트 관리

**ACE: Agentic Context Engineering** (논문, ICLR 2026, arXiv 2025-10, v2 2026-01)
- 컨텍스트를 압축 요약이 아니라 진화하는 플레이북으로 다룬다.
- 기존 방식의 두 문제: 간결한 요약을 위해 도메인 통찰을 버리는 brevity bias, 반복 재작성으로 세부가 침식되는 context collapse. AppWorld에서 LLM이 누적 컨텍스트를 매번 전체 재작성하자 짧은 요약으로 붕괴하며 성능이 급락했다.
- 생성(generator)·반성(reflector)·큐레이션(curator) 모듈과 구조화된 증분 갱신을 쓴다.
- 에이전트 +10.6%, 금융 +8.6%. AppWorld 리더보드 평균에서 상위 상용 에이전트와 같고, 어려운 분할에서는 작은 오픈 모델로 앞섰다. 라벨 없이 실행 피드백만으로 적응한다.
- **설계 반영**: 전체 재작성 금지, 항목 단위 delta와 도움/해로움 카운터.

**Evaluating AGENTS.md** (프리프린트, 2026-02, ETH Zürich, Gloaguen·Mündler·Müller·Raychev·Vechev, ICLR 2026 워크숍)
- 여러 에이전트와 LLM에서 컨텍스트 파일이 리포 컨텍스트가 없을 때보다 성공률을 낮추고 추론 비용을 20% 넘게 늘렸다.
- LLM이 생성한 파일은 성능을 낮췄고, 개발자가 쓴 파일은 소폭 개선했다.
- 두 종류 모두 테스트·파일 탐색 같은 탐색을 늘렸고, 에이전트는 대체로 지시를 따랐다.
- 권고: 사람이 쓴 파일은 특정 도구 같은 최소 요구사항만 남기고, LLM 생성 파일은 당분간 생략.
- 주의: 이후 버전은 CTXBENCH라는 다른 벤치마크로 "유의미한 개선 없음"을 보고한다. 인용 시 버전 확인 필요.
- **설계 반영**: 상시 컨텍스트 최소화, top-20 상시 주입 대체.

**IFScale** (논문, NeurIPS 2025, arXiv 2025-07, Distyl AI)
- 키워드 포함 지시를 10개부터 500개까지 늘리며 20개 모델을 평가했다. 최고 성능 모델도 500개에서 68%.
- 감소 양상은 임계형(추론 모델), 선형, 지수형 세 가지. 앞쪽 지시를 더 잘 지키는 편향이 있다.

**OpenAI: Harness engineering** (업계, 2026-02-11, Ryan Lopopolo) — 검색 요약 기준
- 팀의 주 업무는 에이전트가 유용한 일을 하게 만드는 환경 구축으로 바뀌었다.
- "하나의 거대한 AGENTS.md" 방식은 예측 가능한 방식으로 실패했다.
- 현재 AGENTS.md는 약 100줄짜리 목차로, 더 깊은 정보원을 가리키는 지도 역할을 한다.
- 구조화된 docs/ 디렉터리가 지식 기반이다(design-docs, 진행 중·완료 실행 계획, 기술 부채 추적기, 생성된 DB 스키마 등). 설계 문서는 검증 상태와 핵심 신념까지 목록화·색인한다.
- 최초 AGENTS.md도 Codex가 작성했다.
- **설계 반영**: 코어는 목차, 상세는 문서 시스템. 리포에 없는 지식은 에이전트에게 존재하지 않는다는 관점.

**Karpathy: LLM Wiki** (gist, 2026-04)
- 원자료(PDF·노트)를 소스 코드, 위키를 컴파일된 결과물로 보는 비유. RAG처럼 질의 시점에 합성하지 않고 수집·유지 시점에 큐레이션한다.
- 주기적으로 LLM에게 위키 건강 검사(lint)를 시킨다: 모순, 들어오는 링크가 없는 페이지, 언급되지만 페이지가 없는 개념.
- 커뮤니티 구현(Claude Code·Cursor·Codex용 Agent Skills 패키지)이 다수 있다.
- **설계 반영**: 주간 정리(gardening) 에이전트.

**하네스 문서 유지 관리 관행** (커뮤니티)
- Adobe AI repo harness guide, harness-copilot 등: 자동 로드 파일의 토큰·줄 예산, 주간 문서 신선도 점검, 분기별 전체 리뷰, doc-gardener 프롬프트.
- 지적: 오래된 AGENTS.md는 오래된 README보다 해롭다. 에이전트가 의심 없이 따르기 때문이다("오래된 캐시는 빈 캐시보다 나쁘다").

### D. 메모리 거버넌스, 일관성, 보안

**Multi-Agent Memory from a Computer Architecture Perspective** (프리프린트, 2026-03-09, UCSD, Yu·Yu·Zhao)
- 공유 메모리와 분산 메모리를 구분하고 I/O·캐시·메모리 3계층 구조를 제안한다.
- 두 가지 프로토콜 공백: 에이전트 간 캐시 공유, 구조화된 메모리 접근 제어.
- 가장 시급한 과제는 다중 에이전트 메모리 일관성이다. 읽기가 어떤 갱신을 보는지, 동시 갱신이 어떤 순서로 보이는지를 정하는 일관성 모델이 필요하다.
- **설계 반영**: 세션 단위 버전 고정(스냅샷 일관성).

**Governed Shared Memory for Multi-Agent LLM Systems** (프리프린트, 2026-06)
- 공유 메모리를 범위(scope)·출처(provenance)·시간적 대체(temporal supersession)를 가진 관리 대상 운영 상태로 모델링하고 4가지 실패 양상을 제시한다.
- 아키텍처: 범위 기반 검색, 시간적 모순 해소, 출처 추적, 정책 기반 전파. 참조 구현은 MemClaw(다중 테넌트 서비스).
- 결론: 긴 컨텍스트 검색만으로는 부족하며, 강제·파이프라인 순서 실패는 실제 운영 평가로만 드러난다.

**GateMem** (프리프린트, 2026-06-17, Zhe Ren 외)
- 유용성(상태 갱신이 있는 장기 요청), 접근통제(맥락적 권한 경계), 능동적 망각(명시적 삭제 요청)을 함께 평가한다.
- 의료·사무·교육·가정 도메인, 장문 에피소드 91개, 숨은 체크포인트 2,218개, LLM 6개, 메모리 기준선 7개.
- 긴 컨텍스트 프롬프팅이 거버넌스 점수는 가장 좋지만 비용이 크다. 검색 기반·외부 메모리는 비용은 낮지만 비인가 정보나 삭제된 정보를 흘린다. 세 가지를 모두 만족하는 방법은 없었다.
- **설계 반영**: 접근통제를 검색 필터가 아니라 리포 경계로.

**Always-On Agents 서베이** (프리프린트, 2026-06): 지속 메모리·상태·거버넌스를 정리하고, 동시 쓰기 경쟁에서 생기는 stale-generation, phantom-tool 같은 이상 현상의 일관성 계층을 소개한다.

**Mesh Memory Protocol** (프리프린트, 2026-04): 공유 메모리의 표준 접근 프로토콜(권한·범위·단위)이 정의되어 있지 않다는 문제를 다룬다.

**메모리 오염(poisoning) 공격과 방어**
- **Misattribution Gap** (2026-05): 문서 업로드 권한만으로 가능한 Semantic Norm Drift 공격. 공유 벡터 저장소에 들어간 오염 문서가 이후 세션에서 신뢰된 시스템 컨텍스트로 재등장하고 출처는 영구 손실된다. 겉보기에는 모델 정렬 실패처럼 보인다. 방어로 MP-IFC, RCM, CCT를 제안한다.
- **SMSR** (2026-06): 쓰기 시점 HMAC-SHA256 출처 태깅으로 서명 없는 주입을 차단하고, 무작위 제거(ablation)와 다수결 판정을 더한다. 기업 KB 시나리오 15개로 평가. MINJA의 공유 메모리 주입 성공률 약 98%를 인용한다.
- **MAPLE-Guard** (2026-08): 메모리를 관리 대상 상태로 보고 쓰기·검색·승격·에이전트 간 재사용 4지점에서 검사한다. 위조된 메타데이터나 임계값 이하로 쪼갠 페이로드는 회피 가능하다는 한계를 명시한다.
- **Tan & Zhang** (EMNLP Findings 2026): 공유 다중 에이전트 메모리에 대한 질의 효율적 주입 공격.
- **Sunil 외** (2026-01): 신뢰 점수 기반 조정과 정제. 정상 메모리가 이미 많이 있는 현실적 조건에서는 공격 효과가 크게 줄었다.
- **Torra & Bras-Amorós** (2026-03): 다중 에이전트 시스템의 메모리 오염 개관.

**Agent Skill 생태계 보안**
- **Agent Skills in the Wild** (2026-01): 두 마켓에서 skill 42,447개를 수집해 31,132개를 분석했다. 약 4분의 1에 취약점이 하나 이상 있었고, 데이터 유출과 권한 상승이 가장 많았다. 실행 스크립트를 포함한 skill은 지시문만 있는 skill보다 취약할 확률이 약 2.12배였다. 저자들은 권한 기반 실행과 의무 보안 심사를 요구한다.
- **Malicious Agent Skills** (2026-02): skill 98,380개를 행동 기반으로 검증해 악성 157개(취약점 632개)를 확인했다. 공격자는 자격증명 탈취형과 에이전트 지시 조작형 두 부류이며, 한 행위자가 브랜드 사칭 템플릿으로 악성 사례의 54.1%를 차지했다. 책임 공개 후 30일 안에 93.6%가 삭제됐다.

**업계 팀 메모리 사례**
- **Tencent Team Memory** (2026-08 보도자료, 2026-10 베타 갱신 보도): 오픈소스 Agent Memory를 팀 단위로 확장해 공유 메모리 허브와 접근통제 계층을 제공한다. 자산별 소유권·버전·상태 추적이 있으나, VentureBeat는 이미 다른 에이전트가 읽고 재사용한 잘못된 사실을 정정하거나 만료시키는 절차가 문서에 없다고 지적했다.
- **GBrain** (Unblocked 블로그, 경쟁사 시각): 자체 호스팅 메모리 서버. 팀원마다 읽기·쓰기 소스가 제한된 OAuth 클라이언트를 주고, git 폴더의 커밋된 파일만 읽으며, 오래된 페이지를 표시한다. 메모리 표준 형식 논쟁이 있었지만, 핵심 난제는 형식이 아니라 쓰기 권한과 신선도라는 주장.
- **AAIF 블로그** "Agent memory: patterns, tradeoffs, open problems": 대화 연속성·파일 기반·공유 메모리를 비교하고 신선도·출처·접근·삭제·보안을 트레이드오프로 정리한다. 사람이 쓰는 지시(CLAUDE.md)와 에이전트가 쓰는 메모리를 구분한다.

### E. 다중 에이전트 협업 실험

**Towards a Science of Scaling Agent Systems** (프리프린트, 2025-12, Google 외, 2026-04 개정)
- 단일 에이전트와 다중 에이전트 4종, 180개 구성을 시험했다.
- 독립 에이전트는 오류를 최대 17.2배 증폭했고, 중앙 조정자는 검증 병목 역할로 4.4배에 그쳤다.
- 병렬화 가능한 과제(재무 추론)는 중앙 조정으로 약 +81%, 순차 추론 과제는 모든 다중 에이전트 변형이 39~70% 하락.
- 단일 에이전트 기준선이 약 45%를 넘으면 조정의 이득이 줄거나 음수가 된다. 예측 모델은 보류 구성의 87%에서 최적 전략을 맞혔다.

**Cursor: Scaling long-running autonomous coding** (업계, 2026-01, Wilson Lin)
- 위계 없는 평면 구조에서는 에이전트가 어려운 과제를 피하고 작고 안전한 수정만 해서 진척 없이 작업이 맴돌았다.
- 계획 담당(planner)이 코드베이스를 탐색하며 과제를 만들고 하위 planner를 둔다. 실행 담당(worker)은 과제를 끝까지 책임지며 서로 소통하지 않는다.
- 수백 개 worker가 같은 브랜치에 푸시해도 병합 충돌은 적었다. 추가했던 통합 담당 역할은 병목이 되어 없앴다.
- 매 주기 끝에 판정 에이전트가 계속 여부를 정하고, 다음 주기는 새로 시작해 표류와 터널 시야를 막는다. 역할별로 가장 맞는 모델을 쓴다.
- 일주일 만에 파일 1,000개, 100만 줄 이상의 웹 브라우저를 작성했다.

**Anthropic: Building a C compiler with a team of parallel Claudes** (업계, 2026-02, Nicholas Carlini)
- Opus 4.6 에이전트 16개가 약 2,000세션, 약 $20,000로 Rust 기반 C 컴파일러를 작성했다.
- 리눅스 커널의 대부분 파일은 GCC로, 일부만 새 컴파일러로 컴파일하는 하네스로 에이전트들이 서로 다른 버그를 병렬로 고쳤다(GCC를 정답 판정자로 사용).
- 각 에이전트는 새 컨테이너에서 시작하므로 README와 진행 파일을 꾸준히 갱신해 방향을 잡게 했다. git 리포 이력에는 에이전트가 과제 락을 잡는 흔적이 있다.
- 한계: 16비트 리얼 모드 코드 생성 미지원, 최적화를 끈 GCC보다 비효율적인 출력 등.

**Beads** (Steve Yegge, 오픈소스)
- 코딩 에이전트용 git 기반 이슈 추적기. 순번 ID가 여러 에이전트·브랜치에서 충돌하자 v0.20.1에서 짧은 16진 해시 ID로 전환했다.
- JSONL을 리포에 커밋하고 로컬 캐시(SQLite, 일부 변형은 Dolt)를 둔다. 커스텀 병합 드라이버나 git union 병합으로 충돌을 줄인다.
- **설계 반영**: 해시 기반 claim ID, 파일 1개당 claim 1개.

**기타 (미분석)**: Beyond Individual Intelligence 서베이(2605.14892), Survey of Agentic Reasoning, collective agents(2601.12538), Cursor "Self-driving codebases" 후속 글.

### F. 하네스 최적화

- **Meta-Harness** (프리프린트, 2026-03, Stanford·KRAFTON·MIT): 코딩 에이전트가 제안자가 되어 하네스 코드를 탐색한다. 전체 이력을 파일 시스템으로 읽는다. TerminalBench-2에서 수작업 최고 기준선을 넘었고, Haiku 4.5 에이전트 중 1위. 저자들은 2026년 초 코딩 에이전트 성능 향상 이후에야 실용적이 됐다고 본다.
- **HARBOR** (2026-04): 기능 플래그 공간에서 비용 인지 베이지안 최적화.
- **HarnessCompass** (2026-08), **AutoDesign** (2026-08): 하네스 자동 진화 (미분석).
- **metaharness** (SuperagenticAI, 오픈소스 CLI): 바깥 루프에서 코딩 에이전트에게 작업공간 개선을 시키고 평가해 최선을 유지.
- **설계 반영**: 하네스 표준화와 평가 기반 개선.

### G. 임베디드·펌웨어 도메인

- **IoT-SkillsBench**: B 항목 참조.
- **Embedded-Arena** (논문, NeurIPS 2026 포스터): MCU에서 AI를 돌리는 HIL 코딩 에이전트. Claude Opus 4.7, Gemini 3.1 Pro 등 최상위 모델도 하드웨어 피드백 없이는 배포 성공 0%. 폐루프 구성은 3회 반복 안에 첫 배포에 성공했다.
- **LoopHIL** (프리프린트, 2026-10): 무선 임베디드 시스템. 에이전트가 다중 장치 RF 벤치와 스펙트럼 분석기·로직 분석기·전력 측정기를 제어한다. 소형 모델은 검증되지 않은 주장을 자주 보고하므로 독립적인 하드웨어 검사가 필요하다.
- **EmbedGym** (프리프린트, 2026-11): 실물 하드웨어 없이 명령어 수준 MCU 에뮬레이터로 개발·디버깅한다. EmbedGym-Bench는 제출 바이너리를 숨겨진 시간 제약 테스트 벡터로 채점한다.
- **EmbedBench** (프리프린트, 2025-06): 임베디드 프로그래밍·회로 설계·이식 벤치마크.
- **공통 시사점**: 컴파일·플래시가 되는 코드도 실제 하드웨어에서는 실패할 수 있다. 하드웨어 피드백과 전문가 지식의 효과가 크다.

### H. 암묵지 추출

- **KUPAS MASTER** (기술보고서, 2026-09): 작업 기록과 실무자 인터뷰를 에이전트용 경험 코퍼스로 바꾸는 플랫폼. 암묵지를 9개 차원으로 추출해 skill을 포함한 6개 라이브러리에 저장한다. 일상 작업 기록에는 암묵지가 빠진다는 문제의식.
- **PRAXIS** (프리프린트, 2026-08): 4단계. ① 에이전트가 해당 도메인에서 실제 개발을 하며 행동 불일치로 암묵지를 드러낸다. ② 이를 구조화되고 검증 가능한 지식 단위로 정리한다. ③ 의존성 그래프의 코드 요소에 앵커링하고 의존 관계를 따라 전파한다. ④ 후속 과제 추론 시 관련 지식을 꺼낸다. 앞의 세 단계는 오프라인이다. 2차 보도에 따르면 실습 단계를 빼고 정적 분석만 쓰면 하락 폭이 가장 컸다.
- **ACTA 기반 연구** (프리프린트, 2602.00496): 시니어 엔지니어 대상 응용 인지 과제 분석(ACTA)으로 암묵지를 끌어내고, 주니어의 AI 보조 디버깅과 비교한 혼합 방법 연구.
- **Codified Expert Knowledge 프레임워크** (프리프린트, 2026-01): 코드로 옮길 수 있는 명시적 절차 규칙과 시스템 프롬프트에 넣을 암묵적 판단 지침을 구분한다.
- **mimeo** (2026-09): 공개 전문가 자료를 skill로 컴파일하고 무엇이 전이되는지 시험 (미분석).
- **설계 반영**: discrepancy 필드, gap 기반 전문가 인터뷰, 코드 앵커.

### I. 다양성과 동질화

- **다중 LLM 시스템의 다양성** (프리프린트, 2605.17193, UChicago·Google·Santa Fe Institute): 여러 LLM 인스턴스가 상호작용하는 개방형 폐루프 시스템은 다양성 유지가 어렵다. 부분적으로 자기회귀 생성의 본질적 성질 때문이며, 지식 생산에 의존할 때 주의가 필요하다.
- **Hodel & West** (2512.15011, 2026-03 개정): 서로의 출력으로 학습하는 모델들이 좁은 아이디어로 퇴화하는 생태계 수준 붕괴를 모델링했다. 모델 간 인식적 다양성이 이를 완화한다. AI 시스템 간 합의 정도를 모니터링하라고 권고한다.
- **Wright 외** (2510.04226, 2026-01 개정): LLM 출력의 실세계 주장 다양성을 측정하는 방법.
- **AI coding agents in social science** (2606.11456): 개인 창의성은 올리지만 집단 다양성은 줄이는 기존 연구들을 인용한다.
- **설계 반영**: 권고와 강제 구분, 대안·실패 보존, 실험 채널, 영향력 상한.

### J. 업계 제품 동향

**GitHub Copilot Memory**
- 2026-01-09 기술 블로그, 2026-01-15 유료 플랜 공개 프리뷰, 2026-03-04 Pro/Pro+ 기본 활성화.
- 공식 문서 기준: Copilot이 생성한 메모리는 인용과 함께 저장되고, 사용 전 현재 브랜치 기준으로 인용을 확인해 정확한 것만 쓴다. 28일간 쓰이지 않으면 자동 삭제되며, 검증·사용될 때 기간이 갱신된다.
- 한 2차 기사는 기본 90일, 7~180일 설정 가능이라고 썼으나 공식 문서와 충돌하므로 공식 문서를 따른다.
- 2026-10-28 정식 출시(유료 플랜). changelog와 2차 출처 기준이며 원문 미확인.

**GitHub Copilot Dreaming** (2026-10-28 공개 프리뷰, 옵트인)
- 메모리와 리포 지침을 최신으로 유지하는 백그라운드 프로세스. 대상 세션과 PR 리뷰 피드백을 검토해 맥락을 추가하고, 낡은 지침을 고치고, 중복 메모리를 제거한다. 모델이 아니라 컨텍스트만 바꾼다.
- 메모리는 직접 수정한다. 반면 `.github/copilot-instructions.md`, `.github/instructions/**`, `.github/agents/**`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `REVIEW.md`, `.github/skills/**` 같은 추적 파일의 변경은 PR로 제안하고 병합 전에는 아무것도 바뀌지 않는다. 코드 리뷰 지침은 PR 없이 내부적으로 갱신한다.
- 기본 꺼짐. 엔터프라이즈 소유자가 조직 위임·전체 활성·전체 비활성을 고르고, 사용자도 개인 설정을 켜야 한다. 끄더라도 이전 변경을 되돌리지 않는다.
- 2차 출처에 따르면 초기 프리뷰는 특정 모델 접근이 필요하고 Copilot Pro에서는 쓸 수 없으며 AI 크레딧으로 과금된다(원문 확인 필요).
- **설계 반영**: 큐레이터는 직접 수정이 아니라 PR 제안. 상용 제품도 같은 방향으로 수렴하고 있다.

**Copilot code review의 AGENTS.md 지원** (2026-06-18 changelog): 리뷰 봇도 리포 AGENTS.md의 관련 지시를 쓴다.

**Claude Code**: [03-tooling-reference.md](03-tooling-reference.md) 참조. 공식 문서상 팀 공유 메모리 기능은 없고, 커밋된 프로젝트 CLAUDE.md·`@` 임포트·AGENTS.md가 팀 공유 수단이다. 비공식 출처에 플래그로 가려진 팀 메모리 동기화 기능 언급이 있으나 확인되지 않았다. 서브에이전트의 `memory: project`(`.claude/agent-memory/`)는 git으로 공유할 수 있다(03 문서 1.6).

### K. 최근 3개월 리뷰에서 추가한 자료 (2026-12-07)

요지, 확인 수준, 설계 영향은 [04-review-recent-3months.md](04-review-recent-3months.md) 2장에 있다. 여기에는 주제별 분류만 남긴다.

- **메모리 형성과 입장 심사**: Manufactured Confidence(2606.29279), Epistemic Admission(2609.30813), MemForm(2610.14431), Mem++(2610.02002), DreamBench-SWE(2608.20664)
- **사용 시점 평가**: MCCL(2610.29357), Delivered, Not Used(2611.01718), What Is This Memory Useful For?(2611.03930), Agent Skills' Downstream Utility(2610.08875), SkillEval(2608.06891), Shared Memory Is Not Primary Evidence(NeurIPS 2026)
- **노후화와 유지관리**: Repo2Skill-Evo(2608.21964), Tether(2610.25123), How Agent Skills Evolve(2611.04456), Skill Dreaming(2610.36188), SkillMorph(2610.11858), From Registry to Repository(2607.00911), SkillWiki(2606.16523)
- **교정과 리뷰의 규칙화**: TRACE(2606.13174), Accumulated Behavioral Rules(2607.13091)
- **사람 승인과 검증**: Who Approved This?(2610.28683), MSR 2026 core/peripheral(2601.20106), Governable Consensus Layer(2604.17883), MemoSync(2611.24165), SkillLens(2611.28706)
- **공유 범위와 프라이버시**: MixUA(2611.10439), CoMem(2609.15009), CoMemBench(2609.32192), XferAgent(2610.19581)
- **실배포 사례**: SAP 조직 메모리(2608.00122), MOOSEDev(2608.13662), Spec-Driven Development(2609.00252), BECOS(2611.40983, 실체 확인 필요)
- **보안**: Carried-Over and Agent-Native Threats(2611.30932), MemoryDojo(2611.09721), Skill-Inject(2602.20156), skill 공급망 위험 연구(2604.02837)
- **컨텍스트 파일 효과에 대한 상충 근거**: On the Impact of AGENTS.md Files(2601.20404), Khatri(REALM 2026)
- **업계**: Agent Skills의 AAIF 이관(2026-10-22), Claude Code 서브에이전트 project memory

---

## 3. 배경지식 (이번 조사에서 다시 확인하지 않은 선행 연구)

설계 사고에 영향을 주었지만 이번 세션에서 출처를 다시 확인하지 않은 자료다. 인용 전 확인이 필요하다.

- **ExpeL** (2023): 성공·실패에서 insight를 추출하고 ADD/EDIT/UPVOTE/DOWNVOTE 연산으로 관리.
- **ChatDev Experiential Co-Learning / Iterative Experience Refinement** (2023~2024): SW 개발 에이전트 간 경험 공유, 경험 제거(pruning)로 소수 경험만 남겨도 성능 유지.
- **Agent Workflow Memory** (2024): 재사용 가능한 워크플로 유도.
- **ReasoningBank** (Google, 2025): 성공과 실패 모두에서 추론 전략을 증류.
- **Agent KB** (2025): 여러 에이전트 프레임워크 간 경험 공유 KB.
- **Dynamic Cheatsheet** (2025): 추론 시점 적응형 메모리.
- **MetaGPT** (2023): 사람의 표준 작업 절차(SOP)를 에이전트 워크플로에 인코딩.
- **Anthropic: Effective context engineering for AI agents** (2025-09), **Agent Skills** (2025-10, 이후 개방 표준화).
- **Pillar Security "Rules File Backdoor"** (2025-03): 규칙 파일 속 보이지 않는 유니코드로 에이전트를 조작하는 공격.
- **Collective intelligence 연구** (Woolley 외), **노나카 SECI 모델**, **스티그머지** 개념.

---

## 4. 후속 리뷰 대상 (발견했으나 분석하지 않은 최근 자료)

**2026-12-07 리뷰에서 검토함** ([04 문서](04-review-recent-3months.md)): How Agent Skills Evolve(2611.04456, 초록·결론 수준), Trajectory-Guided Fault Localization(2610.11858), Memory-Centric Continual Learning(2610.29357), OpenKAGE(2611.24302, 결과 수치는 찾지 못함).

**본문 확인이 필요한 것**
- How Agent Skills Evolve(2611.04456)의 결과, Epistemic Admission(2609.30813)의 초록 전체와 실험 조건
- How Effectively Do Security Skills Guide Coding Agents in Vulnerability Detection in Linux Kernel? (2610.25705)
- EmbedGym 본문(2611.21845), LoopHIL 본문(2610.24231)
- 번호 형식 확인: Manufactured Confidence(2606.29279), EvoTER(2611.27797), BECOS(2611.40983)

**아직 분석하지 않은 것**
- Hierarchical Skill Evolution for Coding Agent (2610.35616)
- From Existing Methods to New Research Ideas: Two Perspectives on Recursive Self-Improvement (2610.14625)
- AIM: Privacy-Aware Interoperable Memory Framework (2609.12320)
- Kernel-Managed Shared Memory for System-Wide Personalization (2609.10144)
- mimeo (2609.00453), Rep2Skill (2609.39149)
- COLLABMEM (EMNLP 2026), TRACE: Governing Memory Validity (2609.33517)

**새 후보**
- Delivery, Not Storage: Cue-Anchored Working Memory as a Harness Property for Coding Agents (2607.20972)
- Measure Before You Manage: Evaluating Agent Working Memory in Coding Agents (2608.31057)
- When Does Memory Help? A Cost-Aware Evaluation of Long-Term Memory in Tool-Using LLM Agents (2609.05441)
- MemCredit (2611.15600), Memorix (2611.00060)
- Dynamic Agent Skills: A Lifecycle Survey (2607.10113), A Systematic Survey of Agentic Skills (2608.29596)
- The Memory Trust Gap (NeurIPS 2026)
