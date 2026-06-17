# L3 Pilot Launch Approval

Approval date: 2026-06-10.

## 1. Release Baseline

Release baseline: `baseline_after_r01` + R03 L3 pilot preparation.

This approval record freezes the R03.1A launch decision block for review. It
does not approve real-data operation for L3, L4-Production release, deployment
changes, or source-code changes. R04B separately approves the L4-Shadow policy
structure for restricted internal aggregate real-data validation under LOCKE
approval.

## 2. LOCKE Decision Values

| Field | Value |
| --- | --- |
| Pilot users | LOCKE only. Optional internal reviewer: maximum 1, name recorded only after separate approval. |
| Pilot period | 2026-06-11 to 2026-06-17 KST |
| Access method | Current Streamlit URL + password gate. Sample / anonymous data only. Public Streamlit real-data use prohibited. |
| Password owner | LOCKE |
| Sample dataset | 1 `UNDER_TARGET` sample, 1 `ON_TARGET` sample, 1 `OVER_TARGET` sample. No real customer names, contract numbers, phone numbers, addresses, or real sales data. |
| Feedback owner | LOCKE |
| Go/no-go owner | LOCKE |
| Data scope | sample / anonymous only |
| Real data allowed | no for L3; restricted aggregate real-data allowed only in L4-Shadow under LOCKE approval |
| Public Streamlit real-data use allowed | no |

## 3. R04B Stage Reframe

Operating stages are now defined as:

- L3: sample / anonymous pilot.
- L4-Shadow: restricted internal aggregate real-data shadow validation.
- L4-Production: official production operation.

This launch approval remains the L3 approval. L4-Shadow is separate and
requires invited internal users, password gate, current input columns only,
aggregate target and cumulative performance values only, no identifiers in
`memo` or file names, no external sharing, and no replacement of official
reporting.

R04A deploy source clean local commit:
`5be44e16b31da425d0e6fab326781a01581af25e`.

R04B does not perform git push, Streamlit redeploy, or remote HEAD verification.

## 4. Prohibited

The following are prohibited for this L3 pilot launch package:

- Real sales data in L3.
- Customer data.
- Employee data.
- Contract number.
- Phone number.
- Address.
- `.streamlit/secrets.toml`.
- `.env`.
- `*.key`.
- Public broad Streamlit real-data use.

Do not enter, paste, attach, export, or screenshot sensitive information during
pilot preparation or execution.

## 5. Launch Conditions

| Condition | Status | Evidence |
| --- | --- | --- |
| `pytest` PASS | PASS | `audit/logs/r03_1a_pytest.txt` |
| Gate Runner ALL PASS | PASS | `audit/logs/r03_1a_gate_runner_all.json` |
| G23 PASS | PASS | `audit/logs/r03_1a_gate_G23_outputs_latest_strict.json` |
| `outputs/latest` strict PASS | PASS | `audit/logs/r03_1a_outputs_latest_strict.txt` |
| Deploy traceability L3 recorded | CONDITIONAL_PASS | `audit/logs/r03_1a_deploy_traceability_l3.txt` |
| Known warnings accepted by LOCKE | Accepted for controlled L3 pilot only | This document |

## 6. Known Warnings

- Deploy source dirty was a known R03 warning. R04A later recorded deploy
  source clean local commit
  `5be44e16b31da425d0e6fab326781a01581af25e`.
- Remote HEAD not verified.
- L3 `final_actual` real operation not approved.
- L4-Shadow aggregate monthly final_actual allowed only under LOCKE ownership.
- L4-Production not approved.

These warnings may be accepted only for a controlled L3 pilot using sample or
anonymous data. Remote HEAD, push/redeploy verification, production access
control, official final_actual governance, and official production approval
remain blockers for L4-Production.

## 7. Go / No-Go Rule

- `GO`: allowed only if `LOCKE_DECISION_BLOCK` has no `TBD` values except
  optional reviewer names.
- `CONDITIONAL_GO`: allowed only if non-critical items remain `TBD` and all
  critical launch values are complete.
- `NO_GO`: required if pilot users, pilot period, access method, sample dataset,
  or password owner are missing.

Critical launch values currently missing:

- None.

Non-critical value still requiring separate approval before use:

- Optional internal reviewer name, if LOCKE adds one.

## 8. Final Decision

Final decision: `CONDITIONAL_GO`.

Decision owner: LOCKE.

Rationale: R03.1A verification artifacts are recorded and all required launch
values are complete. The controlled L3 pilot may run from 2026-06-11 to
2026-06-17 KST with LOCKE-only operation, sample or anonymous data only, and the
current Streamlit URL plus password gate. The decision remains conditional
because remote HEAD not verified, L3 `final_actual` real operation not approved,
and L4-Production not approved remain known warnings. L4-Shadow is separately
approved by R04B only for LOCKE-controlled restricted aggregate validation; it
does not approve L4-Production or public broad real-data use.
