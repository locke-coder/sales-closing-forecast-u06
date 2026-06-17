# U06.2 Upload Mismatch Resolution Report

## 1. 목적

GPT 감리보고서 `final_audit_current_upload_report.md`에서 지적된 문제를 확인하고, 최종 제출용 zip 선택 오류를 방지하기 위한 해결 조치를 기록한다.

## 2. 감리보고서 지적사항

감리보고서 기준 현재 업로드 ZIP은 다음 상태였다.

- uploaded ZIP SHA256: `d57880f46be51c6b535cc83abb85bf3bb49f4ed81919f420211a28be95cc61f9`
- 해당 ZIP은 U06.1 최신 재생성 패키지가 아니라 이전 패키지로 판정됨
- `audit/u06_delta_reaudit_after_user_edits.md`, `audit/u06_1_audit_submit_refresh_report.md`, `audit/logs/u06_1_*`가 ZIP 내부에 없다고 지적됨

즉, 기능/보안/Excel 검증 실패가 아니라 업로드된 파일이 최신 U06.1 패키지와 다른 문제다.

## 3. 현재 로컬 최신 패키지 확인

현재 저장소의 `audit_submit.zip`을 재확인했다.

- path: `sales-closing-forecast/audit_submit.zip`
- size: `751348`
- SHA256: `68a8c1da76da8c19e4a9faa974bedc9ee64bc5d1e35af77a8c08534249759191`
- `audit/u06_delta_reaudit_after_user_edits.md`: included
- `audit/u06_1_audit_submit_refresh_report.md`: included
- `audit/logs/u06_1_*`: included
- `outputs/latest/daily_report_sales_20260615_v2.xlsx`: included
- `.streamlit/secrets.toml`: excluded
- `outputs/saved_actuals.csv`: excluded
- `outputs/archive_invalid/`: excluded
- `outputs/archive_old_format/`: excluded
- nested `audit_submit.zip`: excluded

## 4. 해결 조치

업로드 대상 파일을 명확히 하기 위해 현재 최신 `audit_submit.zip`과 동일한 복사본을 생성했다.

- upload-ready path: `sales-closing-forecast/audit_submit_U06_1_latest_UPLOAD_THIS.zip`
- SHA256: `68a8c1da76da8c19e4a9faa974bedc9ee64bc5d1e35af77a8c08534249759191`
- original/latest hash match: true

다운로드 폴더 `D:\locke\Backup\다운로드`에 직접 복사하려 했으나, 현재 세션에서는 해당 폴더 쓰기 권한이 승인되지 않았다. 따라서 작업공간 내부에 업로드용 복사본을 생성했다.

## 5. 판정

문제 원인은 outdated ZIP 업로드다. 현재 작업공간에는 U06.1 최신 패키지가 존재하며, 업로드용 복사본도 동일 hash로 준비되었다.

최종 제출 시 `audit_submit_U06_1_latest_UPLOAD_THIS.zip` 또는 동일 SHA의 `audit_submit.zip`을 업로드하면 GPT 감리보고서의 mismatch 지적은 해소된다.

## 6. 남은 조건부 항목

- CloseCycle cumulative Excel columns는 optional backlog다.
- P1/P2/P3 workbook evidence는 현재 workbook의 `OVER_TARGET` context상 absent로 조건부 허용된다.
