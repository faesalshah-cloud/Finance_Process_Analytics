# Business requirements and control design

All records are fictional; amounts are INR, day fields are relative to an illustrative period. Review flags are not proof of fraud.

| Process | Business requirement | Management action |
|---|---|---|
| AR | Identify unpaid balances and overdue age | Prioritise older receivables; confirm disputes |
| AP | Identify due balances and eligible discounts | Schedule payments subject to cash availability |
| P2P | Compare PO, receipt and invoice quantities/prices; flag repeated supplier/invoice keys | Hold exceptions for authorised review |
| O2C | Reconcile shipped, billed and collected values | Investigate unbilled shipments and delays |
| Bank | Compare pre-aligned reference records | Investigate missing entries and amount differences |
| Close | Identify incomplete overdue tasks | Escalate critical tasks to owners |
| Working capital | Calculate monthly balance-based days and cash-release scenarios | Evaluate collection, inventory and supplier-term initiatives |

## Boundaries
AR ageing uses due dates, not invoice dates; DSO is in working capital. AP discounts assume fully unpaid invoices and eligibility through discount day. P2P is a simplified one-line match, not a production ERP control. Bank records are pre-aligned by reference; no fuzzy matching or independent statement ingestion. Working capital uses closing balances and a 30-day month, not average balances; cash release assumes 5 fewer DSO/DIO days and 3 more DPO days, without implementation costs. No automated payments or journal postings.
