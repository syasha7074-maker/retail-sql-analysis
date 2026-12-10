# User Stories: Returns & Cancellations

Format: *As a [role], I want [goal], so that [benefit].* Acceptance criteria use Given / When / Then.

## Epic 1: Capture the right data on every cancellation

**US-01: Reason code** (FR-01, FR-02) | Must
As a **Customer Service agent**, I want to pick a reason from a short list when I create a cancellation, so that the business knows why goods come back.
- **Given** I am creating a cancellation, **when** I try to save without a reason, **then** the system blocks the save and highlights the reason field.
- **Given** the reason list, **then** it shows exactly 7 options: damaged in transit, faulty or defective, wrong item sent, customer changed mind, duplicate order, pricing error, other.
- **Given** I pick "Other", **when** I save without a comment, **then** the system asks for a comment.

**US-02: Link to the original order** (FR-03) | Must
As a **Finance Manager**, I want every cancellation linked to its original invoice, so that I can match credits to sales.
- **Given** I enter an original invoice number that exists, **when** I save, **then** the link is stored.
- **Given** I enter a number that doesn't exist, **when** I save, **then** I see "Invoice not found" and cannot save.

**US-03: Customer ID** (FR-04) | Must
As a **Data Analyst**, I want a customer ID on every cancellation, so that I can analyze returns by customer.
- **Given** the customer ID is blank, **when** I save, **then** the system blocks the save.

## Epic 2: Control large cancellations

**US-04: Approval routing** (FR-05) | Must
As a **Finance Manager**, I want cancellations of GBP 1,000 or more sent to me before they're processed, so that large credits are checked.
- **Given** a cancellation worth GBP 1,000.00 or more, **when** the agent submits it, **then** its status is "Pending approval" and no credit is issued.
- **Given** a cancellation worth GBP 999.99, **when** submitted, **then** it is processed with no approval.

**US-05: Approve or reject** (FR-06, NFR-04) | Must
As a **Finance Manager**, I want to approve or reject with a comment, so that the agent knows what to do next.
- **Given** a pending cancellation, **when** I approve it, **then** the credit is issued and my name, date and time are logged.
- **Given** a pending cancellation, **when** I reject it without a comment, **then** the system asks for a comment.
- **Given** I reject it with a comment, **then** it returns to the agent with my comment shown.

**US-06: Threshold control** (NFR-03) | Should
As a **Finance Manager**, I want to be the only role that can change the GBP 1,000 threshold, so that the control can't be bypassed.
- **Given** I am a Customer Service user, **when** I open settings, **then** I can't see or edit the threshold.

## Epic 3: Report and act on returns

**US-07: Two rates, not one** (FR-07) | Must
As the **Head of Operations**, I want the headline and everyday return rates side by side each month, so that I can tell a bulk-order problem from an everyday one.
- **Given** the dashboard, **then** it shows headline rate, everyday rate and large-cancellation value for each month.
- **Given** the history from Dec 2010 to Nov 2011, **then** the Year 2 rates match the SQL results: 3.23% headline and 1.38% everyday.

**US-08: Returns by reason** (FR-08) | Should
As the **Head of Operations**, I want to see return value and count by reason, so that I fix the biggest cause first.
- **Given** cancellations with reason codes, **then** the dashboard shows value and count per reason, sorted by value.

**US-09: Quality watchlist** (FR-09) | Should
As a **Merchandising Manager**, I want a list of products with a return rate of 20% or more, so that I can review quality with suppliers.
- **Given** a product with GBP 1,000+ gross sales and a 20%+ return rate, **then** it appears on the watchlist.
- **Given** the current data, **then** White Cherry Lights (35.6%) and Pink Cherry Lights (29.2%) appear.

**US-10: Filters** (FR-10) | Could
As a **Customer Service Lead**, I want to filter by month, country and product, so that I can look into a specific spike.
- **Given** I filter to January 2011, **then** every chart and table shows January 2011 only.

**US-11: Daily refresh** (NFR-01) | Must
As a **dashboard user**, I want data refreshed by 7:00 AM each day, so that I start the day with yesterday's numbers.
- **Given** a cancellation saved yesterday, **when** I open the dashboard after 7:00 AM, **then** it is included.

**US-12: Fast entry** (NFR-02) | Should
As a **Customer Service agent**, I want the new fields to add no more than 10 seconds per cancellation, so that I'm not slowed down.
- **Given** a trained agent, **when** timed on 10 cancellations, **then** the average added time is 10 seconds or less.
