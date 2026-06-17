# L3 Pilot Execution Log Template

Use this template for each controlled L3 pilot run. Use sample or anonymous data
only. Do not record sensitive information in this log.

## 1. Run Header

| Field | Value |
| --- | --- |
| Execution date | |
| Operator | |
| Pilot users | LOCKE only. Optional internal reviewer: maximum 1, name recorded only after separate approval. |
| Pilot period | 2026-06-11 to 2026-06-17 KST |
| Access method | Current Streamlit URL + password gate. Sample / anonymous data only. Public Streamlit real-data use prohibited. |
| Password owner | LOCKE |
| Sample dataset | 1 `UNDER_TARGET` sample, 1 `ON_TARGET` sample, 1 `OVER_TARGET` sample. No real customer names, contract numbers, phone numbers, addresses, or real sales data. |
| Feedback owner | LOCKE |
| Go/no-go owner | LOCKE |
| Data scope | sample / anonymous only |
| Real data allowed | no |
| Public Streamlit real-data use allowed | no |

## 2. Data Case

Select the case used for this run:

- [ ] `UNDER_TARGET` sample.
- [ ] `ON_TARGET` sample.
- [ ] `OVER_TARGET` sample.

| Field | Value |
| --- | --- |
| Input file name | |
| Validation result | |
| `target_status` result | |
| Scenario strategy checked | |
| Report text checked | |
| Excel downloaded | yes / no / failure recorded |
| Backtest checked | yes / no / not applicable |

## 3. Screenshot Checklist

| Screenshot | Captured | Evidence reference |
| --- | --- | --- |
| KPI | [ ] | |
| Scenario Grid | [ ] | |
| O1/O2/O3 or P1/P2/P3 | [ ] | |
| Report Text | [ ] | |
| Backtest | [ ] | |
| Excel Download | [ ] | |

Screenshots must use sample or anonymous data only.

## 4. Issue Log

| Time | Issue | Severity | Owner | Action | Status |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## 5. Feedback Summary

| Field | Value |
| --- | --- |
| Main usability feedback | |
| Confusing terms | |
| Requested improvement | |
| L4 blocker mentioned | |
| Feedback form reference | |

## 6. Sensitive Data Check

| Check | Result | Notes |
| --- | --- | --- |
| No real sales data used | [ ] | |
| No customer data used | [ ] | |
| No employee data used | [ ] | |
| No contract number used | [ ] | |
| No phone number used | [ ] | |
| No address used | [ ] | |
| No secret, env, or key value recorded | [ ] | |
| No sensitive information in screenshots | [ ] | |
| No sensitive information in Excel output | [ ] | |

If any sensitive information is found, stop the pilot run and record only a
generic incident reference. Do not repeat the sensitive value in this log.

## 7. Go / No-Go Note

| Field | Value |
| --- | --- |
| Run-level go / conditional go / no-go note | |
| Required follow-up before next run | |
| LOCKE review needed | yes / no |
