# D00 Baseline Status

Baseline frozen at: 2026-06-05 17:39:20 +09:00

## Scope

- Task: D00 current-version freeze and audit baseline.
- Source code changes: none.
- Formula changes: none.
- Original input files changed: none.
- Allowed output files used:
  - `audit/baseline_status.md`
  - `audit/logs/baseline_pytest_result.txt`
  - `audit/logs/baseline_gate_runner_all.json`

## Local Rules Applied

- `AGENTS.md` was found and read before execution.
- Close-day logic remains governed by `is_close_day` only.
- No weekday, date-pattern, or generated-date logic was added.
- Existing F1/F2/F3, P1/P2/P3, and O1/O2/O3 behavior was not edited.

## Repository Structure Snapshot

- Working directory: `sales-closing-forecast` project root under the shared workspace.
- `rg --files` count: 211
- Top-level directories observed:
  - `.pytest_cache`
  - `.streamlit`
  - `.venv`
  - `audit`
  - `audit_submit`
  - `config`
  - `data`
  - `docs`
  - `outputs`
  - `src`
  - `tests`
  - `tools`
  - `__pycache__`
- Git baseline: unavailable. `git status --short` returned `fatal: not a git repository`.

## requirements.txt Snapshot

```text
pandas
openpyxl
streamlit
altair>=5
pytest
pydantic
pyyaml
```

## Pytest Baseline

- Command: `.\.venv\Scripts\python.exe -m pytest -q`
- Result: PASS
- Evidence: `166 passed in 8.24s`
- Saved log: `audit/logs/baseline_pytest_result.txt`

## Gate Runner Baseline

- Command: `.\.venv\Scripts\python.exe tools\gate_runner.py ALL`
- Result: PASS
- Saved log: `audit/logs/baseline_gate_runner_all.json`
- Key fields:
  - `gate`: `ALL`
  - `status`: `PASS`
  - `tests_passed`: `true`
  - `required_files_missing`: `[]`
  - `required_keywords_missing`: `[]`
  - `forbidden_patterns_found`: `[]`
  - `errors`: `[]`
- Noted warnings: test-only forbidden-pattern warnings were reported for audit/test files and preserved in the JSON log.

## app.py Static Executability Check

- Command: `.\.venv\Scripts\python.exe -c "import ast, pathlib; ast.parse(pathlib.Path('app.py').read_text(encoding='utf-8')); print('app.py AST parse OK')"`
- Result: PASS
- Evidence: `app.py AST parse OK`
- Runtime Streamlit server was not started in D00 because the requested check was static and source/runtime behavior must remain frozen.

## O1/O2/O3 Baseline Evidence

O1/O2/O3 overachievement behavior is present and not replaced with `NO_GAP`.

- `src/overachievement_models.py` defines:
  - `O1_TARGET_HOLD_BUFFER`
  - `O2_STRETCH_TARGET_CAPTURE`
  - `O3_QUALITY_GUARD_RELIEF`
- `src/overachievement_models.py` dispatches each strategy through `run_overachievement_strategy`.
- `app.py` imports and maps all three strategies for Streamlit display/use.
- `src/scenario_runner.py` imports and runs overachievement strategies.
- Tests reference all three strategies in:
  - `tests/test_overachievement_models.py`
  - `tests/test_scenario_runner.py`
  - `tests/test_report_builder.py`
  - `tests/test_app_smoke.py`
  - `tests/test_gate_runner.py`

## Remaining Risks Before Data-Accumulation Enhancement

- Prediction history, finalized monthly actual storage, backtest, model-level error-rate calculation, dynamic error-weighted forecast, confidence interval output, visualization data, and Streamlit history/backtest tabs are not yet implemented as D00 baseline work.
- `python` is not available on PATH in this shell; commands require the repository venv at `.\.venv\Scripts\python.exe`.
- Git metadata is unavailable in this working directory, so no commit hash could be recorded for the freeze.
- Existing generated/cache artifacts are present, including `__pycache__`, `.pytest_cache`, and prior `outputs` files.
- Gate Runner PASS includes test-only forbidden-pattern warnings; they are not production forbidden-pattern failures but should remain visible during later audit work.
- Korean text displayed through the PowerShell console showed mojibake in some file outputs; later documentation/report work should verify UTF-8 rendering paths.

## D00 Conclusion

D00 baseline is frozen successfully. Tests and Gate Runner are passing at the current behavior baseline, and no calculation/source logic was modified.
