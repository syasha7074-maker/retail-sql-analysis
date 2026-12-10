# Requirements Traceability Matrix (RTM)

Every requirement traces back to a business objective and forward to a user story and test cases, so nothing is built without a reason and nothing ships untested.

| Requirement | Objective | Pain point | User story | Test cases | Priority |
|---|---|---|---|---|---|
| FR-01 Reason code required | BO-2 | P1 | US-01 | TC-01, TC-03, TC-04 | Must |
| FR-02 Fixed reason list | BO-2 | P1 | US-01 | TC-02 | Must |
| FR-03 Original invoice required and validated | BO-2 | P2 | US-02 | TC-05, TC-06 | Must |
| FR-04 Customer ID required | BO-2 | P3 | US-03 | TC-07 | Must |
| FR-05 Approval at GBP 1,000+ | BO-3 | P4 | US-04 | TC-08, TC-09, TC-10 | Must |
| FR-06 Approve / reject with comment | BO-3 | P4 | US-05 | TC-11, TC-12, TC-13 | Must |
| FR-07 Headline and everyday rates | BO-1 | P5 | US-07 | TC-16, TC-17, TC-18 | Must |
| FR-08 Returns by reason | BO-2 | P1 | US-08 | TC-19 | Should |
| FR-09 Quality watchlist | BO-4 | P5 | US-09 | TC-20, TC-21 | Should |
| FR-10 Filters | BO-1 | P5 | US-10 | TC-22 | Could |
| NFR-01 Daily refresh by 7:00 AM | BO-1 | P5 | US-11 | TC-23 | Must |
| NFR-02 Entry adds 10 seconds or less | BO-2 | P1 | US-12 | TC-24 | Should |
| NFR-03 Only Finance changes threshold | BO-3 | P4 | US-06 | TC-14, TC-15 | Should |
| NFR-04 Approvals logged | BO-3 | P4 | US-05 | TC-11 | Must |

**Coverage:** 14 of 14 requirements trace to at least one user story and one test case.
