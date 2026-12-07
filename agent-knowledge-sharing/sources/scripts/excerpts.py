import sys, re, os
T = sys.argv[1]
checks = [
 ("2610.36188", "Skill Dreaming", "SWE-bench Pro 해결률 79% → 88%", r"increases the official resolved rate from 79%"),
 ("2611.04456", "How Agent Skills Evolve", "네 가지 유지관리 요건", r"four properties: skills should be triggerable"),
 ("2610.04832", "Agent Skill Evolution", "skill 3,159개, 리포 856개", r"3,159 Skills in 856 repositories"),
 ("2610.04832", "Agent Skill Evolution", "개정된 skill의 60%가 길어짐", r"60% of revised Skills end longer"),
 ("2611.24165", "MemoSync", "과제 점수 59.8% / 47.7% / 51.1%", r"MemoSync participants scored 59\.8%"),
 ("2611.30932", "Carried-Over and Agent-Native Threats", "악용 경로가 확인된 skill 315개", r"confirm 315 skills with an exploitable"),
 ("2606.29279", "Manufactured Confidence", "추출 모델 4종 모두 단서 제거", r"every extractor de-hedges"),
 ("2606.29279", "Manufactured Confidence", "전언형 표현은 가장 강한 모델만 구분", r"cracked only by the strongest model"),
 ("2606.29279", "Manufactured Confidence", "지시가 아니라 중복 출처가 효과", r"Redundancy, not the instruction"),
 ("2608.00122", "SAP 조직 메모리", "기여 900건, 483건, 메모리 1,144개", r"processed 900 contributed learnings"),
 ("2608.00122", "SAP 조직 메모리", "PostToolUse·Stop hook 포착", r"two Hook events, PostToolUse and Stop"),
 ("2601.20106", "MSR 2026 core/peripheral", "체크 통과율 51.2% 대 43.1%, 체크 없이 머지 거의 두 배", r"rates of 51\.2% and 43\.1%"),
 ("2601.20106", "MSR 2026 core/peripheral", "에이전트 PR 평균 6.08 대 3.73", r"peripheral developers \(6\.08\)"),
 ("2609.30813", "Epistemic Admission", "합의·일관성·출처 권위가 거짓의 통로", r"agreement, consistency and source authority"),
 ("2610.19581", "XferAgent", "공유 전 민감 정보 제거, 형식적 보장 없음", r"removes task-specific and execution-sensitive"),
 ("2607.00911", "From Registry to Repository", "원본 갱신을 거의 반영하지 않음", r"rarely incorporate subsequent updates"),
 ("2606.13174", "TellOnce (구 TRACE)", "교정을 규칙과 실행 체크로", r"converts user corrections into reusable behavioral rules"),
 ("2611.24302", "OpenKAGE", "skill은 작성자가 관리, 상황 기억은 비공개", r"remain maintained by their authors"),
 ("2609.15009", "CoMem", "사용 빈도 기반 롤링 정리", r"usage-aware rolling pruning"),
 ("2609.00252", "Spec-Driven Development", "영속 공유 지식", r"persistent shared knowledge, governs"),
 ("2604.17883", "Governable Consensus Layer", "교차 링크와 출처 검사가 있는 기록", r"ledger with cross-links and provenance checks"),
 ("2608.10319", "Do Personalized Skills Help", "13명의 세션 206개", r"206 real-world developer"),
 ("2608.10319", "Do Personalized Skills Help", "풀링한 범용 skill이 개인화보다 나음", r"personalized skills yielded small and inconsistent"),
 ("2602.12670", "SkillsBench (v4)", "자가 생성 skill −8.1 / −11.3 / −11.5pp", r"Self-generated Skills land below"),
 ("2512.08296", "Towards a Science of Scaling Agent Systems", "오류 증폭 17.2배 → 4.4배", r"reduces trace-level error amplification from 17\.2"),
 ("2512.08296", "Towards a Science of Scaling Agent Systems", "단일 에이전트 45% 이상이면 조정 이득 감소", r"already exceeds 45%"),
 ("2604.19837", "Forage V2", "지식 항목은 덮어쓰지 않음(append-only)", r"knowledge entries are never overwritten"),
 ("2608.19784", "PRAXIS", "행동 불일치로 암묵지 드러냄", r"surface tacit knowledge through behavioral discrepancies"),
 ("2602.11988", "Evaluating AGENTS.md (v3)", "개발자 작성 파일이 LLM 생성보다 평균 7% 높음", r"outperform LLM-generated ones by a significant margin"),
 ("2602.11988", "Evaluating AGENTS.md (v3)", "LLM 생성 소폭 음(−), 개발자 작성 소폭 양(+)", r"marginal negative effect on task success"),
 ("2606.07412", "Socratic-SWE", "기본 대비 +7.80, SSR 대비 +3.40", r"\+7\.80 over"),
]
def clean(s):
    s = re.sub(r'\s+', ' ', s)
    return s.strip()
print('| 논문 | 확인한 내용 | 원문 발췌 (본문 텍스트, 줄 번호) |\n|---|---|---|')
for aid, name, claim, pat in checks:
    p = os.path.join(T, aid + '.txt')
    lines = open(p, encoding='utf-8', errors='ignore').read().split('\n')
    hit = next((i for i, l in enumerate(lines) if re.search(pat, l, re.I)), None)
    if hit is None:
        print(f'| {aid} {name} | {claim} | (찾지 못함) |'); continue
    win = clean(' '.join(lines[max(0, hit-1): hit+3]))
    m = re.search(pat, win, re.I)
    s = max(0, m.start() - 160); e = min(len(win), m.end() + 260)
    q = ('…' if s > 0 else '') + win[s:e] + ('…' if e < len(win) else '')
    q = q.replace('|', '\\|')
    print(f'| [{aid}](https://arxiv.org/abs/{aid}) {name} | {claim} | "{q}" (약 {hit+1}행) |')
