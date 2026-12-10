# Business Analyst Case Study: Returns & Cancellations

An end-to-end business analysis project: from a vague leadership question ("why are returns going up?") to data analysis, requirements, process redesign, user stories, a UAT plan and traceability.

> **About this project:** a self-initiated practice case study by Yash Shimpi. The data and every number are real: the public [Online Retail II dataset](https://archive.ics.uci.edu/dataset/502/online+retail+ii) (UCI), a UK online gift wholesaler, Dec 2009 – Nov 2011. The stakeholders and their input are simulated to show how a BA would run the project.

![Returns dashboard](dashboard.png)

## The business question

Leadership saw the return rate rise from **2.56%** to **3.23%** of gross sales and asked operations to cut returns. Nobody could explain the increase.

## What the analysis found

1. **The headline rate hid two different problems.** Excluding large cancellations (GBP 1,000+), the everyday return rate actually **fell from 1.60% to 1.38%**.
2. **65 large cancellations** (0.9% of cancellation invoices) carried **48.7%** of all value cancelled. One cancelled bulk order of 74,215 storage jars (GBP 77K) pushed January 2011 to 13.65%.
3. **A few products have a quality problem.** White Cherry Lights had 35.6% of its sales value returned, and Pink Cherry Lights 29.2%.
4. **The data can't explain why goods come back.** No reason codes, no link to the original order, and 352 cancellation lines with no customer ID.

## What I recommended

- **Report two rates, not one:** headline and everyday.
- **Require a reason code, the original invoice and a customer ID** on every cancellation.
- **Route cancellations of GBP 1,000+ to Finance for approval.**
- **Add a monthly product watchlist** for return rates of 20% or more.

## Deliverables

| # | Document | What it shows |
|---|---|---|
| 1 | [Business Requirements Document](docs/01_business_requirements.md) | Problem, objectives, scope, stakeholders, 10 functional and 4 non-functional requirements, business rules, risks |
| 2 | [Process maps](docs/02_process_maps.md) | Current vs future process, pain points tied to data evidence |
| 3 | [User stories](docs/03_user_stories.md) | 12 stories in 3 epics, with Given / When / Then acceptance criteria |
| 4 | [UAT test plan](docs/04_uat_test_plan.md) | Entry and exit criteria, defect severity, 24 test cases |
| 5 | [Traceability matrix](docs/05_traceability_matrix.md) | Every requirement traced to an objective, a story and tests |
| 6 | [SQL analysis](sql/returns_analysis.sql) and [results](results/) | 5 queries behind every number above |
| 7 | [Dashboard](dashboard.png) | One-page summary for leadership |

## How to run it

1. In the repo root, run `python build_db.py` then `python run_analysis.py` (builds `retail.db` and its `sales` / `returns` views).
2. In this folder, `python run_analysis.py ../retail.db` writes the CSVs to `results/`.
3. `python make_dashboard.py` writes `dashboard.png`.

## Skills shown

Requirements gathering and documentation · process mapping · user stories and acceptance criteria · UAT planning and test case design · requirements traceability · SQL (CTEs, aggregation) · data validation · dashboard design · stakeholder communication
