# U04 최신 Excel 리포트 명시적 재생성/검증 보고서

## 1. 단계 개요
- 단계: U04 최신 Excel 리포트 명시적 재생성 / 검증
- 작업 일시: 2026-06-16 KST
- 목적: 최신 코드 기준으로 `outputs/latest`의 Excel 리포트를 명시적으로 재생성하고, 재생성된 최신 파일이 현재 기능 수준을 반영하는지 검증
- AGENTS.md: 저장소 내부 `AGENTS.md` 확인. 핵심 규칙은 `is_close_day` 기준 마감일 판정, 원본 입력 파일 불변, 민감정보/시크릿 미노출, 테스트 통과 우선

## 2. U03-A1.7 Accepted Conditional Pass 요약
- U03 UI 단계는 `ACCEPTED_CONDITIONAL_PASS`로 종료된 것으로 간주
- 핵심 결과: full pytest 323 passed, Gate Runner ALL PASS, forbidden production hit 0, read-only outputs unchanged, 주요 UI 가시성 PASS
- 남은 백로그: 900px 이하 미세보정, `src/ui_navigation.py` unused “네비게이션 접기” 문자열

## 3. 재생성 전 outputs/latest 상태
- 기준 로그: `audit/logs/u04_excel_before_outputs_latest.txt`
- 최신 daily report 후보: `daily_report_sales_20260615_v2.xlsx`
- 재생성 전 상태: size 19,432 bytes, mtime 2026-06-16 09:57:19.1906999 +09:00, SHA256 `1F893B2453A6AB004AB77FE9CA2D4DFAA731F5B136F1584664FF26EADE4163C7`
- `outputs/saved_actuals.csv`: size 358 bytes, mtime 2026-06-16 11:41:02.9929392 +09:00, SHA256 unchanged 기준 확보

## 4. Excel Read-only 재검증 결과
- 로그: `audit/logs/u04_excel_readonly_mtime_check.txt`
- Excel detail default render: `outputs/latest` 전후 동일
- `saved_actuals.csv`: 전후 동일
- export 호출은 버튼 조건 뒤에 있음. 기본 렌더에서는 export 함수가 호출되지 않도록 대역 함수로 확인
- 결과: PASS

## 5. 명시적 재생성 방식
- 방식: `one_off_export_call`
- 사용 함수: Streamlit 버튼과 동일한 `build_excel_report_bytes(...)`
- 입력: 현재 앱 컨텍스트 기준 샘플 데이터. 현재 컨텍스트는 저장된 실적 기본값 적용 후 `sales`, as_of_date `2026-06-15`
- 금지사항 준수: 코드/설정/테스트/샘플 수정 없음, `manage_outputs.py organize` 미실행, `collect_audit_artifacts.py` 미실행, `audit_submit.zip` 미재생성, saved actuals 저장 버튼 미사용

## 6. 재생성 후 outputs/latest 상태
- 기준 로그: `audit/logs/u04_excel_after_outputs_latest.txt`
- 갱신 파일: `outputs/latest/daily_report_sales_20260615_v2.xlsx`
- 재생성 후 상태: size 19,432 bytes, mtime 2026-06-16 15:32:46.7453638 +09:00, SHA256 `C76D59F3819E3C40A1461EEADDB532748B1A8A59FDE8E5DF15B8B7479C44D572`
- `saved_actuals.csv`: size/mtime/SHA256 unchanged

## 7. Excel openpyxl 열림 검증
- 로그: `audit/logs/u04_excel_schema_check.txt`
- 검사 파일: `outputs/latest/daily_report_sales_20260615_v2.xlsx`
- `openpyxl.load_workbook`: PASS
- workbook sheet 목록 확인: PASS

## 8. 필수 시트 검증 결과
- 필수 시트 존재: PASS
- 확인 시트: `Summary`, `ScenarioGrid`, `DailyRevisedTargets`, `CloseCycle`, `Validation`, `ReportText`
- 고도화 시트 존재: `ForecastHistory`, `FinalActuals`, `BacktestSummary`, `ModelWeights`, `ConfidenceBand`, `Insights`
- 일부 고도화 시트는 데이터 부족 메시지 중심으로 채워짐: CONDITIONAL note

## 9. ScenarioGrid 최신 컬럼 검증 결과
- ScenarioGrid 존재: PASS
- row 수: 9
- 최신 필수 컬럼 모두 존재: PASS
- 누락 컬럼: 없음
- 확인 컬럼: `target_status`, `target_variance`, `surplus_to_target`, `strategy_type`, `overachievement_strategy`, `stretch_uplift`, `revised_monthly_target`, `remaining_surplus_buffer`, `minimum_remaining_to_hit_target`, `relief_amount`, `recommended_action`
- 최신 컬럼 값 비어 있지 않음: PASS

## 10. ScenarioGrid 전략 row 검증 결과
- 현재 재생성 파일 target_status: `OVER_TARGET` only
- O1/O2/O3: PASS
- 확인 전략: `O1_TARGET_HOLD_BUFFER`, `O2_STRETCH_TARGET_CAPTURE`, `O3_QUALITY_GUARD_RELIEF`
- NO_GAP 대체 감지: 없음
- P1/P2/P3: 최신 재생성 파일에는 미포함
- 보충 확인: raw sample을 저장 없이 인메모리 계산하면 `UNDER_TARGET` 9행과 `P1_ALL_REMAINING`, `P2_CLOSE_DAY_FOCUSED`, `P3_NON_CLOSE_DAY_FOCUSED`가 생성됨. 따라서 P계열 모델 경로 삭제가 아니라 현재 앱 컨텍스트가 over-target인 데 따른 산출물 차이로 분리 판단

## 11. CloseCycle 누적 달성 컬럼 반영 여부
- CloseCycle 시트 존재 및 데이터 존재: PASS
- 현재 CloseCycle 컬럼: `cycle_id`, `cycle_start_date`, `cycle_end_date`, `is_completed`, `target_sum`, `actual_sum`, `achievement_rate`, `row_count`, `close_type`
- U03 UI 누적 달성 optional 컬럼 `target_cum`, `actual_cum`, `cumulative_achievement_rate`: Excel에는 아직 미반영
- 판정: missing_optional

## 12. 템플릿 파일 검증 결과
- 파일: `outputs/latest/month_close_forecast_input_template.xlsx`
- `openpyxl.load_workbook`: PASS
- 필수 헤더: PASS
- 확인 헤더: `date`, `day_name`, `business_day_no`, `is_close_day`, `close_type`, `sales_target_daily`, `recognized_target_daily`, `sales_actual_cum`, `recognized_actual_cum`, `memo`

## 13. Excel 공유 페이지 확인
- URL: `http://127.0.0.1:8501/?page=excel&audit_readonly=1`
- 확인 결과: 최신 리포트 상태 표시, `outputs/latest` 안내 표시, `archive_invalid`/`archive_old_format` 제외 안내 표시, read-only 안내 표시, 재생성 버튼 disabled, 기존 다운로드 UI 표시, next action panel 표시
- 캡처: `audit/screenshots/u04_excel/excel_after_regeneration_1366.png`

## 14. 테스트 결과
- 사전 full pytest: PASS, 323 passed
- 사후 full pytest: PASS, 323 passed
- 로그: `audit/logs/u04_excel_pytest_before.txt`, `audit/logs/u04_excel_pytest_after.txt`

## 15. Gate Runner 결과
- 사전 Gate Runner ALL: PASS
- 사후 Gate Runner ALL: PASS
- 로그: `audit/logs/u04_excel_gate_runner_all_before.json`, `audit/logs/u04_excel_gate_runner_all_after.json`

## 16. Forbidden Pattern Scan 결과
- 로그: `audit/logs/u04_excel_forbidden_pattern_scan.txt`
- production hit count: 0
- test-only hit count: 37
- test-only hit는 기존 gate catalog/scan 검증 문자열로 분리 보고

## 17. 코드 미수정 확인
- 로그: `audit/logs/u04_excel_changed_files.txt`
- 금지 영역 content diff: `NO_GUARDED_FILE_CONTENT_CHANGES`
- 수정 없음: `app.py`, `src/`, `tests/`, `config/`, `tools/`, `data/sample/`, `requirements.txt`, `README.md`, `AGENTS.md`, `outputs/archive_old_format/`, `outputs/archive_invalid/`, `audit_submit/`, `audit_submit.zip`, `outputs/saved_actuals.csv`
- `.streamlit/secrets.toml`: 수정하지 않았고, 감사 보고서에 실제 내용은 포함하지 않음

## 18. 판정
- result: `CONDITIONAL_PASS`
- 근거: 재생성, openpyxl 열림, 필수 시트, ScenarioGrid 최신 컬럼, O1/O2/O3, read-only, 테스트/Gate는 PASS
- 조건부 사유: 현재 최신 재생성 파일은 over-target 컨텍스트라 P1/P2/P3 행이 파일 내에는 없으며, CloseCycle 누적 달성 UI optional 컬럼은 Excel에 아직 미반영

## 19. 남은 리스크
- 실제 운영 데이터 적용 시 Excel 스케일/값 변동 가능성
- history/final actuals 데이터 부족 시 Backtest 고도화 시트 일부가 메시지 중심으로 남을 수 있음
- U03 900px 이하 UI 미세보정은 백로그
- `audit_submit.zip` 재생성은 별도 후속
- R01 Auth Gate 복원은 별도 후속
- 현재 app context가 saved_actuals 기본값 적용 후 over-target이므로, 최신 파일 하나만 보면 P계열 전략 행은 나타나지 않음

## 20. 다음 권장 단계
- U05 `audit_submit.zip` 재생성 / 최종 감리
