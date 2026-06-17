# L3 Pilot Acceptance Criteria

This document defines the approval criteria for the L3 internal pilot. Use it
after the pilot period is complete and again after month-end Backtest review if
the pilot period ends before final actuals are available.

## Acceptance Summary

| Area | Required result | Status | Evidence / note |
| --- | --- | --- | --- |
| Pilot duration | At least 2 weeks completed; 1 month preferred | [ ] | |
| Pilot access | Only LOCKE, 1 sales operations user, and 1 leader/report recipient used the pilot | [ ] | |
| Critical errors | No critical error occurred during the pilot period | [ ] | |
| Forecast history | No intended daily forecast snapshot is missing | [ ] | |
| Report generation | Streamlit report text and Excel report generation worked normally | [ ] | |
| Business usability | At least 2 users judged the tool usable for actual work | [ ] | |
| Security | No real sensitive data issue occurred | [ ] | |
| Backtest | Final actuals were entered and Backtest ran after month-end, when applicable | [ ] | |
| Model error review | F1/F2/F3 model-level error rates were reviewed | [ ] | |
| Existing strategy behavior | P1/P2/P3 and O1/O2/O3 remained available when applicable | [ ] | |
| Gate Runner | Gate Runner auto-audit was not broken by the pilot work | [ ] | |

## Pass / Fail Decision

Final decision:

- [ ] PASS: Ready for careful expansion.
- [ ] CONDITIONAL PASS: Continue limited pilot with listed fixes.
- [ ] FAIL: Pause expansion and fix blocking issues first.

Decision owner:

Decision date:

Approved pilot users:

- LOCKE
- Sales operations user:
- Leader / report recipient:

## Mandatory Approval Criteria

The pilot can pass only if all mandatory criteria below are satisfied.

| ID | Criterion | Pass condition | Status | Evidence / note |
| --- | --- | --- | --- | --- |
| A1 | No critical runtime error | No app, history-save, Backtest, or Excel-export issue blocked operation for more than one pilot operating day without workaround or resolution | [ ] | |
| A2 | Forecast history completeness | Every intended daily operating day has a saved forecast-history record or a documented non-operating reason | [ ] | |
| A3 | Report generation normal | Report text and Excel report were generated and opened successfully during pilot operation | [ ] | |
| A4 | User usefulness | At least 2 pilot users confirm the tool can support their actual month-end forecast or reporting workflow | [ ] | |
| A5 | Security clean | No customer names, phone numbers, addresses, contract numbers, resident registration numbers, secrets, or other sensitive identifiers were found in pilot artifacts | [ ] | |
| A6 | Close-day rule preserved | No pilot operation or requested change used weekday, date pattern, or `day_name` to decide close days | [ ] | |
| A7 | Original input protected | Original source input files were not modified in place | [ ] | |

## Backtest Acceptance Criteria

Complete this section after final month-end actuals are available.

| ID | Criterion | Pass condition | Status | Evidence / note |
| --- | --- | --- | --- | --- |
| B1 | Final actual stored | `final_actual` is stored as an aggregate value by `target_month + metric` | [ ] | |
| B2 | Backtest join works | Forecast history rows match final actual rows for the same month and metric | [ ] | |
| B3 | Row-level error visible | Forecast error, absolute error, and error rate are visible in Backtest output | [ ] | |
| B4 | Model summary visible | F1/F2/F3 model-level error rates are visible and reviewed | [ ] | |
| B5 | Weighting preparation intact | Model-error evidence can support later dynamic weighting without changing existing F1/F2/F3 formulas | [ ] | |
| B6 | Confidence data available | Confidence-band or visualization-ready data is available for review | [ ] | |

Backtest note:

- During the first pilot month, Backtest evidence is directional. Do not approve
  production model weighting solely from one month unless a separate governance
  decision allows it.

## Strategy Preservation Criteria

| ID | Criterion | Pass condition | Status | Evidence / note |
| --- | --- | --- | --- | --- |
| S1 | Under-target strategies preserved | P1_ALL_REMAINING, P2_CLOSE_DAY_FOCUSED, and P3_NON_CLOSE_DAY_FOCUSED remain available for under-target operation | [ ] | |
| S2 | Over-target strategies preserved | O1_TARGET_HOLD_BUFFER, O2_STRETCH_TARGET_CAPTURE, and O3_QUALITY_GUARD_RELIEF remain available for over-target operation | [ ] | |
| S3 | Normal state handled | Normal or no-gap status is shown only when applicable and does not replace O1/O2/O3 | [ ] | |
| S4 | Capacity limits respected | CAPACITY_LIMITED or equivalent warning is treated as a business-capacity issue, not hidden as success | [ ] | |

## Operational Evidence Checklist

| Evidence | Required? | Status | Location / note |
| --- | --- | --- | --- |
| Daily run log | Yes | [ ] | |
| Weekly review notes | Yes | [ ] | |
| Forecast history CSV or configured storage evidence | Yes | [ ] | |
| Final actual storage evidence | Month-end only | [ ] | |
| Backtest output screenshot or export | Month-end only | [ ] | |
| Excel report sample from pilot | Yes | [ ] | |
| User feedback summary | Yes | [ ] | |
| Security review note | Yes | [ ] | |
| Issue log with root-cause classification | Yes | [ ] | |
| Test result: `python -m pytest -q` | Yes | [ ] | |
| Gate result: `python tools/gate_runner.py ALL` | Preferred | [ ] | |

## Critical Error Definition

A critical error is any issue that meets one or more of these conditions:

- Prevents Streamlit from running for the pilot users.
- Prevents forecast calculation for valid input.
- Prevents forecast-history save for an intended operating day.
- Prevents report text or Excel output from being generated.
- Prevents final actual storage or Backtest after month-end.
- Produces a result that violates the close-day rule.
- Removes or hides required P/O strategy scenarios.
- Exposes real sensitive data in a pilot artifact.

Any critical error requires a documented root-cause class and closure note before
the pilot can pass.

## User Usefulness Check

At least 2 pilot users must answer "yes" to both questions.

| User | Can use the tool for actual work? | Report output is understandable? | Main concern |
| --- | --- | --- | --- |
| LOCKE | [ ] Yes / [ ] No | [ ] Yes / [ ] No | |
| Sales operations user | [ ] Yes / [ ] No | [ ] Yes / [ ] No | |
| Leader / report recipient | [ ] Yes / [ ] No | [ ] Yes / [ ] No | |

## Security Review

| Check | Status | Evidence / note |
| --- | --- | --- |
| Input files reviewed for sensitive identifiers | [ ] | |
| Memo fields reviewed for sensitive identifiers | [ ] | |
| Report text reviewed before sharing | [ ] | |
| Excel output reviewed before sharing | [ ] | |
| Pilot folder access limited to approved users | [ ] | |
| No secrets committed or pasted into notes | [ ] | |
| Incident log completed, even if no incident occurred | [ ] | |

## Approval Notes

Main evidence:

Open risks:

Required fixes before expansion:

Next recommended step:

