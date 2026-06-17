# U05 audit_submit.zip 재생성 / 최종 패키지 검증 보고서

## 1. 단계 개요
- 단계: U05 audit_submit.zip 재생성 / 최종 패키지 검증
- 작업 일시: 2026-06-16 KST
- 목적: U03/U04 최신 상태와 U04 최신 Excel 산출물이 반영된 감리 제출 패키지를 재생성하고, 제출 가능성을 최종 검증
- AGENTS.md: 저장소 루트 및 기존 audit_submit 내 지침 확인. 핵심 규칙은 `is_close_day` 기준 마감일 판정, 요일 기반 추론 금지, 원본 outputs 불변, 민감정보/시크릿 미노출, 테스트 통과 우선

## 2. U04 accepted conditional pass 요약
- U04는 `ACCEPTED_CONDITIONAL_PASS`로 보고 U05를 진행했다.
- 최신 Excel 파일: `outputs/latest/daily_report_sales_20260615_v2.xlsx`
- U04 핵심 결과: openpyxl load PASS, 필수/고도화 시트 PASS, ScenarioGrid 최신 컬럼 PASS, row_count 9, O1/O2/O3 PASS, NO_GAP 대체 없음, Excel 기본 페이지 read-only PASS, saved_actuals unchanged, full pytest/Gate Runner ALL PASS, production forbidden hit 0
- 조건부 사유: 현재 workbook은 `OVER_TARGET` 컨텍스트라 P1/P2/P3 행이 `context_specific_absent`이며, CloseCycle 누적 컬럼은 Excel optional backlog로 남아 있다.

## 3. 테스트 결과
- full pytest: PASS
- 명령: `.\\.venv\\Scripts\\python.exe -m pytest -q`
- 결과: `336 passed in 25.14s`
- 로그: `audit/logs/u05_pytest.txt`

## 4. Gate Runner 결과
- Gate Runner ALL: PASS
- 명령: `.\\.venv\\Scripts\\python.exe tools\\gate_runner.py ALL`
- 결과: `status=PASS`, `tests_passed=true`, `errors=[]`
- 테스트 전용 forbidden-pattern catalog warning은 기존 검증 문자열로 분리 보고
- 로그: `audit/logs/u05_gate_runner_all.json`

## 5. Forbidden pattern scan 결과
- PowerShell `Select-String` 기준 production hit: 0
- test-only hit: 37
- test-only hit는 `tests/test_gate_audit_catalog.py`, `tests/test_gate_runner.py`, `tests/test_scenario_runner.py`의 금지 패턴 검증 문자열이다.
- 판정: PASS
- 로그: `audit/logs/u05_forbidden_pattern_scan.txt`

## 6. audit_submit.zip 생성 결과
- `tools/collect_audit_artifacts.py` 실행: PASS
- `audit_submit/` 생성/갱신: PASS
- `audit_submit.zip` 생성/갱신: PASS
- `audit_submit/manifest.md` 생성: PASS
- 수집 스크립트의 기본 정책은 `audit/logs`와 `outputs/latest`를 포함하고, `outputs/archive_invalid`, `outputs/archive_old_format`, `.streamlit/secrets.toml`, `.env`, `*.key`, `*secret*`, `*secrets*`를 제외한다.
- U05 필수 조건 충족을 위해 collect 이후 `audit/u04_excel_regeneration_report.md`와 최신 UI 감리 보고서 `audit/u03_a1_7_screen_reaudit.md`를 `audit_submit/audit/`에 보강하고, manifest와 zip을 다시 맞췄다.

## 7. 패키지 포함 파일 요약
- zip internal entry count: 362
- `manifest.md`: 포함
- `outputs/latest/`: 포함
- `outputs/latest/daily_report_sales_20260615_v2.xlsx`: 포함
- `outputs/latest/month_close_forecast_input_template.xlsx`: 포함
- `audit/u04_excel_regeneration_report.md`: 포함
- `audit/u03_a1_7_screen_reaudit.md`: 포함
- U05 pytest/Gate/forbidden 관련 로그: 포함
- 로그: `audit/logs/u05_package_contents.txt`

## 8. 패키지 제외 파일 요약
- `outputs/archive_old_format/`: 미포함
- `outputs/archive_invalid/`: 미포함
- `outputs/saved_actuals.csv`: 미포함
- nested `audit_submit.zip`: 미포함
- `.env`, `*.key`: 미포함
- `*secret*`, `*secrets*` 이름 파일: 미포함

## 9. 민감 파일 제외 검증
- `.streamlit/secrets.toml`: zip 미포함
- `.streamlit/secrets.toml`: manifest `excluded_sensitive_files`에 경로만 기록
- 민감 파일 내용은 읽거나 출력하지 않았고, 패키지/보고서/로그에 복사하지 않았다.

## 10. manifest.md 검증
- Included Files section: PASS
- Excluded Files section: PASS
- excluded_sensitive_files section: PASS
- `outputs/latest` 포함 기록: PASS
- U04 최신 Excel included 기록: PASS
- `audit/u04_excel_regeneration_report.md` included 기록: PASS
- `outputs/archive_invalid` 제외 기록: PASS
- `outputs/archive_old_format` 제외 기록: PASS
- `.streamlit/secrets.toml` 제외 기록: PASS
- `outputs/saved_actuals.csv`: not included
- sensitive file contents logged: false
- 로그: `audit/logs/u05_manifest_check.txt`

## 11. 패키지 내부 Excel 검증
- 검증 대상: `outputs/latest/daily_report_sales_20260615_v2.xlsx`
- 검증 방식: `audit_submit.zip` 내부 entry를 BytesIO로 읽어 openpyxl 검증. repo 임시 추출 없음
- openpyxl load: PASS
- 필수 시트: PASS (`Summary`, `ScenarioGrid`, `DailyRevisedTargets`, `CloseCycle`, `Validation`, `ReportText`)
- 고도화 시트: PASS (`ForecastHistory`, `FinalActuals`, `BacktestSummary`, `ModelWeights`, `ConfidenceBand`, `Insights`)
- ScenarioGrid row_count: 9
- ScenarioGrid 최신 컬럼: PASS
- 누락 ScenarioGrid 컬럼: 없음
- O1/O2/O3: PASS
- P1/P2/P3 status: `context_specific_absent_over_target_workbook`
- NO_GAP replacement detected: false
- CloseCycle cumulative columns: `missing_optional` (`target_cum`, `actual_cum`, `cumulative_achievement_rate`)
- 로그: `audit/logs/u05_workbook_check.txt`

## 12. outputs 원본 mtime/hash 불변 확인
- `outputs/latest/daily_report_sales_20260615_v2.xlsx` mtime/hash unchanged: PASS
- `outputs/latest` 전체 파일 mtime/hash unchanged: PASS
- `outputs/saved_actuals.csv` mtime/hash unchanged: PASS
- `outputs/archive_old_format` unchanged: PASS
- `outputs/archive_invalid` unchanged: PASS
- output artifacts modified: false
- 로그: `audit/logs/u05_outputs_mtime_check.txt`

## 13. U04 조건부 사유 처리
- P1/P2/P3: 최신 workbook이 `OVER_TARGET` 컨텍스트이므로 absent를 `context_specific_absent`로 기록했고 FAIL로 처리하지 않았다.
- CloseCycle cumulative Excel columns: optional backlog로 기록했고 U05 제출 차단 사유로 처리하지 않았다.
- 계산 로직을 강제로 바꾸거나 OVER_TARGET workbook에 P계열 row를 삽입하지 않았다.

## 14. 코드/원본 파일 불변 확인
- 수정하지 않음: `app.py`, `src/`, `tests/`, `config/`, `tools/`, `data/sample/`, `requirements.txt`, `README.md`, `AGENTS.md`, `.streamlit/secrets.toml`
- 재생성하지 않음: `outputs/latest` Excel 파일
- 클릭/실행하지 않음: Excel 생성/재생성 버튼, 완료월 실제 실적 저장 버튼, `manage_outputs.py organize`
- 원본 outputs는 mtime/hash 기준 unchanged

## 15. 남은 리스크
- CloseCycle cumulative Excel columns는 optional backlog다.
- P1/P2/P3 workbook evidence는 현재 `OVER_TARGET` 컨텍스트상 absent다.
- U05 보고서 자체는 collect 이후 작성되어 zip 필수 포함 대상으로 처리하지 않았다.
- U03 900px 이하 UI 미세보정은 백로그다.
- R01 Auth Gate 복원은 별도 후속이다.

## 16. 판정
- result: `CONDITIONAL_PASS`
- 근거: full pytest PASS, Gate Runner ALL PASS, production forbidden hit 0, 패키지 생성 PASS, 필수 포함/제외 PASS, manifest PASS, 패키지 내부 Excel PASS, outputs 원본 unchanged
- 조건부 사유: CloseCycle cumulative Excel columns optional missing, U05 보고서 자체 zip 미포함

## 17. 다음 권장 단계
- `audit_submit.zip` 업로드 후 GPT 최종 감리를 진행한다.
