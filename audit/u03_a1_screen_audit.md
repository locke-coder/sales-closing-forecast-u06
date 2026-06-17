# U03-A1 Screen Capture Audit

## 1. 감리 개요

- 대상: U03-A1 Workbench Compact + Visual Projection 구현 결과
- 목적: 실제 Streamlit 브라우저 화면 기준 UX/시각 품질 감리
- 전체 판정: **FAIL**
- 핵심 사유: 테스트와 Gate는 PASS이나, Home 첫 화면에서 projection chart 본체가 fold 아래로 밀려 chart-first Workbench 기준을 충족하지 못함. 좌측 nav rail도 제품형 rail보다 Streamlit 기본 링크 목록처럼 보이며, Scenario compact chart와 KPI mini chart의 시각 마크 가독성이 부족함. 또한 Excel 페이지 캡처 중 `outputs/latest/daily_report_sales_20260612_v2.xlsx`가 갱신/생성되어 outputs 수정 금지 조건을 완전히 만족하지 못함.

## 2. 실행 환경

- OS/runtime: Windows PowerShell
- 작업 폴더: `C:\Users\Owner\Documents\월 마감 실적 추정 TOOL\sales-closing-forecast`
- 기준 일시: 2026-06-15
- Streamlit URL: `http://127.0.0.1:8501/?page=home`
- AGENTS.md: `sales-closing-forecast/AGENTS.md` 확인
- 구현 보고서: `audit/u03_a1_visual_projection_implementation_report.md` 확인

## 3. 캡처 방식

- status: PASS
- evidence: `audit/logs/u03_a1_screen_capture_notes.txt`
- automatic_capture: 성공
- method: Codex in-app Browser viewport override + Streamlit 내부 스크롤 후 캡처
- notes:
  - 브라우저 `fullPage` 옵션은 Streamlit 내부 스크롤 컨테이너 때문에 실제 전체 페이지로 확장되지 않았음.
  - 핵심 섹션은 마우스 휠 스크롤 후 지정 파일명으로 캡처함.
- manual_capture_needed: 없음

## 4. 캡처 파일 목록

- `audit/screenshots/u03_a1/home_1366.png`
- `audit/screenshots/u03_a1/home_1440.png`
- `audit/screenshots/u03_a1/kpi_forecast_1366.png`
- `audit/screenshots/u03_a1/scenarios_1366.png`
- `audit/screenshots/u03_a1/report_1366.png`
- `audit/screenshots/u03_a1/history_1366.png`
- `audit/screenshots/u03_a1/excel_1366.png`
- `audit/screenshots/u03_a1/audit_1366.png`

## 5. Home 화면 판정

- status: FAIL
- evidence:
  - `audit/screenshots/u03_a1/home_1440.png`
  - `audit/screenshots/u03_a1/home_1366.png`
- issues:
  - 1440x900 첫 화면에서 chart card 제목과 큰 빈 영역이 보이나 실제 chart 본체는 보이지 않음.
  - DOM 측정 기준 Home projection chart는 y=968에 위치해 900px 첫 화면 아래로 밀림.
  - KPI 카드와 decision panel은 보이나, chart-first Workbench라기보다 chart placeholder가 빈 상태로 보임.
  - "오늘의 마감 보드"는 보이나, 큰 문장형 헤더와 여백 때문에 compact workbench 밀도가 약함.
- recommendation:
  - Home projection chart 본체가 1366x768 첫 화면 안에 들어오도록 header/KPI/card 여백과 chart container 위치를 조정.
  - chart card 내부 상단 빈 여백을 제거하고, chart title 바로 아래에 SVG가 시작되도록 정렬.

## 6. Projection Chart 판정

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1/home_1366.png`
- issues:
  - 스크롤 후에는 목표 누적선, 현재 누적 실적선, projection mid line, 예상 도착 구간 band, 다음 마감 marker가 보임.
  - "예상 도착 구간" 라벨과 확률 오해 표현 회피는 확인됨.
  - "현재 위치" 텍스트 라벨은 없고 dot marker로만 인식됨.
  - 첫 화면에서는 chart 본체가 보이지 않아 projection 중심성이 약함.
- recommendation:
  - 현재 위치 marker에 명시 라벨 또는 tooltip-visible legend를 보강.
  - band 색 대비를 조금 높이고 첫 화면 안에서 band/marker가 함께 읽히게 배치.

## 7. Nav / Top Status Bar 판정

- status: FAIL
- evidence:
  - `audit/screenshots/u03_a1/home_1440.png`
  - `audit/screenshots/u03_a1/audit_1366.png`
- issues:
  - 좌측 nav가 파란 밑줄 링크 목록처럼 보여 제품형 rail보다 Streamlit 기본 링크 나열에 가까움.
  - active 상태는 "현재" 텍스트로는 보이나 rail item styling이 약함.
  - top status bar는 앱명, Month-End Pace Check, 기준월, 영업일, 마감일, 운영모드를 과하지 않게 보여줌.
  - Auth Gate는 Audit 페이지에서 "임시 비활성화"와 "R01 복원 필요"로 표현되어 복원 완료처럼 오해되지는 않음.
- recommendation:
  - 좌측 nav rail의 링크 밑줄을 제거하고 active background/indicator를 명확히 적용.
  - nav item 간격과 폭을 고정해 업무 메뉴처럼 보이게 정리.

## 8. KPI 페이지 판정

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1/kpi_forecast_1366.png`
- issues:
  - F1_CUMULATIVE_RATE, F2_LAST_TWO_CLOSES, F3_DAY_CLOSE_WEIGHTED와 모델 결과 표는 확인됨.
  - 대표 월마감 예상값, 목표선, target_status, target_variance, surplus_to_target, 다음 마감 누적선 필요실적은 확인됨.
  - F1/F2/F3 비교 mini chart는 mount되어 있으나 캡처상 축/범례만 강하고 실제 mark가 약하거나 거의 보이지 않음.
  - next action panel 텍스트가 확인되지 않음.
- recommendation:
  - mini chart mark 색/크기/라벨 대비를 보강.
  - KPI 상세 하단 또는 우측에 next action panel을 명시.

## 9. Scenario 페이지 판정

- status: FAIL
- evidence: `audit/screenshots/u03_a1/scenarios_1366.png`
- issues:
  - O1/O2/O3는 카드 문구로 구분됨: 버퍼 유지, Stretch 전환, 품질 방어.
  - 현재 over-target 샘플 상태에서는 UNDER_TARGET P1/P2/P3 카드가 보이지 않고, P1/P2/P3는 설명문/legend 수준에서만 확인됨.
  - O1_TARGET_HOLD_BUFFER, O2_STRETCH_TARGET_CAPTURE, O3_QUALITY_GUARD_RELIEF 같은 전략 ID 텍스트는 화면에 직접 보이지 않음.
  - 전략별 월말 도착점 compact chart는 DOM에는 값이 있으나 캡처상 chart body가 빈 흰 영역으로 보여 시각 증거가 약함.
  - next action panel이 확인되지 않음.
- recommendation:
  - current mode가 over-target이어도 P1/P2/P3 보정 전략 보존 상태를 별도 collapsed/disabled 영역으로 보여줄지 검토.
  - compact chart mark와 label이 실제 화면에서 보이도록 렌더/색상/높이를 조정.
  - 시나리오 page-level next action panel 추가.

## 10. Report 페이지 판정

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1/report_1366.png`
- issues:
  - 보고 메모 제목, 요약, 운영 판단, 리스크, 권장 액션, 복사용 보고문은 확인됨.
  - 보고문은 카드 안에서 대체로 읽기 좋음.
  - 중복 종결어미로 보이는 큰 문구 문제는 캡처 기준 발견하지 못함.
  - Excel 포함 여부와 next action panel은 별도 UI로 명확히 보이지 않음.
- recommendation:
  - Report 페이지에도 Excel 포함/공유 여부와 next action을 짧은 판단 패널로 추가.

## 11. History / Backtest 페이지 판정

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1/history_1366.png`
- issues:
  - 예측 이력 / Backtest 제목과 forecast_history 테이블은 확인됨.
  - 완료월 비교 문구와 final_actuals 부족 empty state는 확인됨.
  - DOM에는 Weighted Forecast, Confidence Band, Insight empty state가 있으나 첫 캡처에는 하단까지 모두 담기지 않음.
  - "Backtest Summary", "ModelWeights" exact label과 next action panel은 확인되지 않음.
- recommendation:
  - Backtest Summary / ModelWeights / ConfidenceBand / Insights를 고정 섹션 제목으로 통일.
  - 데이터 부족 상태에서도 한 화면에서 empty state 흐름이 보이도록 정보 밀도 조정.

## 12. Excel 공유 페이지 판정

- status: FAIL
- evidence: `audit/screenshots/u03_a1/excel_1366.png`
- issues:
  - Excel 공유 제목, 최신 리포트 상태, outputs/latest 안내, archive_invalid 제외 안내, ScenarioGrid 컬럼 점검, 다운로드 버튼은 확인됨.
  - 구버전/invalid 산출물이 운영 공유 대상처럼 보이지 않음.
  - next action panel은 확인되지 않음.
  - 화면 캡처를 위해 Excel 페이지를 렌더링하는 과정에서 `outputs/latest/daily_report_sales_20260612_v2.xlsx`가 2026-06-15 17:51:32에 갱신/생성됨. 이는 사용자가 지정한 outputs 수정 금지 조건의 scope violation임.
- recommendation:
  - "최신 리포트 재생성 필요 여부"와 "공유 가능/주의"를 next action panel로 분리.
  - 감리 전용 모드에서는 Excel 페이지가 산출물을 자동 생성하지 않고 read-only 상태만 표시하도록 분리 검토.

## 13. 검증 · 운영관리 페이지 판정

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1/audit_1366.png`
- issues:
  - pytest, Gate Runner, 금지 패턴, secrets 제외 안내, Auth Gate 상태는 확인됨.
  - Auth Gate는 복원 완료가 아니라 R01 복원 필요 상태로 표현되어 오해 위험이 낮음.
  - 화면에 보이는 로그 경로가 U02 로그 기준이며, 이번 U03-A1 screen audit 로그 상태가 직접 표시되지는 않음.
  - Public 배포 주의 exact text, audit_submit.zip 상태, next action panel은 확인되지 않음.
- recommendation:
  - 현재 U03-A1 감리 로그 경로와 PASS/FAIL 상태를 표시.
  - audit_submit.zip 상태와 Public 배포 주의를 명시.

## 14. 디자인 품질 판정

- status: FAIL
- evidence: 전체 screenshot set
- issues:
  - 밝은 웜 그레이 배경, 오프화이트 카드, muted teal accent는 유지됨.
  - gradient/purple SaaS/control-room/generic AI dashboard 톤은 보이지 않음.
  - O1/O2/O3 문구 차별은 유지됨.
  - 좌측 nav가 제품형 rail로 보이지 않고 기본 링크 묶음처럼 보임.
  - Home 첫 화면에서 chart body가 보이지 않아 daily operation workbench의 chart-first 밀도가 약함.
  - KPI/Scenario chart mark가 캡처 기준 충분히 읽히지 않음.
- recommendation:
  - nav, first viewport chart placement, compact chart mark contrast를 우선 보완.

## 15. 테스트 결과

- status: PASS
- evidence: `audit/logs/u03_a1_screen_pytest.txt`
- result: `288 passed in 26.54s`
- note: 화면 감리 전/후 실행했고, 최종 로그는 감리 후 실행 결과로 갱신함.

## 16. Gate Runner 결과

- status: PASS
- evidence: `audit/logs/u03_a1_screen_gate_runner_all.json`
- result: Gate Runner ALL PASS
- note: test-only forbidden-pattern warning은 있으나 errors 없음.

## 17. Forbidden Pattern Scan 결과

- status: PASS
- command: `Select-String -Path "src\*.py","app.py","tests\*.py" -Pattern "weekday|WEEKDAY|dt.weekday|date.weekday|next_monday|next_thursday|day_name ==|day_name in|월요일|목요일"`
- result:
  - total matches: 37
  - app.py/src matches: 0
  - tests matches: 37
- interpretation:
  - 운영 코드에는 forbidden close-day inference pattern 없음.
  - test hits는 gate/test catalog와 guard test의 의도된 literal임.

## 18. 남은 리스크

- 실제 운영 데이터 입력 시 projection chart scale과 band 대비가 달라질 수 있음.
- 1366 이하 해상도에서는 Home chart가 더 늦게 보일 가능성이 큼.
- Streamlit 내부 스크롤 구조 때문에 자동 full-page 캡처가 제한됨.
- Excel 페이지 렌더링만으로 outputs/latest 산출물이 갱신될 수 있어, read-only 감리와 리포트 재생성 workflow가 분리되어 있지 않음.
- 최신 Excel 리포트 재생성은 별도 후속 필요.
- R01 Auth Gate 복원은 별도 후속 필요.
- Audit 페이지가 현재 U03-A1 screen audit 로그를 직접 참조하지 않음.

## 19. 다음 권장 단계

- U03-A1 화면 감리 결과가 PASS가 아니므로 최신 Excel 리포트 재생성 전에 visual correction 단계 권장.
- 우선순위:
  1. Home projection chart 본체를 1366x768 첫 화면 안으로 이동.
  2. 좌측 nav rail을 제품형 메뉴로 재정리.
  3. KPI mini chart와 Scenario compact chart의 실제 mark/label 가독성 보강.
  4. Scenario에서 P1/P2/P3 보존 상태와 O1/O2/O3 운영 전략을 현재 mode와 무관하게 확인 가능한 형태로 표시.
  5. 상세 페이지 next action panel과 Audit page current-log status 보강.
  6. Excel 공유 페이지의 read-only 조회와 산출물 생성 동작 분리.

## 20. 변경 범위 확인

- status: FAIL
- evidence:
  - 생성/갱신된 감리 산출물: `audit/u03_a1_screen_audit.md`, `audit/logs/u03_a1_screen_pytest.txt`, `audit/logs/u03_a1_screen_gate_runner_all.json`, `audit/logs/u03_a1_screen_capture_notes.txt`, `audit/screenshots/u03_a1/*.png`
  - 추가 갱신 확인: `outputs/latest/daily_report_sales_20260612_v2.xlsx` at 2026-06-15 17:51:32
- not_changed:
  - `app.py`, `src/`, `tests/`, `config/`, `data/sample/`, `tools/`, `requirements.txt`, `AGENTS.md`, `.streamlit/secrets.toml`, `audit_submit/`, `audit_submit.zip`는 수동 패치하지 않음.
  - `.streamlit/secrets.toml` 내용은 출력하지 않음.
- issue:
  - `outputs/`는 수정 금지 대상이었으나, Excel 공유 페이지 렌더링 과정에서 최신 리포트 파일이 갱신/생성됨.
- recommendation:
  - 산출물 자동 생성이 필요한 화면은 감리 전 read-only flag 또는 별도 mock/export-off 모드로 접근.
