# U03-A1.2 화면 재감리 보고서

## 1. 재감리 개요
- result: PASS
- scope: U03-A1.1 Visual Correction + Excel Read-only Fix 결과를 수정 없이 재감리
- rule: 코드, 테스트, 설정, outputs, audit_submit 산출물은 수정하지 않고 테스트 실행, 화면 캡처, mtime 확인, 보고서 작성만 수행
- local_url: `http://127.0.0.1:8501/?page=home`

## 2. 실행 환경
- 기준일시: 2026-06-16 KST
- OS/Shell: Windows PowerShell
- Python: `.venv` Python 3.12.13
- Streamlit: 1.58.0
- browser automation: bundled Node.js 24.14.0 + Playwright, Microsoft Edge channel
- AGENTS.md: 확인함
- previous report: `audit/u03_a1_1_visual_correction_report.md` 확인함

## 3. 테스트 결과
- status: PASS
- command: `.\.venv\Scripts\python.exe -m pytest -q`
- result: `292 passed in 34.42s`
- log: `audit/logs/u03_a1_2_pytest.txt`

## 4. Gate Runner 결과
- status: PASS
- command: `.\.venv\Scripts\python.exe tools\gate_runner.py ALL`
- result: `status=PASS`, `tests_passed=true`, `forbidden_patterns_found=[]`
- log: `audit/logs/u03_a1_2_gate_runner_all.json`

## 5. forbidden pattern scan 결과
- status: PASS
- production source hit: 0
- test-only hit: 37
- 판정: test-only hit는 금지 패턴 검증 카탈로그 및 Gate 테스트 문자열로 분리 보고, production fail 조건 아님
- log: `audit/logs/u03_a1_2_forbidden_pattern_scan.txt`

## 6. 캡처 방식
- 자동 캡처: PASS
- Home: 정확한 첫 viewport 기준으로 `1366x768`, `1440x900` 캡처
- 상세 페이지: Streamlit 내부 스크롤 컨테이너 때문에 1366폭 기준으로 높이를 확장해 주요 섹션과 next action을 한 장에 포함
- Excel 페이지: 생성/재생성 버튼 클릭 없음, 기존 파일 상태 조회만 수행
- log: `audit/logs/u03_a1_2_capture_notes.txt`

## 7. 캡처 파일 목록
- `audit/screenshots/u03_a1_2/home_1366.png` - 1366x768
- `audit/screenshots/u03_a1_2/home_1440.png` - 1440x900
- `audit/screenshots/u03_a1_2/kpi_forecast_1366.png` - 1366x2500
- `audit/screenshots/u03_a1_2/scenarios_1366.png` - 1366x1800
- `audit/screenshots/u03_a1_2/report_1366.png` - 1366x1800
- `audit/screenshots/u03_a1_2/history_1366.png` - 1366x1800
- `audit/screenshots/u03_a1_2/excel_1366.png` - 1366x1800
- `audit/screenshots/u03_a1_2/audit_1366.png` - 1366x1800

## 8. Home 재감리 결과
- status: PASS
- evidence: `audit/screenshots/u03_a1_2/home_1366.png`, `audit/screenshots/u03_a1_2/home_1440.png`
- issues: 없음
- recommendation: PASS 기준 유지
- 확인: 1366/1440 첫 viewport에서 chart body가 above fold이며, blank area 없음
- 확인: 제목 `달성 추이 및 월말 예측 구간`, 목표 누적선, 현재 누적 실적선, projection mid line, forecast band, 현재 위치, 다음 마감 marker 확인
- 확인: `달성 확률`, `성공 확률`, `95% 신뢰구간` 표현 없음
- 확인: decision panel은 차트를 밀어내지 않고 보조 판단 패널로 배치됨
- 확인: 목표 상태, 월마감 예상, 목표 대비 차이, 다음 마감 누적선 필요실적 표시

## 9. Projection chart 재감리 결과
- status: PASS
- evidence: `audit/screenshots/u03_a1_2/home_1366.png`, `audit/screenshots/u03_a1_2/home_1440.png`
- issues: 없음
- recommendation: 현재 chart-first 구조 유지
- 확인: target/actual/projection/band/marker 모두 읽힘
- 확인: chart card 내 불필요한 빈 영역 재발 없음

## 10. Nav / Top status bar 재감리 결과
- status: PASS
- evidence: 전체 캡처 공통
- issues: 없음
- recommendation: 현재 nav rail과 top status bar 유지
- 확인: 좌측 nav rail이 제품 메뉴처럼 보이고 active page 표시가 명확함
- 확인: nav underline 및 visited blue link 느낌 없음, 자동 스캔상 `navUnderlineCount=0`
- 확인: 1366 기준 nav 폭 과하지 않음
- 확인: 앱명 `마감 페이스 체크`, `MONTH-END PACE CHECK` 표시
- 확인: Audit page에서 Auth Gate는 로컬 운영 기준이며 외부 배포 전 복원 예정으로 표시됨

## 11. KPI 페이지 재감리 결과
- status: PASS
- evidence: `audit/screenshots/u03_a1_2/kpi_forecast_1366.png`
- issues: 없음
- recommendation: 현재 모델 비교 chart와 KPI summary 유지
- 확인: F1_CUMULATIVE_RATE, F2_LAST_TWO_CLOSES, F3_DAY_CLOSE_WEIGHTED 표시
- 확인: F1/F2/F3 모델 결과와 mini chart mark가 blank 아님
- 확인: 대표 월마감 예상, 목표선, target_status, target_variance, surplus_to_target, 다음 마감 누적선 필요실적 표시
- 확인: next action panel DOM 확인됨

## 12. Scenario 페이지 재감리 결과
- status: PASS
- evidence: `audit/screenshots/u03_a1_2/scenarios_1366.png`
- issues: 없음
- recommendation: P/O/N 전략 카드와 compact chart 유지
- 확인: UNDER_TARGET 영역과 P1_ALL_REMAINING, P2_CLOSE_DAY_FOCUSED, P3_NON_CLOSE_DAY_FOCUSED 카드 표시
- 확인: OVER_TARGET 영역과 O1_TARGET_HOLD_BUFFER, O2_STRETCH_TARGET_CAPTURE, O3_QUALITY_GUARD_RELIEF 카드 표시
- 확인: ON_TARGET / Neutral 영역 표시
- 확인: 전략별 월말 도착점 compact chart가 blank 아님
- 확인: O1/O2/O3는 문구와 운영 의미가 구분됨
- 확인: P1/P2/P3는 현재 상태에서 참고용이어도 실제 카드로 표시됨
- 확인: next action panel DOM 확인됨

## 13. Report 페이지 재감리 결과
- status: PASS
- evidence: `audit/screenshots/u03_a1_2/report_1366.png`
- issues: 없음
- recommendation: 현재 보고 메모 구조 유지
- 확인: 보고 메모 제목, 요약, 운영 판단, 권장 액션, 리스크, 복사용 보고문, Excel 포함/연계 안내 확인
- 확인: next action panel 표시

## 14. History / Backtest 페이지 재감리 결과
- status: PASS
- evidence: `audit/screenshots/u03_a1_2/history_1366.png`
- issues: 없음
- recommendation: 현재 이력/Backtest empty state와 chart 유지
- 확인: 예측 이력 / Backtest 제목, 완료월 비교 영역, forecast_history, final_actuals empty state, 모델 오차/bias, 예측 추이, target_status 분포 확인
- 확인: 데이터 부족 시 empty state 표시
- 확인: next action panel DOM 확인됨

## 15. Excel 공유 페이지 재감리 결과
- status: PASS
- evidence: `audit/screenshots/u03_a1_2/excel_1366.png`
- issues: 없음
- recommendation: read-only default 유지, 재생성은 명시적 버튼 조건으로만 유지
- 확인: Excel 공유 제목, 최신 리포트 상태, outputs/latest 안내, archive_invalid 제외 안내, ScenarioGrid 컬럼 검증 안내 표시
- 확인: 읽기 전용 상태 조회 안내 표시
- 확인: 생성/재생성 버튼은 클릭하지 않음
- 확인: 다운로드는 기존 파일 다운로드 구조
- 확인: next action panel DOM 확인됨

## 16. Audit 페이지 재감리 결과
- status: PASS
- evidence: `audit/screenshots/u03_a1_2/audit_1366.png`
- issues: 없음
- recommendation: U03-A1.2 로그 링크는 별도 후속에서 필요 시 갱신
- 확인: pytest 상태, Gate Runner 상태, forbidden scan 상태, U03-A1.1 검증 상태 표시
- 확인: Auth Gate는 후속 복원 예정으로 표시
- 확인: Public 배포 및 secrets 제외 주의 표시
- 확인: next action panel 표시

## 17. Excel read-only mtime 전후 비교
- status: PASS
- evidence: `audit/logs/u03_a1_2_output_mtime_check.txt`
- before: `## BEFORE_CAPTURE`
- after: `## FINAL_AFTER_KPI_RECAPTURE`
- result: `outputs_latest_mtime_unchanged_after_kpi_recapture=PASS`
- output artifacts created or modified: none observed
- note: Excel 페이지 캡처 중 생성/재생성 버튼을 누르지 않음

## 18. 디자인 품질 판정
- status: PASS
- evidence: 전체 캡처
- 확인: 밝은 웜 그레이 배경 유지
- 확인: 오프화이트 카드 유지
- 확인: muted teal accent 유지
- 확인: chart-first dashboard 구조 유지
- 확인: O1/O2/O3 차별 유지
- 확인: gradient, purple SaaS 느낌, Control Room 톤, 거대한 Hero, 과한 명조 제목 없음
- 확인: underlined link nav 없음
- 확인: 1366~1440px 기준 실무용 daily operation workbench 밀도 유지

## 19. 남은 리스크
- 실제 운영 데이터 입력 시 chart scale 및 label 위치 변동 가능성
- 1366 이하 해상도 추가 확인 필요
- 최신 Excel 리포트 재생성은 별도 후속
- R01 Auth Gate 복원은 별도 후속
- Streamlit/Altair chart는 내부 스크롤 진입 후 렌더되는 구간이 있어 자동 캡처 시 충분한 대기와 스크롤 트리거가 필요

## 20. 다음 권장 단계
- PASS 기준 충족 후 최신 Excel 리포트는 명시적 버튼 또는 별도 운영 절차로 재생성

## 21. not changed
- `app.py`: 수정하지 않음
- `src/`: 수정하지 않음
- `tests/`: 수정하지 않음
- `config/`: 수정하지 않음
- `data/sample/`: 수정하지 않음
- `outputs/`: 원본 파일 수정 없음, mtime 불변
- `tools/`: 수정하지 않음
- `requirements.txt`: 수정하지 않음
- `AGENTS.md`: 수정하지 않음
- `README.md`: 수정하지 않음
- `.streamlit/secrets.toml`: 읽거나 출력하거나 수정하지 않음
- `audit_submit/`: 수정하지 않음
- `audit_submit.zip`: 재생성하지 않음

