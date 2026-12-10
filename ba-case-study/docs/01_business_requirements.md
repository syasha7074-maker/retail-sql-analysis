# Business Requirements Document (BRD)
## Returns & Cancellations Reporting and Control

| | |
|---|---|
| **Project** | Returns & Cancellations Reporting and Control |
| **Business** | UK online gift wholesaler (public Online Retail II dataset) |
| **Author** | Yash Shimpi, Business Analyst |
| **Version** | 1.0 |
| **Status** | Draft for stakeholder review |

> **Case study note:** this is a self-initiated practice project. The data and every number in it are real (public Online Retail II dataset, Dec 2009 – Nov 2011). The stakeholders, their quotes and the review steps are simulated to show how a BA would run the project.

---

## 1. Background

The business sells giftware to wholesale and retail customers in 43 countries. When an order is cancelled or goods come back, the system records a cancellation invoice (invoice number starting with "C"). The business calls these "returns".

In the leadership report, the return rate rose from **2.56%** of gross sales in Year 1 to **3.23%** in Year 2. Leadership asked operations to cut returns, but nobody could say what was driving the increase.

## 2. Problem statement

The business cannot explain or control its return rate because:

1. **One headline number hides two different problems.** Everyday customer returns and rare, large cancelled bulk orders are mixed into one rate. 65 large cancellations (GBP 1,000+ each, 0.9% of cancellation invoices) carry **48.7%** of all value cancelled.
2. **The data can't say *why* goods come back.** The system captures **no reason code**, and cancellations are **not linked to the original order**. 352 cancellation lines (123 invoices) have no customer ID.
3. **Large cancellations need no approval.** A single cancelled order of 74,215 storage jars (GBP 77K) pushed January 2011's return rate to 13.65%.

## 3. Key finding from the current-state analysis

Separating the two problems changes the story:

| Measure | Year 1 | Year 2 | Change |
|---|---|---|---|
| Headline return rate (all cancellations) | 2.56% | 3.23% | Up 0.67 pts |
| Everyday return rate (excluding GBP 1,000+ cancellations) | 1.60% | 1.38% | **Down 0.22 pts** |

Everyday returns improved. The headline increase comes from a few large cancellations. The fix is different for each: approval controls for large cancellations, and product quality reviews for everyday returns. For example, White Cherry Lights had 35.6% of its sales value returned.

## 4. Business objectives

| ID | Objective | Measure of success |
|---|---|---|
| BO-1 | Report everyday returns and large cancellations separately | Both rates on the monthly report from month 1 |
| BO-2 | Know why goods are returned | 95%+ of new cancellation lines carry a reason code within 3 months |
| BO-3 | Control large cancellations | 100% of cancellations of GBP 1,000+ approved before processing |
| BO-4 | Act on product quality issues | Products with a return rate of 20%+ reviewed each month |

## 5. Scope

**In scope:** reason codes on cancellations; link to the original invoice; approval step for large cancellations; a monthly returns dashboard; a product return-rate watchlist.

**Out of scope:** refund payment processing; warehouse restocking; changes to the customer-facing website; customer credit policy.

## 6. Stakeholders

| Role | Interest | Involvement |
|---|---|---|
| Head of Operations (sponsor) | Lower, explainable return rate | Approves scope and sign-off |
| Customer Service Lead | Fast processing, simple reason codes | Requirements workshops, UAT |
| Finance Manager | Accurate revenue, control of large credits | Approval rules, UAT |
| Merchandising / Buying | Product quality issues | Watchlist requirements |
| IT / Data team | Feasible system changes | Technical review, build |

## 7. Requirements

### 7.1 Functional requirements

| ID | Requirement | Priority | Source |
|---|---|---|---|
| FR-01 | The system shall require a reason code on every cancellation line, chosen from a fixed list. | Must | Customer Service, Finance |
| FR-02 | The reason list shall include: damaged in transit, faulty or defective, wrong item sent, customer changed mind, duplicate order, pricing error, other (with comment). | Must | Customer Service workshop |
| FR-03 | The system shall require the original invoice number on every cancellation and check that it exists. | Must | Finance |
| FR-04 | The system shall require a customer ID on every cancellation. | Must | Data analysis (352 lines missing) |
| FR-05 | Cancellations of GBP 1,000 or more shall be routed to the Finance Manager for approval before processing. | Must | Finance |
| FR-06 | The approver shall be able to approve or reject with a comment; rejected requests return to Customer Service. | Must | Finance |
| FR-07 | The monthly dashboard shall show the headline rate, the everyday rate (excluding GBP 1,000+), and the large-cancellation value, by month. | Must | Head of Operations |
| FR-08 | The dashboard shall show return value and count by reason code. | Should | Head of Operations |
| FR-09 | The dashboard shall list products with a return rate of 20% or more (minimum GBP 1,000 gross sales) as a quality watchlist. | Should | Merchandising |
| FR-10 | Users shall be able to filter the dashboard by month, country and product. | Could | Customer Service |

### 7.2 Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | Dashboard data refreshes daily by 7:00 AM. |
| NFR-02 | Adding a reason code adds no more than 10 seconds to processing a cancellation. |
| NFR-03 | Only Finance can change the approval threshold (GBP 1,000). |
| NFR-04 | Every approval and rejection is logged with user, date and comment. |

## 8. Business rules

| ID | Rule |
|---|---|
| BR-01 | Return rate = value cancelled / gross sales for the same period. |
| BR-02 | A "large cancellation" is a cancellation invoice with a total value of GBP 1,000 or more. |
| BR-03 | Everyday return rate excludes large cancellations. |
| BR-04 | The watchlist includes only products with at least GBP 1,000 gross sales in the period, so small sellers don't flood it. |

## 9. Assumptions and constraints

- The source system can add mandatory fields to the cancellation screen (to be confirmed by IT).
- The GBP 1,000 threshold is a starting point. Finance will review it after 3 months.
- Historical cancellations can't get reason codes. Reason analysis starts from go-live.

## 10. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Staff pick "Other" to save time | Reason data is useless | Require a comment for "Other"; review "Other" share monthly (target below 10%) |
| Approvals slow down urgent cancellations | Customer complaints | Approval due within 1 business day; backup approver |
| Original invoice not known for older orders | Cancellation can't be saved | Allow "unknown" with a supervisor override, tracked on the dashboard |

## 11. Related documents

- [Process maps (current and future)](02_process_maps.md)
- [User stories](03_user_stories.md)
- [UAT test plan and test cases](04_uat_test_plan.md)
- [Requirements traceability matrix](05_traceability_matrix.md)
- [SQL analysis](../sql/returns_analysis.sql) and [dashboard](../dashboard.png)
