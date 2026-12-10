# Process Maps: Returns & Cancellations

The diagrams render automatically on GitHub (Mermaid).

## Current state (as-is)

```mermaid
flowchart LR
    A([Customer asks to cancel<br/>or return goods]) --> B[Customer Service<br/>receives request<br/>by email or phone]
    B --> C[Agent creates<br/>cancellation invoice 'C...']
    C --> D[Credit issued<br/>to customer]
    D --> E[(Sales system)]
    E --> F[Month end: one return rate<br/>in leadership report]

    classDef pain fill:#fde2d4,stroke:#f47230,color:#1a1a1a
    class C,F pain
```

**Pain points**

| # | Step | Pain point | Evidence from the data |
|---|---|---|---|
| P1 | Create cancellation | No reason captured | 0 of 17,938 cancellation lines have a reason |
| P2 | Create cancellation | No link to the original order | No field connects a "C" invoice to its sale |
| P3 | Create cancellation | Customer ID optional | 352 lines (123 invoices) have no customer |
| P4 | Create cancellation | No approval, whatever the value | One cancellation of GBP 77K went straight through |
| P5 | Monthly report | One rate mixes two problems | Headline 2.56% to 3.23%; everyday 1.60% to 1.38% |

## Future state (to-be)

```mermaid
flowchart LR
    A([Customer asks to cancel<br/>or return goods]) --> B[Customer Service<br/>receives request]
    B --> C[Agent enters original invoice,<br/>customer ID and reason code]
    C --> V{System checks:<br/>invoice exists?<br/>all fields filled?}
    V -- No --> C
    V -- Yes --> T{Value GBP 1,000<br/>or more?}
    T -- No --> D[Cancellation processed<br/>and credit issued]
    T -- Yes --> F[Routed to Finance Manager]
    F --> G{Approve?}
    G -- Yes --> D
    G -- No, with comment --> B
    D --> E[(Sales system)]
    E --> H[Daily dashboard: headline rate,<br/>everyday rate, reasons, watchlist]
    H --> I[Monthly review:<br/>Operations + Merchandising act<br/>on top reasons and watchlist]

    classDef new fill:#d6e8fb,stroke:#257de0,color:#1a1a1a
    class C,V,T,F,G,H,I new
```

**What changes**

| Pain point | Fix in the future state | Requirement |
|---|---|---|
| P1 No reason | Mandatory reason code | FR-01, FR-02 |
| P2 No link | Mandatory original invoice, validated | FR-03 |
| P3 No customer | Mandatory customer ID | FR-04 |
| P4 No approval | Finance approval at GBP 1,000+ | FR-05, FR-06 |
| P5 One mixed rate | Dashboard splits headline and everyday rates | FR-07 to FR-10 |
