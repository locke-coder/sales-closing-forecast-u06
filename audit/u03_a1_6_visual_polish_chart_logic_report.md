# U03-A1.6 Visual Polish + Chart Logic Verification

## 1. Patch Overview

- Result: SELF_PATCHED_PASS
- Scope: Streamlit UI polish, chart source builders, static/visual logic tests, audit artifacts.
- Not in scope: forecast/provision/overachievement/scenario/report/excel calculation logic.
- A self-patch was applied during screenshot verification: the strategy fallback table used a duplicated display column name and Streamlit rejected it. The fix renamed the visible comparison column in the display layer only.

## 2. U03-A1.5 Reflection

- U03-A1.5 prerequisite result from prompt: PASS.
- The U03-A1.5 read-only principle was preserved.
- No Excel regeneration button was clicked.
- No completed-month actual save button was clicked.
- No mtime restoration workaround was used.

## 3. User Visual Audit Items

1. Top spacing: increased the global top safe area and status bar margin so first content starts lower.
2. Navigation collapse: removed the "네비게이션 접기" toggle and related collapsed-state flow.
3. Line height: raised global/card/report/strategy/nav line-height to a more open scale.
4. Overflow: added min-width and wrapping controls for cards, grids, tables, nav, badges, and file-like strings.
5. KPI type scale: reduced KPI and forecast card title/body/value sizes to match the rest of the UI.
6. F1/F2/F3 mini chart: rebuilt the source as exactly three model rows with target rule and representative marker.
7. CloseCycle cumulative: added cumulative target, actual, and achievement-rate series.
8. Strategy target table: changed label to "전략별 목표·버퍼·리스크 수준표" and validated displayed columns.
9. Compact graph: uses table/fallback explanation when forecast destinations are identical.
10. Active strategy card: added current-management border/rail and badges.
11. Arrival graph logic: source columns, comparison metrics, and identical-value classification are logged.

## 4. Top Safe Area

- `.block-container` top padding was raised to `2.35rem`.
- Page shell/status bar spacing was increased with normal-flow margin.
- No negative margin, `top:-Npx`, or upward transform was added.
- Screenshots at 1366x768, 1440x900, 1180x820, and 900x820 show the title/status/nav area is not clipped.

## 5. Navigation Toggle Removal

- Removed the collapse toggle text and collapsed navigation state.
- Left navigation remains visible by default.
- Same-window navigation remains in place.
- `target="_blank"` and `window.open` remain absent.

## 6. Line Height And Type Hierarchy

- Global body line-height: `1.62`.
- Card line-height: `1.56`.
- Tight UI labels/nav/badges use smaller line-height so compact controls remain stable.
- KPI card labels are around 13px, values around 17px, with lighter hierarchy than before.

## 7. Overflow Control

- Added `min-width: 0` to card/grid/column descendants.
- Korean copy defaults to `word-break: keep-all`.
- Long identifiers, filenames, and strategy strings allow `overflow-wrap: anywhere`.
- Strategy cards, metric cards, nav items, dataframe wrappers, and report panels were included in the wrapping rules.

## 8. KPI Font Size

- KPI and forecast related cards no longer use oversized values.
- Metric values were capped to the 16-18px range in custom KPI cards.
- Labels/overlines are smaller and less heavy.
- F1/F2/F3 labels are readable without dominating the page.

## 9. F1/F2/F3 Mini Chart

- Builder: `build_forecast_model_mini_chart_source`.
- Source: scenario rows reduced to one row per forecast model.
- Final row count: 3.
- Models: F1, F2, F3.
- Values in audit fixture: 139.3, 137.9, 144.9.
- Target rule value: 149.6.
- Blank-state fallback exists for missing/null model rows; no mock values are inserted.

## 10. CloseCycle Cumulative Metrics

- Builder: `build_close_cycle_cumulative_source`.
- Source: `build_close_cycle_summary(df, metric, as_of_date)`.
- Input rows and chart rows remain equal: 8 rows in the audit fixture.
- Added/verified columns: `target_cum`, `actual_cum`, `cumulative_achievement_rate`.
- Close marker basis: `is_close_day`.
- No date rows are generated beyond the input/summary source.

## 11. Strategy Target Table Verification

- The previous semantic risk was that identical `forecast_after_provision` values looked like strategy-differentiated arrival values.
- The table now presents strategy-level target, buffer, and risk criteria rather than implying different month-end forecasts.
- O1/O2/O3 over-target fixture:
  - Forecast values: 221.0, 221.0, 221.0.
  - Fallback comparison metric: `revised_monthly_target`.
  - Comparison values: 130.0, 175.5, 130.0.
- P1/P2/P3 default fixture:
  - Forecast values are identical in the sample.
  - Fallback explanation is shown instead of overstating chart differences.

## 12. Compact Graph Or Fallback

- If `forecast_after_provision` differs materially, the display can use a chart.
- If the values are identical, the display switches to table/fallback explanation.
- The fallback copy states that the month-end forecast is identical and that strategy differences come from target reset, buffer retention, and quality/risk guard criteria.
- No values were perturbed to create visual differences.

## 13. Active Strategy Card

- `OVER_TARGET`: O1/O2/O3 group is active.
- `UNDER_TARGET`: P1/P2/P3 group is active.
- `ON_TARGET`: N1/N2/N3 monitoring group is active.
- Active cards receive a rail/border and the "현재 관리 대상" badge.
- The selected recommendation can also show "권장 · 현재 관리 대상".
- Non-active groups remain visible as reference content.

## 14. Chart Logic Verification

- Detailed log: `audit/logs/u03_a1_6_chart_logic_check.txt`.
- F1/F2/F3 mini chart:
  - x: model label/key.
  - y: `value`.
  - target line: `target_line_value`.
  - representative marker: selected scenario forecast.
- CloseCycle:
  - x: `cycle_end_date` / `cycle_label`.
  - y: `target_sum`, `actual_sum`, `target_cum`, `actual_cum`, `achievement_rate`, `cumulative_achievement_rate`.
  - close marker: `is_close_day`.
- Scenario compact comparison:
  - chart mode x: `forecast_after_provision` when meaningfully different.
  - fallback x/value: `compare_value` from the best available operating criterion.
  - tooltip/display fields include scenario id, strategy key, forecast, compare metric, delta, and recommended action.
- Classification:
  - P1/P2/P3: TRUE_IDENTICAL_BY_DESIGN in default sample.
  - O1/O2/O3: TRUE_IDENTICAL_BY_DESIGN in over-target fixture.
  - NEEDS_LOGIC_REVIEW: false.

## 15. Outputs Mtime/Hash

- Log: `audit/logs/u03_a1_6_output_mtime_check.txt`.
- Baseline key count: 138.
- After key count: 138.
- Missing files: 0.
- Content diffs: 0.
- Mtime diffs: 0.
- `outputs/latest` content diffs: 0.
- `outputs/latest` mtime diffs: 0.
- `outputs/saved_actuals.csv` content unchanged: true.
- `outputs/saved_actuals.csv` mtime unchanged: true.

## 16. Test Results

- `tests/test_u03_ui_static.py`: 9 passed.
- `tests/test_visualization_builder.py`: 13 passed.
- `tests/test_scenario_visual_logic.py`: 5 passed.
- `tests/test_app_navigation_static.py`: 5 passed.
- `tests/test_app_no_output_side_effects.py`: 7 passed.
- `tests/test_saved_actuals_readonly.py`: 7 passed.
- `tests/test_app_smoke.py`: 41 passed.
- Full pytest: 323 passed.

## 17. Gate Runner

- Log: `audit/logs/u03_a1_6_gate_runner_all.json`.
- Gate: ALL.
- Status: PASS.
- Production forbidden patterns: none.
- Test-only warnings remain for the gate/catalog tests that intentionally contain forbidden strings.

## 18. Forbidden Pattern Scan

- Log: `audit/logs/u03_a1_6_forbidden_pattern_scan.txt`.
- Production scope: `src/*.py`, `app.py`.
- Production hit count: 0.
- Raw scope includes tests and reports 37 test-only hits from gate/catalog fixtures.

## 19. Screenshots

- `audit/screenshots/u03_a1_6/home_1366.png`
- `audit/screenshots/u03_a1_6/home_1440.png`
- `audit/screenshots/u03_a1_6/home_1180.png`
- `audit/screenshots/u03_a1_6/home_900.png`
- `audit/screenshots/u03_a1_6/kpi_forecast_1366.png`
- `audit/screenshots/u03_a1_6/scenarios_1366.png`
- `audit/screenshots/u03_a1_6/report_1366.png`
- `audit/screenshots/u03_a1_6/history_1366.png`
- `audit/screenshots/u03_a1_6/excel_1366.png`
- `audit/screenshots/u03_a1_6/audit_1366.png`

## 20. Not Changed

- Calculation logic was not changed: F1/F2/F3, P1/P2/P3, O1/O2/O3, forecast, scenario, report, and Excel export formulas remain untouched.
- The following areas were not modified: config, sample data, outputs originals, tools, requirements, secrets.
- `.streamlit/secrets.toml` was not read into logs, printed, copied, or modified.

## 21. Remaining Risks

- Real operating data may require additional chart scale tuning if values are highly compressed.
- 900px and narrower screens are usable but may still benefit from fine visual adjustment.
- When strategy arrival values are TRUE_IDENTICAL_BY_DESIGN, the table/fallback representation should remain the default.
- Latest Excel report regeneration remains a separate step.
- R01 Auth Gate restoration remains a separate step.

## 22. Next Recommended Step

- U03-A1.7 screen re-audit / no-change review.
