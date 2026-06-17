# L4-Shadow Data Approval Matrix

Approval date: 2026-06-11 KST.

## 1. Approval Summary

- L4-Shadow approver: LOCKE.
- Invited users approver: LOCKE.
- Password owner: LOCKE.
- Feedback owner: LOCKE.
- final_actual shadow owner: LOCKE.
- L4-Production approver: TBD official approval.

## 2. Allowed Data

- Aggregate daily target values.
- Aggregate cumulative actual values.
- Aggregate recognized cumulative actual values.
- Aggregate monthly final_actual values.
- Non-identifying operating notes in `memo`.

## 3. Prohibited Data

- Customer names.
- Phone numbers.
- Addresses.
- Contract numbers.
- Resident registration numbers.
- Employee personal information.
- Customer-level transaction data.
- Contract-level transaction data.
- Raw CRM exports.
- Secrets, keys, and passwords.

## 4. Matrix

| Domain | Shadow status | Approver | Operator | Reviewer | Control |
| --- | --- | --- | --- | --- | --- |
| Input daily target | Allowed | LOCKE | Invited user | LOCKE | Aggregate only. |
| Input cumulative actual | Allowed | LOCKE | Invited user | LOCKE | Aggregate only. |
| Recognized cumulative actual | Allowed | LOCKE | Invited user | LOCKE | Aggregate only. |
| Memo | Conditional | LOCKE | Invited user | LOCKE | No identifiers. |
| Excel download | Allowed | LOCKE | Invited user | LOCKE | No external sharing. |
| final_actual aggregate value | Allowed | LOCKE | LOCKE | LOCKE | Aggregate monthly value only. |
| Invited user list | Allowed | LOCKE | LOCKE | LOCKE | Actual emails managed separately. |
| Password ownership | Allowed | LOCKE | LOCKE | LOCKE | Password gate maintained. |
| Feedback collection | Allowed | LOCKE | Invited user | LOCKE | No identifiers in feedback. |
| Production conversion | Not approved in shadow | TBD | TBD | TBD | Requires official approval. |

## 5. Additional Approval Required Before L4-Production

- Remote HEAD verification.
- Push and Streamlit redeploy verification.
- Official production approver.
- Production access control and rotation process.
- Official final_actual owner.
- final_actual cutoff date.
- final_actual correction authority.
- final_actual deletion authority.
- final_actual retention period.
- final_actual audit log standard.
- Production rollback criteria.

