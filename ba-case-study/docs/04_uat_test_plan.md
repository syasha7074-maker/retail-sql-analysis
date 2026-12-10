# UAT Test Plan: Returns & Cancellations

## 1. Purpose

Confirm, with business users, that the new cancellation process and returns dashboard meet the requirements in the [BRD](01_business_requirements.md) before go-live.

## 2. Scope

In scope: reason codes, original-invoice link, customer ID, approval routing, threshold control, the dashboard and the watchlist.
Out of scope: refund payments, warehouse restocking, website changes.

## 3. Approach

| Item | Plan |
|---|---|
| Testers | 2 Customer Service agents, 1 Finance Manager, 1 Operations analyst, 1 Merchandising user |
| Environment | UAT copy of the sales system with Dec 2009 – Nov 2011 data loaded |
| Duration | 5 business days |
| Defect tool | Shared tracker: ID, test case, steps, expected vs actual, severity, owner, status |
| Daily stand-up | 15 minutes: progress, blockers, new defects |

## 4. Entry criteria

- Build deployed to UAT and smoke-tested by IT
- Test data loaded and checked against the SQL results
- Testers trained (30-minute walkthrough)

## 5. Exit criteria

- 100% of Must test cases run
- No open Critical or High defects
- 95%+ of all test cases passed
- Sign-off from the Head of Operations and Finance Manager

## 6. Defect severity

| Severity | Meaning | Example |
|---|---|---|
| Critical | Blocks a core task, no workaround | Can't save any cancellation |
| High | Wrong result on a Must requirement | GBP 1,500 cancellation skips approval |
| Medium | Wrong result with a workaround | Filter resets when changing tabs |
| Low | Cosmetic | Label misspelled |

## 7. Test cases

| ID | Story | Scenario | Steps | Expected result | Priority |
|---|---|---|---|---|---|
| TC-01 | US-01 | Save without reason | Create cancellation, leave reason blank, save | Save blocked; reason field highlighted | Must |
| TC-02 | US-01 | Reason list content | Open reason drop-down | Exactly 7 listed options | Must |
| TC-03 | US-01 | "Other" without comment | Pick "Other", leave comment blank, save | System asks for a comment | Must |
| TC-04 | US-01 | "Other" with comment | Pick "Other", enter comment, save | Saved with reason and comment | Must |
| TC-05 | US-02 | Valid original invoice | Enter an existing invoice number, save | Saved; link stored | Must |
| TC-06 | US-02 | Invalid original invoice | Enter 999999, save | "Invoice not found"; save blocked | Must |
| TC-07 | US-03 | Missing customer ID | Leave customer ID blank, save | Save blocked | Must |
| TC-08 | US-04 | Exactly at threshold | Submit cancellation worth GBP 1,000.00 | Status "Pending approval"; no credit issued | Must |
| TC-09 | US-04 | Just below threshold | Submit cancellation worth GBP 999.99 | Processed with no approval | Must |
| TC-10 | US-04 | Well above threshold | Submit cancellation worth GBP 77,000 | Routed to Finance Manager | Must |
| TC-11 | US-05 | Approve | Finance approves a pending item | Credit issued; approver, date, time logged | Must |
| TC-12 | US-05 | Reject without comment | Finance rejects, no comment | System asks for a comment | Must |
| TC-13 | US-05 | Reject with comment | Finance rejects with comment | Returns to agent; comment visible | Must |
| TC-14 | US-06 | Threshold access | Log in as Customer Service, open settings | Threshold not visible or editable | Should |
| TC-15 | US-06 | Threshold change | Log in as Finance, change to GBP 1,500 | New threshold applies to the next submission | Should |
| TC-16 | US-07 | Year 2 headline rate | Open dashboard, select Dec 2010 – Nov 2011 | Headline rate 3.23% | Must |
| TC-17 | US-07 | Year 2 everyday rate | Same selection | Everyday rate 1.38% | Must |
| TC-18 | US-07 | January 2011 spike | Select Jan 2011 | Headline 13.65%; everyday 1.73% | Must |
| TC-19 | US-08 | Reasons breakdown | Create 3 test cancellations with different reasons; refresh | Each reason shows correct count and value | Should |
| TC-20 | US-09 | Watchlist contents | Open watchlist for Dec 2009 – Nov 2011 | White Cherry Lights 35.6% and Pink Cherry Lights 29.2% listed | Should |
| TC-21 | US-09 | Watchlist sales floor | Check a product under GBP 1,000 gross sales with a 20%+ rate | Not listed | Should |
| TC-22 | US-10 | Month filter | Filter to Jan 2011 | All visuals show Jan 2011 only | Could |
| TC-23 | US-11 | Daily refresh | Save a cancellation; open dashboard after 7:00 AM next day | Cancellation included | Must |
| TC-24 | US-12 | Entry time | Time 10 cancellations with a trained agent | Average added time 10 seconds or less | Should |

Expected values in TC-16 to TC-18 and TC-20 come from [`sql/returns_analysis.sql`](../sql/returns_analysis.sql), so the dashboard is tested against an independent calculation.

## 8. Sign-off

| Role | Name | Decision | Date |
|---|---|---|---|
| Head of Operations | | | |
| Finance Manager | | | |
