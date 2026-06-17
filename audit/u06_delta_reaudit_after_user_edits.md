# U06 사용자 세부 수정 후 변경분 재감리

## 1. 재감리 개요
- 대상: 사용자 세부 수정 후 현재 앱, 최신 outputs/latest workbook, 기존 audit_submit.zip
- 수행 일시: 2026-06-16 KST
- 원칙: 코드/테스트/산출물/패키지 수정 없이 감리 로그와 스크린샷, 본 보고서만 작성
- 최종 판정: **CONDITIONAL_PASS**
- 조건부 사유: 전체 테스트, Gate, forbidden production scan, read-only side-effect, 주요 화면, 최신 workbook은 PASS이나, `audit_submit.zip` 생성 이후 `app.py`, `src`, `tests` 변경이 있어 패키지는 현재 유효하되 outdated 상태임

## 2. 변경 파일 목록
Git 저장소가 아니어서 `git status`, `git diff --name-only`, `git rev-parse HEAD`는 repo=false로 기록했다. 최근 modified time 기준 변경 의심 파일은 `audit/logs/u06_changed_files.txt`에 기록했다.

주요 변경 의심 범위:
- UI 변경: `app.py`, `src/ui_components.py`, `src/ui_theme.py`, `src/visualization_builder.py`
- 보고/UI 텍스트 변경: `src/report_builder.py`
- 테스트 변경: `tests/test_app_smoke.py`, `tests/test_u03_ui_static.py`, `tests/test_ui_components.py`, `tests/test_ui_theme.py`, `tests/test_report_builder.py`, `tests/test_scenario_visual_logic.py`
- Excel 산출물: `outputs/latest/daily_report_sales_20260615_v2.xlsx`는 기존 U04 최신본으로 확인됨
- 패키징: `audit_submit.zip`, `audit_submit/manifest.md`는 2026-06-16 16:55 기준 생성본이며 이후 코드 변경으로 outdated

## 3. 변경 범위 분류
- 계산 변경: `src/forecast_models.py`, `src/provision_models.py`, `src/scenario_runner.py`, `src/overachievement_strategy.py` 변경 의심 없음
- Excel export 변경: `src/excel_exporter.py` 변경 의심 없음
- UI/UX 변경: 있음
- 테스트 변경: 있음
- outputs 원본: read-only 화면 순회 중 변경 없음
- secrets: `.streamlit/secrets.toml` 내용 미출력, 패키지 미포함

## 4. pytest 결과
- 결과: PASS
- 요약: 341 passed in 31.99s
- 로그: `audit/logs/u06_pytest.txt`

## 5. Gate Runner 결과
- 결과: PASS
- tests_passed: True
- forbidden_patterns_found: 0
- test_only_patterns_found: 47
- 로그: `audit/logs/u06_gate_runner_all.json`

## 6. forbidden pattern scan 결과
- production hit: 0
- test-only catalog/guard hit: 37
- 판정: PASS. production 영역 `app.py`, `src/*.py` 금지 패턴 없음. 테스트 영역의 카탈로그/가드 문자열은 허용 가능한 test-only hit로 분리 기록.
- 로그: `audit/logs/u06_forbidden_pattern_scan.txt`

## 7. read-only side-effect 결과
- saved_actuals mtime/hash unchanged: True
- outputs/latest mtime/hash unchanged: True
- all outputs mtime/hash unchanged: True
- changed artifact count: 0
- 판정: PASS. `audit_readonly=1` 화면 순회 및 추가 DOM 확인 후 outputs 대상 파일 변경 없음.
- 로그: `audit/logs/u06_outputs_mtime_check.txt`

## 8. 화면 캡처 감리 결과
필수 캡처 파일:
- `audit/screenshots/u06/home_1366.png`
- `audit/screenshots/u06/home_1440.png`
- `audit/screenshots/u06/kpi_forecast_1366.png`
- `audit/screenshots/u06/scenarios_1366.png`
- `audit/screenshots/u06/report_1366.png`
- `audit/screenshots/u06/history_1366.png`
- `audit/screenshots/u06/excel_1366.png`
- `audit/screenshots/u06/audit_1366.png`

화면 판정:
- Home 1366/1440: PASS. 상단 잘림 없음, chart 카드 내 안착, 확정 실적선/향후 예측선/목표선 시각 구분 유지
- KPI · 예측: PASS. KPI 카드 overflow 없음, F1/F2/F3 텍스트 및 비어 있지 않은 chart/canvas 요소 확인, CloseCycle/다음 마감 정보 표시
- 시나리오: PASS. 현재 관리 대상/선택 시나리오 흐름 유지, 동일 도착점/운영기준 비교 안내 유지
- 보고 메모: PASS. 판단 메모와 복사용 보고문 차이 안내 유지
- 예측 이력: PASS. 활용 목적/Backtest 설명 유지, 저장 버튼 read-only 비활성 안내 확인
- Excel 공유: PASS. read-only 안내 유지, 생성/재생성은 명시 버튼 뒤에 있음
- 검증 · 운영관리: PASS. Auth Gate가 복원 완료처럼 표시되지 않음
- 네비게이션: PASS. 버튼 클릭 시 tabsBefore=1, tabsAfter=1, `page=forecast` same-window 이동 확인
- 로그: `audit/logs/u06_navigation_check.txt`

## 9. Excel workbook 현재 상태
- latest workbook: `C:\Users\Owner\Documents\월 마감 실적 추정 TOOL\sales-closing-forecast\outputs\latest\daily_report_sales_20260615_v2.xlsx`
- openpyxl load: True
- required sheets present: True
- ScenarioGrid latest columns present: True
- O1/O2/O3 present: True
- P1/P2/P3 status: context_specific_absent (`OVER_TARGET` context)
- NO_GAP replacement detected: False
- CloseCycle cumulative columns: optional_backlog_missing
- 판정: PASS, 단 CloseCycle cumulative columns는 optional backlog로 기록
- 로그: `audit/logs/u06_excel_workbook_check.txt`

## 10. audit_submit.zip 현재 상태
- exists: True
- manifest included: True
- outputs/latest included: True
- latest Excel included: True
- archive_invalid included: False
- archive_old_format included: False
- secrets.toml included: False
- .env/key/secret included: False
- saved_actuals.csv included: False
- package outdated due to changes: True
- changed after zip: app.py, src\ui_components.py, src\ui_theme.py, src\visualization_builder.py, tests\test_app_smoke.py, tests\test_u03_ui_static.py, tests\test_ui_components.py, tests\test_ui_theme.py
- 판정: PASS_OUTDATED. 민감/금지 파일 포함은 없으나, zip 이후 코드/테스트 변경이 있어 다음 단계 재생성 필요.
- 로그: `audit/logs/u06_package_current_state.txt`

## 11. 남은 리스크
- `audit_submit.zip`은 현재 검증상 민감 파일 누락/필수 파일 포함 조건은 만족하지만, 사용자 수정 이후 재생성되지 않아 제출 패키지로는 최신 상태가 아님
- CloseCycle 누적 컬럼은 최신 workbook에 없으며 optional backlog로 유지
- 900px 이하 모바일/협소 화면은 이번 U06 필수 캡처 범위 밖이므로 기존 backlog 성격으로 유지
- Git 저장소가 아니라 diff 기반 정밀 변경 추적은 불가했고, modified time 기반으로 변경 의심 파일을 분류함

## 12. 다음 권장 단계
1. U06 보고 승인 후 `audit_submit.zip` 재생성 단계 수행
2. 재생성 후 민감 파일 제외, 최신 Excel 포함, manifest 최신화 여부만 재검증
3. L4 정식 운영 전 900px 이하 UI와 CloseCycle cumulative Excel 컬럼 backlog 처리 여부 결정
