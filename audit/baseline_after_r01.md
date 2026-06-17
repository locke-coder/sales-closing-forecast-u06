# Baseline After R01

## 1. Baseline

- baseline name: baseline_after_r01
- baseline date: 2026-06-10
- purpose: Freeze the R01 follow-up state as the L3 internal pilot baseline and regenerate the audit submission package.

## 2. R01 Summary

- outputs/latest strict tool added: `tools/check_outputs_latest.py`
- G23_OUTPUTS_LATEST_STRICT gate added.
- deploy traceability tool added: `tools/check_deploy_traceability.py`
- L3/L4 release checklist documented: `docs/l3_l4_release_checklist.md`
- deploy traceability runbook documented: `docs/deploy_traceability_runbook.md`
- old pre_metadata files moved out of outputs/latest into archive_old_format.

## 3. Test Results

- pytest: PASS, 262 passed
- log: `audit/logs/r02_pytest.txt`

## 4. Gate Results

- Gate Runner ALL: PASS
- G23_OUTPUTS_LATEST_STRICT: PASS
- logs:
  - `audit/logs/r02_gate_runner_all.json`
  - `audit/logs/r02_gate_G23_outputs_latest_strict.json`

## 5. outputs/latest Status

- outputs/latest strict: PASS
- checked files: 8
- latest reports: 3
- input templates: 4
- old format files: 0
- invalid files: 0
- unknown files: 0
- log: `audit/logs/r02_outputs_latest_strict.txt`

## 6. Deploy Traceability Status

- L3 traceability: CONDITIONAL_PASS
- L4 traceability: FAIL
- local/deploy hash match: true
- compared files count: 37
- mismatched files: 0
- optional mismatched files: 1
- missing required files: 0
- deploy branch: `main`
- deploy head: `95f9fdb5c84c9d9da13baf148a456b8074ed67ce`
- deploy dirty: true
- remote HEAD verified: false
- remote HEAD error: `BLOCKED_REMOTE_HEAD_NETWORK`
- logs:
  - `audit/logs/r02_deploy_traceability_l3.txt`
  - `audit/logs/r02_deploy_traceability_l4.txt`

## 7. L3/L4 Decision

- L3 result: CONDITIONAL_PASS
- L3 decision: internal pilot may proceed with recorded warnings and sample / anonymous data only.
- L4 result: FAIL
- L4 decision: production operation is not approved.

## 8. Remaining Risks

- deploy source is dirty and must be cleaned before L4.
- remote HEAD was not verified and must be verified before L4.
- public Streamlit must not be used with real sales data.
- final_actual operating procedure is not yet approved.
- real-data handling policy and access control are not yet approved for production operation.

## 9. Next Recommended Steps

- R03 L3 pilot operation preparation
- R04 final_actual operation procedure reinforcement
- D11 app.py structure separation
