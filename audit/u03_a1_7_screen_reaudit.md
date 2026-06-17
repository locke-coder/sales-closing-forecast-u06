# U03-A1.7 Screen Re-audit / No-change Review

## 1. 재감리 개요

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1_7/`, `audit/logs/u03_a1_7_capture_notes.txt`
- issues: 900px 화면은 사용 가능하나 일부 카드/차트 밀도가 타이트하다. 화면에는 보이지 않지만 `src/ui_navigation.py`에 과거 collapse helper 문자열이 남아 있다.
- recommendation: 기능 패치 없이 U03-A1.7은 승인 가능하다. 후속 UI 정리 단계에서 unused navigation helper 제거 여부를 별도로 판단한다.

## 2. 실행 환경

- status: PASS
- evidence: local URL `http://127.0.0.1:8501/?page=home&audit_readonly=1`; Streamlit process started on port 8501.
- issues: Browser plugin full-page capture does not include Streamlit internal scroll containers, so KPI/History는 실제 브라우저 캡처를 세로 결합한 감사용 캡처로 저장했다.
- recommendation: 내부 스크롤 컨테이너가 있는 Streamlit 화면은 viewport별 캡처 또는 stitched evidence 방식을 유지한다.

## 3. 테스트 결과

- status: PASS
- evidence: `audit/logs/u03_a1_7_pytest.txt`
- issues: 없음.
- recommendation: 현 상태 유지.

결과: `323 passed in 20.99s`, exit_code=0.

## 4. Gate Runner 결과

- status: PASS
- evidence: `audit/logs/u03_a1_7_gate_runner_all.json`
- issues: test-only forbidden-pattern warning은 기존 catalog/gate 테스트 문자열이다.
- recommendation: 현 상태 유지.

결과: `status: PASS`, exit_code=0.

## 5. Forbidden Pattern Scan 결과

- status: PASS
- evidence: `audit/logs/u03_a1_7_forbidden_pattern_scan.txt`
- issues: production hit 0, test-only hit 37.
- recommendation: test-only catalog 문자열은 유지 가능. production source에는 요일 기반 마감일 판정 금지 패턴을 추가하지 않는다.

## 6. Outputs mtime/hash 전후 비교

- status: PASS
- evidence: `audit/logs/u03_a1_7_output_mtime_check.txt`
- issues: 없음.
- recommendation: read-only audit mode 유지.

요약:
- before_count: 14
- after_count: 14
- diff_count: 0
- saved_actuals_unchanged: true
- outputs_latest_unchanged: true
- all_scoped_outputs_unchanged: true
- final_count: 14
- final_diff_count: 0
- final_saved_actuals_unchanged: true
- final_outputs_latest_unchanged: true
- final_all_scoped_outputs_unchanged: true

## 7. 캡처 방식

- status: PASS
- evidence: `audit/logs/u03_a1_7_capture_notes.txt`
- issues: Streamlit 내부 스크롤 때문에 Browser `fullPage`만으로는 일부 하단 영역이 누락된다.
- recommendation: Home은 지정 viewport 원본 캡처, KPI/History는 실제 브라우저 캡처를 세로 결합한 감사용 캡처로 관리한다.

## 8. 캡처 파일 목록

- status: PASS
- evidence: `audit/screenshots/u03_a1_7/`
- issues: 없음.
- recommendation: audit 제출 시 아래 파일을 포함한다.

파일:
- `audit/screenshots/u03_a1_7/home_1366.png`
- `audit/screenshots/u03_a1_7/home_1440.png`
- `audit/screenshots/u03_a1_7/home_1180.png`
- `audit/screenshots/u03_a1_7/home_900.png`
- `audit/screenshots/u03_a1_7/kpi_forecast_1366.png`
- `audit/screenshots/u03_a1_7/scenarios_1366.png`
- `audit/screenshots/u03_a1_7/report_1366.png`
- `audit/screenshots/u03_a1_7/history_1366.png`
- `audit/screenshots/u03_a1_7/excel_1366.png`
- `audit/screenshots/u03_a1_7/audit_1366.png`

## 9. 상단 safe area 재감리 결과

- status: PASS
- evidence: Home 1366/1440/1180/900 screenshots, page screenshots.
- issues: 없음. page title, status chip, sidebar nav가 Streamlit toolbar와 겹치지 않는다.
- recommendation: 현 spacing 유지.

## 10. 네비게이션 토글 제거 / same-window 재감리 결과

- status: CONDITIONAL_PASS
- evidence: `audit/logs/u03_a1_7_navigation_check.txt`
- issues: 화면에는 "네비게이션 접기"가 없고 page count는 1로 유지된다. 단, `src/ui_navigation.py`에 unused collapse helper 문자열이 남아 있다.
- recommendation: 이번 단계에서는 수정 금지 원칙에 따라 기록만 한다. 후속 cleanup 단계에서 unused helper 제거 여부를 검토한다.

동작 결과:
- Home -> KPI -> Scenario -> Report -> History -> Excel -> Audit 모두 same tab.
- `target="_blank"` / `window.open` production hit: 0.
- visible nav collapse text: false.

## 11. 행간 / overflow 재감리 결과

- status: CONDITIONAL_PASS
- evidence: screenshots, `audit/logs/u03_a1_7_capture_notes.txt`
- issues: 1366/1440/1180은 안정적이다. 900px Home은 사용 가능하나 카드/차트 밀도가 타이트하다.
- recommendation: desktop 운영 기준으로 승인 가능. 900px 이하 세부 미세보정은 후속 UI polish로 분리한다.

## 12. KPI · 예측 페이지 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_7/kpi_forecast_1366.png`
- issues: 없음. KPI 카드 폰트 위계와 값 크기는 화면 밀도 안에 들어온다.
- recommendation: 현 상태 유지.

## 13. F1/F2/F3 mini chart 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_7/kpi_forecast_1366.png`, `audit/logs/u03_a1_7_chart_logic_reaudit.txt`
- issues: 없음. F1/F2/F3 3개 모델 row와 목표선, 대표 marker가 표시된다.
- recommendation: chart scale은 실데이터 편차가 클 때만 후속 조정한다.

## 14. CloseCycle 누적 달성 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_7/kpi_forecast_1366.png`, `audit/logs/u03_a1_7_chart_logic_reaudit.txt`
- issues: Forecast page의 CloseCycle 표는 마감차수 목표/실적/달성률 중심이고, 누적 목표/실적 chart는 Scenario visual tab의 "마감차수 흐름"에서 확인된다.
- recommendation: 화면 IA상 Forecast page와 Scenario tab에 나뉘어 보이는 구조를 유지하되, 후속 단계에서 Forecast page에도 누적 컬럼 노출을 더 직접화할 수 있다.

## 15. Scenario 전략 표 / compact graph / fallback 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_7/scenarios_1366.png`
- issues: 없음. P1/P2/P3, O1/O2/O3, ON_TARGET / Neutral이 모두 보이며, O1/O2/O3 현재 관리 대상 강조와 동일값 fallback 설명이 보인다.
- recommendation: 동일 월말 도착점일 때 table/fallback 중심 표시를 유지한다.

## 16. 전략별 월말 도착점 로직 재감리 결과

- status: PASS
- evidence: `audit/logs/u03_a1_7_chart_logic_reaudit.txt`, `audit/logs/u03_a1_6_chart_logic_check.txt`
- issues: 없음.
- recommendation: 계산 로직 수정 없이 유지.

판정:
- identical_values_classification: TRUE_IDENTICAL_BY_DESIGN
- fallback_used: true
- needs_logic_review: false

## 17. Report / History / Excel / Audit 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_7/report_1366.png`, `history_1366.png`, `excel_1366.png`, `audit_1366.png`
- issues: 없음.
- recommendation: 현 IA 유지.

세부:
- Report: 판단 메모와 복사용 보고문 구분 확인.
- History: 목적, 완료월 비교, Backtest Summary, ModelWeights, ConfidenceBand, Insights 확인.
- Excel: read-only 안내와 outputs/latest 상태 확인. 생성/재생성/다운로드 버튼은 클릭하지 않음.
- Audit: read-only mode, pytest/Gate/forbidden scan 상태, Auth Gate/Public 배포 주의 확인.

## 18. 디자인 품질 판정

- status: CONDITIONAL_PASS
- evidence: screenshots
- issues: warm gray, off-white cards, muted teal accent, chart-first dashboard density는 유지된다. 900px 이하에서는 일부 화면 밀도가 타이트하다.
- recommendation: desktop 운영 화면으로 승인 가능. 모바일/900px 이하 polish는 별도 후속으로 분리한다.

## 19. 남은 리스크

- status: CONDITIONAL_PASS
- evidence: `audit/logs/u03_a1_7_navigation_check.txt`, screenshots
- issues:
  - 실제 운영 데이터 입력 시 chart scale 변동 가능성.
  - 900px 이하 해상도는 추가 미세보정 가능성.
  - 전략값 동일성이 TRUE_IDENTICAL_BY_DESIGN이면 chart보다 table/fallback 중심 유지 필요.
  - 최신 Excel 리포트 재생성은 별도 후속.
  - R01 Auth Gate 복원은 별도 후속.
  - 화면 미노출 상태이나 `src/ui_navigation.py`에 unused collapse helper 문자열이 남아 있음.
- recommendation: 이번 U03-A1.7은 무수정 재감리로 종료하고, 후속 작업에서 Excel 재생성과 R01/Auth Gate를 분리 진행한다.

## 20. 다음 권장 단계

- status: PASS
- evidence: this report
- issues: 없음.
- recommendation: 최신 Excel 리포트 명시적 재생성은 별도 단계에서 사용자 승인 후 실행한다.

## Not Changed

- status: PASS
- evidence: 작업 로그 및 outputs mtime/hash 비교.
- issues: `.git` repository가 없어 git status 기반 검증은 수행할 수 없었다.
- recommendation: 파일 변경 검증이 필요하면 후속으로 별도 manifest/hash를 생성한다.

수정하지 않은 영역:
- `app.py`
- `src/`
- `tests/`
- `config/`
- `data/sample/`
- `outputs/`
- `tools/`
- `requirements.txt`
- `AGENTS.md`
- `README.md`
- `.streamlit/secrets.toml`
- `audit_submit/`
- `audit_submit.zip`

생성/갱신한 허용 산출물:
- `audit/u03_a1_7_screen_reaudit.md`
- `audit/logs/u03_a1_7_pytest.txt`
- `audit/logs/u03_a1_7_gate_runner_all.json`
- `audit/logs/u03_a1_7_forbidden_pattern_scan.txt`
- `audit/logs/u03_a1_7_output_mtime_check.txt`
- `audit/logs/u03_a1_7_navigation_check.txt`
- `audit/logs/u03_a1_7_capture_notes.txt`
- `audit/logs/u03_a1_7_chart_logic_reaudit.txt`
- `audit/screenshots/u03_a1_7/*.png`
