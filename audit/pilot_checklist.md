# R03 L3 Pilot Checklist

Use this checklist for each limited L3 internal pilot cycle. All data must be
sample or anonymous only.

## Pilot Header

| Field | Value |
| --- | --- |
| Owner | LOCKE |
| Date | TBD |
| Pilot users | LOCKE only. Optional internal reviewer: maximum 1, name recorded only after separate approval. |
| Pilot period | 2026-06-11 to 2026-06-17 KST |
| Access method | Current Streamlit URL + password gate. Sample / anonymous data only. Public Streamlit real-data use prohibited. |
| Password owner | LOCKE |
| Sample dataset | 1 `UNDER_TARGET` sample, 1 `ON_TARGET` sample, 1 `OVER_TARGET` sample. No real customer names, contract numbers, phone numbers, addresses, or real sales data. |
| Feedback owner | LOCKE |
| Data scope | sample / anonymous only |
| Real data allowed | no |
| Public Streamlit real-data use allowed | no |
| Evidence folder | TBD |

## 1. Before Pilot Start

| Check | Done | Owner | Date | Evidence |
| --- | --- | --- | --- | --- |
| R03.1A launch approval exists at `audit/l3_pilot_launch_approval.md` | [ ] | LOCKE | | |
| R03.1 execution log template exists at `audit/l3_pilot_execution_log_template.md` | [ ] | | | |
| `pytest` PASS recorded in `audit/logs/r03_1a_pytest.txt` | [ ] | | | |
| Gate Runner ALL PASS recorded in `audit/logs/r03_1a_gate_runner_all.json` | [ ] | | | |
| G23 PASS recorded in `audit/logs/r03_1a_gate_G23_outputs_latest_strict.json` | [ ] | | | |
| `outputs/latest` strict PASS recorded in `audit/logs/r03_1a_outputs_latest_strict.txt` | [ ] | | | |
| Deploy traceability L3 result recorded in `audit/logs/r03_1a_deploy_traceability_l3.txt` | [ ] | | | |
| Known warnings reviewed: deploy dirty and remote HEAD not verified | [ ] | | | |
| Pilot users approved and recorded | [ ] | | | |
| Pilot period approved and recorded | [ ] | | | |
| Access method approved and recorded | [ ] | | | |
| Password owner approved and recorded | [ ] | LOCKE | | |
| Sample dataset approved and recorded | [ ] | LOCKE | | |
| Feedback owner approved and recorded | [ ] | LOCKE | | |
| Dataset confirmed as sample or anonymous only | [ ] | | | |
| Public Streamlit real-data use explicitly prohibited | [ ] | | | |
| `final_actual` L3 sample/anonymous-only limit reviewed | [ ] | | | |

## 2. During Pilot Execution

| Check | Done | Owner | Date | Evidence |
| --- | --- | --- | --- | --- |
| Streamlit opened through approved access method | [ ] | | | |
| Input file uploaded or sample selected | [ ] | | | |
| Required input columns present | [ ] | | | |
| `is_close_day` used as the only close-day decision field | [ ] | | | |
| `day_name` treated as display-only | [ ] | | | |
| Validation result reviewed before KPI interpretation | [ ] | | | |
| KPI reviewed | [ ] | | | |
| `target_status` reviewed | [ ] | | | |
| `target_variance` reviewed | [ ] | | | |
| `surplus_to_target` reviewed | [ ] | | | |
| Next-close cumulative-line required amount reviewed | [ ] | | | |
| Scenario Grid reviewed | [ ] | | | |
| P1/P2/P3 reviewed for under-target case | [ ] | | | |
| O1/O2/O3 reviewed for over-target case | [ ] | | | |
| Report Text reviewed | [ ] | | | |
| Excel downloaded or failure recorded | [ ] | | | |
| Forecast history behavior checked | [ ] | | | |
| Backtest tab checked | [ ] | | | |
| Feedback form completed | [ ] | | | |

## 3. After Pilot End

| Check | Done | Owner | Date | Evidence |
| --- | --- | --- | --- | --- |
| All feedback forms collected | [ ] | | | |
| Issues classified by severity | [ ] | | | |
| Sensitive-data check completed | [ ] | | | |
| Excel output list reviewed | [ ] | | | |
| Screenshot evidence reviewed | [ ] | | | |
| Known warnings carried forward to readiness record | [ ] | | | |
| Go / no-go decision recorded | [ ] | LOCKE | | |
| L4 blockers reviewed and left open where unresolved | [ ] | LOCKE | | |

## 4. Screenshot List

| Screenshot | Done | Owner | Date | Evidence |
| --- | --- | --- | --- | --- |
| KPI | [ ] | | | |
| Scenario Grid | [ ] | | | |
| P1/P2/P3, if applicable | [ ] | | | |
| O1/O2/O3, if applicable | [ ] | | | |
| Report Text | [ ] | | | |
| Backtest | [ ] | | | |
| Validation error, if any | [ ] | | | |
| Excel download confirmation | [ ] | | | |

## 5. Excel Output Checks

| Check | Done | Owner | Date | Evidence |
| --- | --- | --- | --- | --- |
| Source is `outputs/latest` or Streamlit download | [ ] | | | |
| `archive_old_format` not used | [ ] | | | |
| `archive_invalid` not used | [ ] | | | |
| File name recorded | [ ] | | | |
| Generated date recorded | [ ] | | | |
| Workbook opens successfully | [ ] | | | |
| Report Text sheet reviewed | [ ] | | | |
| Backtest or History sheet reviewed where present | [ ] | | | |
| No real data included | [ ] | | | |

## 6. Sensitive-Information Checks

| Check | Done | Owner | Date | Evidence |
| --- | --- | --- | --- | --- |
| No customer names | [ ] | | | |
| No phone numbers | [ ] | | | |
| No addresses | [ ] | | | |
| No contract numbers | [ ] | | | |
| No personal identifiers | [ ] | | | |
| No account or secret values | [ ] | | | |
| No sensitive data in screenshots | [ ] | | | |
| No sensitive data in feedback forms | [ ] | | | |
| Incident recorded if any sensitive data is found | [ ] | | | |

## 7. Known Warning Confirmation

| Warning | Confirmed | Owner | Date | Evidence |
| --- | --- | --- | --- | --- |
| Deploy source dirty | [ ] | | | `audit/logs/r03_1a_deploy_traceability_l3.txt` |
| Remote HEAD not verified | [ ] | | | `audit/logs/r03_1a_deploy_traceability_l3.txt` |
| Private/internal deployment not confirmed | [ ] | | | |
| Access control not confirmed | [ ] | | | |
| Real-data policy not approved | [ ] | | | |
| `final_actual` operation not approved for real data | [ ] | | | |
| Optional internal reviewer name requires separate approval before use | [ ] | LOCKE | | |
| Public Streamlit real-data use prohibited | [ ] | LOCKE | | |
| L4 production not approved | [ ] | LOCKE | | |

## 8. Go / No-Go Decision

| Decision Field | Value |
| --- | --- |
| Go / conditional go / no-go | CONDITIONAL_GO for controlled L3 pilot only |
| Decision owner | LOCKE |
| Decision date | 2026-06-10 |
| Required conditions before start | Use current Streamlit URL + password gate; LOCKE-only operation unless one internal reviewer is separately approved; sample or anonymous data only; known warnings accepted by LOCKE |
| Required conditions before L4 | deploy clean, remote HEAD verified, private/internal deployment, access control, real-data policy, final_actual operation approval, password/secret rotation |
| Notes | |
