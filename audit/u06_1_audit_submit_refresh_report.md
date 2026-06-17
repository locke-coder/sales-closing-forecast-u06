# U06.1 audit_submit.zip Refresh Report

## 1. 단계 개요

U06.1 단계는 사용자 세부 수정 이후 outdated 상태였던 `audit_submit.zip`을 최신 코드, 테스트, audit 상태 기준으로 재생성하고 제출 가능 여부를 검증하는 단계다.

이번 단계에서는 계산 로직, 테스트 기대값, `outputs` 원본, Excel 산출물을 수정하지 않았다. 허용 범위 안에서 `audit_submit/`, `audit_submit.zip`, U06.1 audit 로그, 본 보고서만 생성 또는 갱신했다.

## 2. U06 CONDITIONAL_PASS 사유 요약

U06 재감리 결과는 `CONDITIONAL_PASS`였으며 조건부 사유는 사용자 세부 수정 이후 기존 `audit_submit.zip`이 재생성되지 않아 최신 `app.py`, UI 관련 `src` 파일, 일부 테스트 변경분을 반영하지 못한 점이었다.

기존 패키지는 민감 파일 제외와 필수 파일 포함 정책은 대체로 만족했으나, 제출본으로는 outdated 상태였다.

## 3. 재생성 전 audit_submit.zip 상태

재생성 전 `audit_submit.zip`은 존재했다.

- pre size: 723077 bytes
- pre sha256: `d57880f46be51c6b535cc83abb85bf3bb49f4ed81919f420211a28be95cc61f9`
- pre mtime_utc: `2026-06-16T07:55:10.975393+00:00`

재생성 후 zip hash와 mtime이 변경되어 최신 패키지로 갱신되었음을 확인했다.

## 4. 테스트 결과

전체 pytest를 실행했다.

- command: `.\.venv\Scripts\python.exe -m pytest -q`
- result: PASS
- evidence: `audit/logs/u06_1_pytest.txt`
- summary: `341 passed in 22.05s`

## 5. Gate Runner 결과

Gate Runner ALL을 실행했다.

- command: `.\.venv\Scripts\python.exe tools\gate_runner.py ALL`
- result: PASS
- evidence: `audit/logs/u06_1_gate_runner_all.json`
- errors: 0
- warnings: test-only forbidden-pattern catalog warnings only

## 6. forbidden pattern scan 결과

지정 패턴으로 `src/*.py`, `app.py`, `tests/*.py`를 스캔했다.

- production hit: 0
- test-only hit: 37
- 판정: PASS
- evidence: `audit/logs/u06_1_forbidden_pattern_scan.txt`

test-only hit는 금지 패턴 검출 자체를 검증하는 catalog/test 문자열이다. production 코드에서 `weekday`, `dt.weekday`, `date.weekday`, `next_monday`, `next_thursday`, `day_name ==`, `day_name in`, `월요일`, `목요일` 기반 마감 판단은 발견되지 않았다.

## 7. audit_submit.zip 재생성 결과

`tools/collect_audit_artifacts.py`로 패키지를 재생성했다.

- `audit_submit/`: 생성 또는 갱신됨
- `audit_submit.zip`: 생성 또는 갱신됨
- `audit_submit/manifest.md`: 생성 또는 갱신됨
- generated audit log: `audit/logs/forbidden_pattern_scan.txt`

수집 스크립트의 기본 대상에는 `audit/` 루트 markdown 보고서가 대부분 포함되지 않아, 필수 포함 조건 충족을 위해 기존 U06 재감리 보고서 `audit/u06_delta_reaudit_after_user_edits.md`와 본 U06.1 보고서를 `audit_submit/audit/`에 추가하고 manifest와 zip을 재구성했다. 원본 U06 보고서 파일은 수정하지 않았다.

## 8. 패키지 포함/제외 파일 검증

zip 내부 파일명 기준으로 확인했다.

- `manifest.md`: included
- `outputs/latest/`: included
- `outputs/latest/daily_report_sales_20260615_v2.xlsx`: included
- `outputs/latest/month_close_forecast_input_template.xlsx`: included
- `app.py`: included
- `src/ui_components.py`: included
- `src/ui_theme.py`: included
- `src/visualization_builder.py`: included
- `tests/test_ui_components.py`: included
- `tests/test_ui_theme.py`: included
- `audit/u06_delta_reaudit_after_user_edits.md`: included
- `audit/u06_1_audit_submit_refresh_report.md`: included
- `outputs/archive_invalid/`: excluded
- `outputs/archive_old_format/`: excluded
- `.streamlit/secrets.toml`: excluded
- `.env`, `*.key`, secret-named files: excluded
- `outputs/saved_actuals.csv`: excluded
- nested `audit_submit.zip`: excluded

Evidence: `audit/logs/u06_1_package_contents.txt`

## 9. manifest 검증

`audit_submit/manifest.md`를 확인했다.

- Included Files section: present
- Excluded Files section: present
- excluded_sensitive_files section: present
- latest Excel listed: true
- `.streamlit/secrets.toml` excluded listed: true
- `outputs/archive_invalid` excluded listed: true
- `outputs/archive_old_format` excluded listed: true
- `outputs/saved_actuals.csv`: package 미포함 상태 확인
- sensitive file contents logged: false
- latest UI/source files listed: true

Evidence: `audit/logs/u06_1_manifest_check.txt`

## 10. 패키지 내부 주요 파일 hash 비교 결과

로컬 파일과 zip 내부 동일 경로 파일의 SHA256을 비교했다.

- `app.py`: match
- `src/ui_components.py`: match
- `src/ui_theme.py`: match
- `src/visualization_builder.py`: match
- `tests/test_app_smoke.py`: match
- `tests/test_u03_ui_static.py`: match
- `tests/test_ui_components.py`: match
- `tests/test_ui_theme.py`: match
- package_outdated: false

Evidence: `audit/logs/u06_1_package_hash_check.txt`

## 11. 패키지 내부 Excel 검증 결과

`audit_submit.zip` 내부 `outputs/latest/daily_report_sales_20260615_v2.xlsx`를 openpyxl로 읽기 전용 검증했다.

- openpyxl load: PASS
- required sheets: present
- ScenarioGrid latest columns: present
- missing ScenarioGrid columns: none
- O1/O2/O3: present
- P1/P2/P3: `context_specific_absent_OVER_TARGET`
- NO_GAP replacement: not detected
- CloseCycle cumulative columns: `optional_backlog_missing`

Evidence: `audit/logs/u06_1_workbook_check.txt`

## 12. outputs 원본 mtime/hash 불변 확인

패키지 재생성 전후로 `outputs` 원본 파일의 mtime/hash를 비교했다.

- `outputs/latest/*.xlsx`: unchanged
- `outputs/latest/*.csv`: unchanged
- `outputs/*.xlsx`: unchanged
- `outputs/*.csv`: unchanged
- `outputs/saved_actuals.csv`: unchanged
- `outputs/archive_invalid`: unchanged
- `outputs/archive_old_format`: unchanged
- output_artifacts_modified: false

Evidence: `audit/logs/u06_1_outputs_mtime_check.txt`

## 13. 민감 파일 제외 검증

민감 파일은 내용 조회 없이 파일명/경로 기준으로만 검증했다.

- `.streamlit/secrets.toml`: zip 미포함
- `.env`: zip 미포함
- `*.key`: zip 미포함
- secret-named files: zip 미포함
- manifest에는 민감 파일 내용이 아니라 제외 경로만 기록됨

## 14. 남은 리스크

- CloseCycle cumulative Excel columns는 optional backlog로 남아 있다.
- P1/P2/P3 workbook evidence는 현재 workbook이 `OVER_TARGET` context이므로 absent가 조건부 허용된다.
- 900px 이하 UI 미세보정은 별도 backlog다.
- R01 Auth Gate 복원은 별도 후속이다.

## 15. 다음 권장 단계

판정은 `CONDITIONAL_PASS`다.

패키지 제출 차단 실패는 없다. `audit_submit.zip`을 GPT 최종 감리 제출본으로 업로드하면 된다.
