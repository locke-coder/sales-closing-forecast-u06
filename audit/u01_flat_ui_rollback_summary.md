# U01-R Control Room Rollback + Flat Pace Check Reapply Summary

## Result

- Result: PASS
- Scope: UI rollback and skin reapply only
- Core calculation logic changed: No
- Excel export logic changed: No
- Secrets read or printed: No

## Rollback Target

- Previous UI detected: Yes
- Detected examples before patch:
  - `Month-End Control Room`
  - `월마감 실적 관제실`
  - `control-room-shell`
  - `command-hero`
  - `Scenario Command Matrix`
  - `Executive Report Card`
  - dark color tokens `#080B0F`, `#0A0F14`, `#111820`, `#4DE3C1`
- Before scan log: `audit/logs/ui_rollback_scan_before.txt`

## Backup

- Backup created: Yes
- Backup path: `audit/ui_rollback_backup/`
- Backup files:
  - `app_20260615_091023.py`
  - `ui_theme_20260615_091023.py`
  - `ui_components_20260615_091023.py`
  - `test_ui_theme_20260615_091023.py`
  - `test_ui_components_20260615_091023.py`
  - `ui_design_notes_20260615_091023.md`
  - `u01_frontend_skin_summary_20260615_091023.md`

## New UI Applied

- App name: 마감 페이스 체크
- English name: Month-End Pace Check
- Support line: Daily Close Review
- Visual tone: bright, flat, work-focused UI
- Background: solid warm gray
- Card style: off-white flat cards with 1px borders
- Shadow policy: no global card shadow; soft emphasis only on mode, focus KPI, emphasis scenario, report, and download cards
- Main runtime classes:
  - `pace-check-shell`
  - `pace-topbar`
  - `pace-brand`
  - `pace-pill`
  - `pace-hero`
  - `pace-hero-main`
  - `pace-mode-card`
  - `kpi-grid`
  - `kpi-card`
  - `status-badge`
  - `scenario-grid`
  - `scenario-card`
  - `report-card`
  - `history-card`
  - `download-card`

## Removed Runtime Terms

- Removed from app/runtime CSS:
  - Control-room shell classes
  - Command hero classes
  - Command matrix/strip wording
  - Executive report wording
  - dark charcoal/navy variables and colors
  - strong global card shadows
  - background gradient usage
- Deprecated wrappers left:
  - `get_control_room_css()` returns `get_pace_check_css()`
  - `render_control_header()` returns `render_pace_header(...)`
- These wrappers are not imported or called by `app.py`.

## Scenario Mapping Check

- P1: `P1_ALL_REMAINING` -> 전체 잔여 보정
- P2: `P2_CLOSE_DAY_FOCUSED` -> 마감일 집중
- P3: `P3_NON_CLOSE_DAY_FOCUSED` -> 비마감일 보정
- O1: `O1_TARGET_HOLD_BUFFER` -> 버퍼 유지
- O2: `O2_STRETCH_TARGET_CAPTURE` -> Stretch 전환
- O3: `O3_QUALITY_GUARD_RELIEF` -> 품질 방어
- ON_TARGET / Neutral / Maintain: 유지/모니터링
- O1/O2/O3 visual emphasis: True
- P1/P2/P3 visual emphasis: False

## Changed Files

- `app.py`
- `src/ui_theme.py`
- `src/ui_components.py`
- `tests/test_ui_theme.py`
- `tests/test_ui_components.py`
- `docs/ui_design_notes.md`
- `audit/u01_flat_ui_rollback_summary.md`
- `audit/logs/pytest_after_u01_flat_rollback.txt`
- `audit/logs/gate_runner_all_after_u01_flat_rollback.json`
- `audit/logs/forbidden_pattern_scan_after_u01_flat_rollback.txt`
- `audit/logs/ui_rollback_scan_before.txt`
- `audit/logs/ui_rollback_scan_after.txt`
- `audit/logs/ui_changed_files_after_rollback.txt`
- `outputs/latest/daily_report_sales_20260610.xlsx` regenerated for verification

## Unchanged Core Logic

- `src/forecast_models.py`: unchanged
- `src/provision_models.py`: unchanged
- `src/overachievement_models.py`: unchanged
- `src/scenario_runner.py`: unchanged
- `src/report_builder.py`: unchanged
- `src/excel_exporter.py`: unchanged
- `src/loader.py`: unchanged
- history/backtest modules: unchanged
- `tools/gate_runner.py`: unchanged
- `tools/manage_outputs.py`: unchanged
- `config/`: unchanged
- `data/sample/`: unchanged

## Test Results

- Pre-patch full pytest: PASS, 267 passed
- Pre-patch gate runner ALL: PASS
- `pytest tests/test_ui_theme.py -q`: PASS, 5 passed
- `pytest tests/test_ui_components.py -q`: PASS, 6 passed
- `pytest tests/test_app_smoke.py -q`: PASS, 40 passed
- Full pytest after patch: PASS, 273 passed
- Gate runner ALL after patch: PASS
- Pytest log: `audit/logs/pytest_after_u01_flat_rollback.txt`
- Gate log: `audit/logs/gate_runner_all_after_u01_flat_rollback.json`

## Scan Results

- Runtime UI rollback scan: PASS
  - `app.py`, `src/ui_theme.py`, `src/ui_components.py`, `docs/ui_design_notes.md`, `README.md` have no retired UI terms from the requested scan.
  - `tests/test_ui_theme.py` contains retired strings only as negative assertion fixtures.
- UI rollback scan log: `audit/logs/ui_rollback_scan_after.txt`
- Forbidden weekday/date-pattern scan:
  - `app.py` and `src/*.py`: no matches
  - tests contain existing audit fixtures only
- Forbidden pattern scan log: `audit/logs/forbidden_pattern_scan_after_u01_flat_rollback.txt`

## Excel Verification

- Regenerated: Yes
- Latest file: `outputs/latest/daily_report_sales_20260610.xlsx`
- `ScenarioGrid` sheet exists: Yes
- Required columns:
  - `target_status`: Yes
  - `target_variance`: Yes
  - `surplus_to_target`: Yes
  - `strategy_type`: Yes
  - `overachievement_strategy`: Yes
- Result: PASS
- Root cause if failed: Not applicable

## Browser Verification

- Local Streamlit URL opened: `http://127.0.0.1:8501/`
- Browser page title: `마감 페이스 체크`
- Retired terms on access screen: No
- Limitation: the app showed the access password screen. The password was not read from secrets or printed, so post-login UI was not visually measured in browser.

## Security Check

- `.streamlit/secrets.toml` read or printed: No
- External font/CDN/image dependency added: No
- External URL CSS dependency added: No
- Sensitive data added: No
- Original input files modified: No
- Archive folders modified: No

## Remaining Risks

- Post-login Streamlit screen was not visually measured because the local app requires an access password.
- Streamlit internal selectors can change between versions, so visual CSS selectors should be rechecked after Streamlit upgrades.
- Git baseline could not be checked from this working folder because it is not recognized as a Git repository.
- Public deployment remains out of scope; do not treat this UI patch as public deployment approval.
