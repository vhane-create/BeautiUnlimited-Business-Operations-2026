# BeautiUnlimited Salon & Spa LLC

Corporate operations manual • Simulation

## Corporate Business Profile

BeautiUnlimited Salon & Spa LLC combines hair services, skincare, spa appointments and product retail. The planning unit is a five-person location. Ten operating positions exclude the founder. Both locations use the same catalog and distinct cost centers.

## Executive Leadership

Founder and owner Vannetta Haney sets pricing, staffing and capital policy. Managers present monthly profit, appointment use and unresolved close items. The owner reviews both sites together before approving hiring or distributions. An independent reviewer checks owner transactions.

## Company History

Operations began March 9, 2016. LLC formation followed April 11, 2022. The first modeled period starts on the operating date. The 2016 partial year and the 2020 demand contraction affect comparisons. The series models ten years of experience through December 2026.

## Organizational Structure

BU001 directs BU002–BU005 at L1. BU006 directs BU007–BU010 at L2. Senior stylists supervise complex color and extensions. Stylists deliver core services and events. Estheticians manage treatment protocols. Coordinators verify arrivals, tenders and rebooking. Managers own staffing, counts and close review.

## Business Operations

Before opening, the manager verifies equipment, sanitation, stock and provider availability. The coordinator confirms appointment length and price. Providers document completion and product usage. At close, reconcile receipts, refunds and drawer counts. Log unresolved differences by site and assign the next review date.

## Financial Management

Bridge gross sales to net by subtracting promotions and refunds. Deduct materials and loaded provider payroll for gross profit. Support payroll, occupancy, administration, marketing, maintenance and settlement costs reduce EBITDA. Straight-line depreciation reduces operating income. The case assumes no borrowing or entity income tax. Owner distributions reduce equity.

## QuickBooks Accounting

Use only an isolated US QuickBooks Online developer company. Enable locations L1 and L2 and classes Production, Retail and Operations. Resolve account names against the sandbox chart before importing. Reconcile each batch to a dated trial balance. Keep detail imports separate from summarized journals to prevent duplicate postings.

## Advanced Excel Models

The master controls apply pricing, demand and operating cost factors to 130 periods. Volume is capped by available minutes. Incremental operating income flows to equity and cash. The base case retains the source budget and working-capital policy. Review the balance check after changing any factor.

## Workforce Management

The shift runs Tuesday through Saturday, 09:00–18:00 with one unpaid hour. Providers reserve 45 minutes for setup and cleanup. PTO replaces a scheduled shift in February through November. Cross-train the desk and manager for coverage. Before a provider absence, reassign appointments only within qualified capacity or offer a different date.

## Payroll Administration

Managers earn annualized salary. Other positions accrue hourly pay, PTO and overtime. Pay 7.5% of fulfilled net services and 4% of net retail. Reverse the related incentive on refunds. A quarter-end bonus applies above 75% planning demand. Managers approve time first, the owner reviews payroll totals and an independent reviewer matches the liability release.

## Customer Management

Assign a unique site-prefixed ID before booking. Confirm price, treatment constraints and follow-up preference. A returning client had a completed appointment in the preceding year. Contact dissatisfied clients through approved channels within one operating day. Review recovery outcomes and repeat visits weekly.

## Inventory Management

Use SKU, location and period to match purchases, issues and ending values. V01 supplies materials and retail stock. The model allocates the dollar reserve equally across 15 categories. Standard unit cost is a catalog reference. Reorder units cover one-third of recent volume plus 30% safety stock. Investigate differences before posting an adjustment.

## Vendor Management

Request two quotes for new recurring purchases above $1,000. Compare delivered cost, minimum order, lead time and return terms. Verify payee changes independently. The receiving manager signs the count. Match the order, receipt and bill before approval. Review service issues quarterly and renew terms 30 days before expiry.

## Revenue Management

Identify the contract, promised services, consideration and standalone prices. Allocate bundles in proportion to standalone selling prices. Recognize service at completion and merchandise at transfer. Modeled memberships and packages are fulfilled within the month. Gift issuance creates a liability. Redemption releases it against the delivered service. Tax stays outside revenue.

## Profitability Analysis

Compare net sales per chair hour after consumables and incentive expense. Allocate the remaining cost of each provider by time delivered. Retail has no separate appointment minutes. Reprice a service only after checking rebooking, return risk and lost capacity. Reconcile product-level allocations to payroll before relying on small differences.

## Executive Dashboards

The year and period filters determine the displayed performance. The annual chart retains every month for context. Site comparison always shows both locations. Gross sales include discounts before deductions. Utilization divides aggregate booked minutes by available minutes. Ending cash uses the final month.

## SQL Analytics

The schema describes a separate table for each CSV. Period and Site join operations and ledger summaries. Aggregate each source before joining to avoid multiplying entries. The review queries produce site margin, employee efficiency and service profit followed by exception-only tests.

## Python Analytics

The deterministic generator uses seed 20160309. It creates daily appointments, sales lines, payroll and paired accounting entries. The validation routine runs independent SQL checks in memory and exports management results. Execute inside a clean project copy with Data, Reports, Analytics and QuickBooks directories.

## Business Intelligence

Use a calendar keyed by month and a location dimension keyed by Site. Connect both to Monthly and Payroll with one-to-many relationships. Use Positions for employee slicing and Catalog for SKU slicing. Keep statements at one selected grain to avoid adding annual and monthly totals.

## Internal Controls

Separate custody, entry, approval and reconciliation. Require the owner to approve purchases above $1,000 and payroll changes. Require receipts and business purpose for reimbursements. An independent reviewer tests duplicate IDs, refunds and owner transactions monthly. Record the exception, cause, correction, reviewer and retest date.

## Financial Reconciliation

Trace merchant charges less processing fees to deposits. Prior card and payable balances settle the next month. Match net pay plus unpaid payroll costs to loaded expense. Confirm checking plus savings equals closing cash. Escalate any unexplained cent difference before locking the period.

## Standard Operating Procedures

Open with a two-person count, log the starting float and test the terminal. Record tender against a receipt. Match reversals to the original ID and require a second approval. Close by reconciling each tender and securing cash. During an outage number offline tickets, reconcile restored entries once and mark each ticket posted.

## Business Process Automation

The reporting sequence validates coverage, unique transaction IDs, balanced journal entries and statement roll-forwards. Failed assertions stop publication. Rebuild from the same seed for comparison, retain a versioned output and document assumption changes before approving a new baseline.

## Corporate Governance

The owner sets spending limits and reviews monthly exceptions. Site managers review schedules weekly. Restrict payroll and bank permissions by role. Require individual logins and quarterly access certification. Revoke departing staff access on separation. Retain approval records and test restore procedures each quarter.

## Strategic Business Planning

Prioritize retention above 75% and stable contribution per hour. At sustained utilization above 90%, move suitable demand to quieter days before extending hours. Review retail attachment, provider training and premium mix quarterly. Release expansion capital only when the downside forecast covers payroll and occupancy.

## Financial Modeling

Start with posted simulation amounts. Base uses unit multipliers. Growth assumes price +5%, volume +2% and costs +2.5%. Downside uses price −4%, demand −10% and costs +4.5%. Preserve noncash charges, capital spending and owner draws. Monitor cash shortfalls even when book equity remains positive.

## Business Valuation

Use five years of modeled sales growth at 5.5%, constant operating margin, 2.5% reinvestment and 1.8% depreciation. Free cash approximates income plus depreciation less reinvestment. Discount at 12% with 2.5% terminal growth. NPV and IRR exclude terminal proceeds. Simple payback uses average annual cash generation.

## Risk Management

Review concentration in senior providers and supplier dependency monthly. Transfer bookings only to qualified staff. Isolate damaged stock, document returns and activate an alternate supplier when coverage falls below lead time. If cash drops below payroll needs, suspend discretionary purchases and distributions for review.

## Data Documentation

L1 and L2 are sites. BU001–BU010 identify positions. V01–V08 identify counterparties. S01–S15 identify revenue streams. A identifies an appointment, T a sales line, J a journal and PO an order. Period uses YYYY-MM. Amounts are US dollars. Minutes represent productive time. The data dictionary lists physical types and record counts.

## Technology Integration

QuickBooks development CSVs use account names and site codes. Excel consumes the same business keys. GitHub stores versioned simulation code, public reports and controls. Preserve the transaction ID across exports. Reject duplicate keys and unmatched site codes before reloading any period.

## Location 1 Operations

BU001 reviews provider coverage, retail stock and close controls for L1. Route extension and bridal services to BU002, standard hair services to BU003 and skincare to BU004. BU005 coordinates the front desk. Compare sales per available minute and protect breaks on high-volume days.

## Location 2 Operations

BU006 directs L2 and reviews staffing against daily demand. BU007 handles specialist services. BU008 covers styling and events. BU009 manages spa services. BU010 reviews arrivals and collections. Offer available appointments here when the first site reaches capacity.

## Consolidated Financial Management

Add both locations for operating flows and same-date balances. Transfers between checking and savings have zero consolidated cash effect. No intersite trading is modeled. Review the combined debt, working-capital requirement and planned distributions at the final period date.

## Monthly Reporting 2016–2026

Each period includes both sites. Reconcile revenue to activity, commissions to line items, stock movements to purchases and net cash to the balance sheet. Compare budget to net sales, identify the two largest cost deviations and assign actions before release.

## Quarterly Reporting

Aggregate flows since quarter start. Carry the final balance sheet and the first opening balances. Review compensation, payroll liabilities and capital spending. Test five transactions per process plus all material exceptions. Record the proposed correction and obtain a separate review.

## Annual Reporting

Reconcile twelve monthly periods except 2016, which starts in March. Confirm asset lives and closing inventory. Review prepaid, deferred and accrued balances. Reconcile distributions to owner equity. Carry earnings into the next opening equity balance and lock the approved version.

## Employee Productivity

Review sales per paid hour, utilization, customer load and repeat demand. Evaluate managers on close accuracy and team coverage. Evaluate coordinators on booking quality and issue resolution. Pair each provider with a coach for one observed service quarterly. Document a development goal and follow up in 30 days.

## Accounting Procedures

Daily, match appointments to receipts and invoices. Weekly, reconcile settlements and the company card. At month end, accrue utilities, amortize insurance and record depreciation. Review customer and supplier aging. At quarter end, tie payroll. At year end, confirm equity and opening balances. Approve adjustments through a separate reviewer.

## Quality Assurance

Compare each operational key with its parent register. Confirm both sites balance, bank and card movements clear and sales match employee incentives. Review differences at the cent level. Preserve the failing output, correct its source and rerun the test before marking it resolved.

## Master Documentation

Begin with the interactive dashboard, then use the reporting tables for detail. The financial case is a generated planning environment. Keep production systems, filings and licensing evidence outside the project. Use the release directory to locate validation results, schema, accounting files and operating data.
