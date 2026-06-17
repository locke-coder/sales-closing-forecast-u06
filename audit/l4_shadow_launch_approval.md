# L4-Shadow Launch Approval

Approval date: 2026-06-12 KST.

Approver: LOCKE.

Launch level: `L4-Shadow`.

Production approved: `false`.

## 1. Deploy Basis

- Safe deploy commit:
  `f77e0103071fcc78e79658ab17aaccb84924ebe3`
- Deploy source branch: `r04c/reconcile-l4-shadow-safe`
- Deploy source working tree clean: `true`
- `origin/main` verified: `true`
- `ls-remote refs/heads/main` verified: `true`
- Remote HEAD verified for launch basis: `true`

The L4 traceability command remains a tool-level FAIL because its internal
remote check targets the current deploy branch name. Independent `origin/main`
verification passed and is used as the launch deploy basis.

## 2. Verification Results

| Check | Result | Evidence |
| --- | --- | --- |
| Pytest | PASS, 262 passed | `audit/logs/r04d_pytest.txt` |
| Gate Runner ALL | PASS | `audit/logs/r04d_gate_runner_all.json` |
| G23 outputs latest strict | PASS | `audit/logs/r04d_gate_G23_outputs_latest_strict.json` |
| `outputs/latest` strict | PASS | `audit/logs/r04d_outputs_latest_strict.txt` |
| Remote HEAD | PASS | `audit/logs/r04d_remote_head_verification.txt` |
| Deploy traceability L3 | CONDITIONAL_PASS | `audit/logs/r04d_deploy_traceability_l3.txt` |
| Deploy traceability L4 | Tool-level FAIL, independent `origin/main` verification passed | `audit/logs/r04d_deploy_traceability_l4.txt` |
| Streamlit smoke | CONDITIONAL_PASS | `audit/logs/r04d_streamlit_smoke.txt` |
| Audit package check | PASS | `audit/logs/r04d_audit_package_check.txt` |

## 3. Streamlit URLs

- Share URL:
  `https://share.streamlit.io/locke-coder/psychic-journey/main/app.py`
- Final URL:
  `https://locke-coder-psychic-journey-app-cxfzqk.streamlit.app/`

## 4. Access Model

- Invited internal users only.
- Actual user emails are managed outside this repository.
- Password/auth gate must remain enabled.
- External forwarding is prohibited.
- Access removal must be planned before the shadow period starts.

## 5. Data Policy

L4-Shadow allows restricted aggregate input values only:

- `date`
- `day_name`
- `business_day_no`
- `is_close_day`
- `close_type`
- `sales_target_daily`
- `recognized_target_daily`
- `sales_actual_cum`
- `recognized_actual_cum`
- `memo`, with no identifiers

Customer, contract, person, raw CRM export, secret, key, and password data are
prohibited.

## 6. final_actual Shadow Owner

final_actual shadow owner: LOCKE.

Only aggregate final actual values may be used during L4-Shadow. This is not an
official production source of truth.

## 7. Known Conditions

- Manual gated inner UI check is required because the deployed app is protected
  by password/auth gating.
- Actual invited user emails are managed outside the repository.
- L4-Production is not approved.
- App output must not replace official operating or reporting decisions.

## 8. Decision

Decision: `CONDITIONAL_GO`.

Reason: remote HEAD, tests, gates, `outputs/latest` strict checks, access gate,
and audit packaging are sufficient for restricted shadow launch, but the inner
gated UI check remains pending.

L4-Shadow ready: `true`, conditional on manual gated UI confirmation.

L4-Production approved: `false`.
