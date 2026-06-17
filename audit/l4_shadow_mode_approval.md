# L4-Shadow Mode Approval

Approval date: 2026-06-11 KST.

Approver: LOCKE.

## 1. Scope

Restricted internal invited users only.

## 2. Purpose

Concurrent shadow validation before production operation.

## 3. Allowed Input Columns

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

## 4. Allowed Data Level

Aggregate target and cumulative performance values only.

## 5. Prohibited Data

Customer, contract, person, phone number, address, contract number, ledger, raw
CRM export, secrets, keys, and passwords are prohibited.

## 6. Access Method

Current Streamlit URL with password gate and/or private invited users.

## 7. Invited User Policy

- LOCKE-approved list only.
- No external forwarding.
- Remove access after the shadow period or role change.
- Actual invited-user email addresses are managed outside this repository
  document.

## 8. Excel And Output Policy

- Invited users only.
- No external sharing.
- No sensitive file names.
- No public upload.
- App output must not replace official production reporting during L4-Shadow.

## 9. Final Actual Shadow Policy

- Aggregate monthly final actual only.
- LOCKE owner.
- Production governance required before official operation.

## 10. Deploy Basis

- Deploy source clean local commit:
  `5be44e16b31da425d0e6fab326781a01581af25e`.
- Push/redeploy not yet performed.
- Remote HEAD verification pending.

## 11. Known Risks

- Streamlit viewer permission must be checked.
- Memo free text requires user discipline.
- App result must not replace official reporting yet.
- Push/redeploy/remote HEAD verification are still pending.
- L4-Production is not approved.

## 12. Decision

- L4-Shadow: `APPROVED_BY_LOCKE`.
- L4-Production: `NOT_APPROVED`.

