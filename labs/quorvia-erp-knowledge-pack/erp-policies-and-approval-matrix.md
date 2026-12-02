# Quorvia ERP — Policies & Approval Matrix (Sample)

*Fictitious sample data for the C978 course (v2.x). Quorvia Electronics Pte Ltd, Quorvia ERP, all names and figures are invented. Use it to build and test your RAG chatbot.*

## Purchase order approval matrix

Every purchase requisition is approved in Quorvia ERP before it becomes a purchase order. The approver depends on the total value (before GST):

| PO value (before GST) | Approver |
|---|---|
| Up to S$5,000 | Department Manager |
| S$5,000.01 to S$50,000 | Head of Department |
| Above S$50,000 | Chief Financial Officer (CFO) |

- **Purchase orders above S$50,000 must be approved by the CFO.**
- Splitting one purchase into several smaller POs to stay under an approval limit is not allowed.
- **Segregation of duties:** the person who raises a requisition cannot approve it.

## Sales discount approval

| Discount off list price | Approver |
|---|---|
| Up to 10% | Sales Executive (no approval needed) |
| Above 10% up to 20% | Sales Manager |
| Above 20% | Sales Director |

## Customer credit control

- Each customer has a **credit limit** and payment terms (usually 30 days) set by Finance.
- Quorvia ERP places a sales order on **Credit Hold** automatically when the customer's open balance plus the new order exceeds the credit limit, or when any invoice is more than **60 days overdue**.
- An order on Credit Hold cannot be released to the warehouse. Only **Credit Control (Finance)** can release it, after payment is received or a temporary limit increase is approved by the Finance Manager.

## Month-end close

- **Month-end posting closes at 6 pm on the 3rd working day of the following month.**
- After the cut-off, the previous period is locked and new postings go into the current period.
- Only the Finance Controller can reopen a closed period, and only with a written reason.

## Stock adjustments and cycle counts

- A-class SKUs (including `QV-MCU-210` and `QV-DSP-7IN`) are cycle-counted every month; other SKUs every quarter.
- Stock write-offs up to S$1,000 are approved by the Warehouse Manager. Write-offs above S$1,000 also need the Finance Controller's approval.

## Customer returns (RMA)

- Every customer return needs a **Return Material Authorisation (RMA)** number, created in **Sales → Returns → New RMA** (format `RMA-2026-#####`).
- **Dead-on-arrival (DOA)** claims are accepted within **14 days of delivery** and are replaced at no cost.
- **Warranty returns** are accepted within **12 months of delivery** for manufacturing defects and are repaired or replaced.
- Goods returned without an RMA number are refused at the warehouse.

## Access and security

- Never share your Quorvia ERP login. Passwords expire every **90 days**.
- Access is role-based. Requests for a new module or role are made through the IT portal and need your manager's approval.
- Do not export customer or supplier data from Quorvia ERP to personal devices or unapproved tools.
