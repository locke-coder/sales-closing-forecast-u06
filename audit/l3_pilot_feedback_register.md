# L3 Pilot Feedback Register

| id | date | reporter | severity | area | finding | evidence | action | owner | due_date | status | l4_blocker |
|---|---|---|---|---|---|---|---|---|---|---|---|
| U06.1-B001 | 2026-06-17 | Codex | S2 | Excel / CloseCycle | CloseCycle Excel cumulative columns 반영 확인 및 필요 시 보완 | tests/test_excel_exporter.py, outputs/latest/daily_report_sales_20260610_v2.xlsx | excel_exporter CloseCycle 시트에 cumulative target/actual/gap/rate columns 반영 여부 확인, 테스트 추가, 최신 Excel 재생성 | LOCKE | 2026-06-17 | CLOSED | YES |
| U06.1-B002 | 2026-06-17 | Codex | S2 | Excel / Latest outputs | 최신 Excel 리포트 재생성 필요 | outputs/latest/daily_report_sales_20260610_v2.xlsx | outputs/latest 산출물을 최신 코드 기준으로 재생성하고 필수 컬럼 검증 | LOCKE | 2026-06-17 | CLOSED | YES |
| U06.1-B003 | 2026-06-17 | Codex | S3 | Release traceability | Git 기준버전 미확보 | git status unavailable: not a git repository; release_registry.md and ZIP SHA256 used | 가능하면 Git commit hash 확보, 불가 시 ZIP SHA256과 release registry로 대체 | LOCKE | 2026-06-24 | OPEN | NO |
| U06.1-B004 | 2026-06-17 | Codex | S3 | UI evidence | 실제 Streamlit 화면 실측 캡처 보관 필요 | audit/screenshots exists, U06.1-specific screen set not confirmed in this step | KPI, Scenario Grid, O1/O2/O3, Backtest, Excel Download 화면 캡처 보관 | LOCKE | 2026-06-24 | OPEN | NO |
