# Supported operational workflows

- **Customer onboarding:** unique phone number; vehicle ownership validation; unique vehicle registration.
- **Service catalog:** labor prices and estimated durations; mechanics and specialty.
- **Inventory:** SKU uniqueness; nonnegative inventory, explicit restock, low-stock threshold, reserve before job completion.
- **Job card:** open, mechanic assignment, labor services, part quantities, completion, delivery.
- **Billing:** itemized invoice, configurable tax strategy, partial/multiple payments, no overpayment.
- **Scheduling:** vehicle-linked appointments with date-format validation; cancel appointments using the service API.
- **Warranty:** simple coverage record for completed jobs.
- **Auditing:** append-only `data/audit.jsonl` entries for key mutations.
- **Reporting:** revenue/balance, status breakdown, low stock, CSV jobs export, KPIs.

## Known boundaries
1. Pricing is snapshotted at invoice creation, not at part reservation. Changing catalog prices mid-job changes the final estimate.
2. No optimistic version numbers: one writer/process only.
3. Notifications are stored as records; no SMS/email is sent.
4. Warranty eligibility is not automatically adjudicated.
5. Cancellation/part release of work-in-progress is a student enhancement.
