# 20 classroom issues / enhancements (incremental sprints)

## Starter (1–7)
1. Add email format validation to `CustomerService` with tests.
2. Add customer search to the interactive menu (backend exists).
3. Add an edit-customer screen (service + repo update).
4. Implement remove-customer with referential-integrity checks.
5. Add a menu item to hire mechanics at runtime.
6. Add a menu item to create labor-catalog services at runtime.
7. Show sorted/paginated job cards and accept a page number.

## Intermediate (8–14)
8. Permit removing a reserved part from a job before completion.
9. Block duplicate appointments for the same vehicle and time slot.
10. Add cancellation of booked appointments to UI.
11. Add job history filtered by customer phone.
12. Add inventory restock entries with a stock movement audit table.
13. Generate a human-readable text invoice in `data/exports/`.
14. Implement daily and monthly revenue aggregation using `datetime`.

## Advanced (15–20)
15. Add role-specific menu options and password hashing (not plaintext).
16. Preserve each line item's unit price when it is attached to a job.
17. Add job cancellation and release of non-consumed reservations.
18. Introduce a unit-of-work journal so crashes can recover stock/job completion.
19. Simulate two concurrent processes and resolve cross-process lost updates.
20. Introduce a notification subscriber triggered on job completion with tests.

Each assignment: describe a failing case, add at least one automated test, implement the feature, and update the README. Avoid intentionally breaking Version 1 so the baseline remains usable.
