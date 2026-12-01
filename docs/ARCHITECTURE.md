# Architecture and technical decisions

## Four layers
1. **UI:** `Console` handles only prompts, tables, and printing.
2. **Services:** each service owns use-case validation and orchestration. A `JobService` enforces a state machine and a `PricingService` uses a pluggable tax strategy.
3. **Repositories:** a generic `Repository` maps dataclasses to and from JSON dictionaries; specialized repositories declare their collection/model pairing.
4. **Domain:** dataclass entities hold record shape; enums define states.

`bootstrap.App` builds shared objects and injects dependencies into services. The app does not rely on global service singletons.

## Job status graph
`OPEN → IN_PROGRESS → COMPLETED → DELIVERED`. A job cannot complete unless assigned a mechanic and holding some labor or parts. Inventory quantity is checked before reserving parts; it is deducted during completion. An invoice can only be generated after completion. The CLI requires the invoice to be paid in full before delivery.

## Data flow
`main.py` → `Console` → domain-specific service → repository → `JsonStore` → individual `data/*.json` files.

## Patterns
Repository, strategy (`TaxStrategy`), Observer (`EventBus`), composition/dependency injection, iterator/generator, context manager, and explicit state machine. No third-party dependency.

## Gaps / tradeoffs
Per-file atomic replacement, not multi-document atomic commit. A crash between stock updates can leave a partially completed operation. A threading lock guards only one Python process. No PII encryption: sample data only. `--demo` uses fictional customer contact details. For production, choose a database and a transactional unit-of-work implementation.
