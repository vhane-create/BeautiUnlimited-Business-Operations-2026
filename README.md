![BeautiUnlimited Salon & Spa LLC • Business Operations • Springfield, Missouri and Springfield, Illinois](brand-banner.svg)

<p align="center">
<a href="#salon-portfolio"><b>Salon portfolio</b></a>　 ·　 <a href="#data-licensing-proposal"><b>Data licensing</b></a>　 ·　 <a href="#settlement-review"><b>Sample task</b></a>　 ·　 <a href="#rl-pilot"><b>RL pilot</b></a>　 ·　 <a href="https://vhane-create.github.io/BeautiUnlimited-Business-Operations-2026/"><b>Open dashboard ↗</b></a>
</p>

## Salon portfolio

**Vannetta Haney　 /　 Owner & stylist　 /　 Since 2016**

I specialize in natural hair, custom color and loc work, from starting new locs to attaching, reattaching and repairing existing ones.

### Signature color work

**Purple & silver　 /　 Balayage**  
I paired purple and silver using hand-painted highlights for a soft transition between the two shades.

**Orange & black　 /　 Mohawk cut and color**  
I cut and colored this mohawk to bring out its shape with the contrast between bright orange and black.

**Color correction　 /　 Locs**  
I work with existing color on locs to correct uneven tones.

**Blue ombré　 /　 Braids**  
I blended blue into silver along the length of the braids.

### Locs and protective styles

| Specialty | Services |
|---|---|
| Locs | Starter locs, instant locs, attachments, reattachments, repairs and wicks |
| Braids and twists | Braiding, goddess passion twists and butterfly locs |
| Natural hair | Natural styling and silk presses |

---

## Data licensing proposal

**From appointment to bank deposit**  
BeautiUnlimited proposes a paid pilot to evaluate how software handles a salon visit across scheduling, inventory and accounting. A single refund can affect a provider’s commission, a customer’s balance and the deposit a manager expects at closing.

> **Two locations　 ·　 45 task types　 ·　 11,700 generated evaluation cases**  
> The sample below shows how an apparently small difference can hide two separate settlement errors.

**Proposed scope for Begun** · March 9, 2016 through December 18, 2026, with partial opening and closing months. The dates describe the periods represented in purpose-built, synthetic operating data. Historical licensing eligibility remains unverified. Workforce positions describe staffing scenarios. The continuing budget below is outside the licensing scope.

<details>
<summary><strong>Explore the four operating workflows</strong></summary>

| Workflow | Records to compare | Review question |
|---|---|---|
| Booking and staffing | Visit, service duration, provider shift and location | Can the provider complete the service before a protected break? |
| Sales and collections | Receipt, invoice, payment and credit | Did a payment settle an invoice without counting the sale twice? |
| Purchasing and inventory | Order, supplier bill, stock received and supplies used | Which location needs replenishment after outstanding orders are considered? |
| Merchant settlements | Card batch, refunds, fees and deposit | Which deposits require investigation before closing the month? |

</details>

### Commercial evaluation scope

The proposed pilot tests whether a buyer’s system can follow a sale through collection, a return and final settlement across two locations. Location-level checks expose errors that disappear in a combined total.

| Development register through December 18, 2026 | Workflow records |
|---|---:|
| Springfield, Missouri | 61,270 |
| Springfield, Illinois | 59,912 |
| **Combined** | **121,182** |

These counts cover generated workflow records, including nonposting purchase orders. They measure the source register, not historical transaction volume or completed QuickBooks imports.

**Record linkage.** All 10,166 records with a parent reference matched an existing source record at the same location, dated on or before the dependent record. This check establishes linkage. Payment accuracy and tax treatment require separate tests.

**Proposed first delivery.** A two-location settlement extract with a field dictionary, linkage rules and independently scored exceptions. We request a paid evaluation fee and a separate commercial license offer specifying permitted uses, term, renewal and redistribution rights.

[View the runnable settlement review](settlement_review.py) · Python 3 · Four synthetic batches · Offline, read-only

## Settlement review

For each independent synthetic batch, subtract refunds and fees from card sales. Compare the result with the reported deposit. All amounts are in USD.

| Batch | Site | Card sales | Refunds | Fees | Reported deposit |
|---|---|---:|---:|---:|---:|
| S01 | MO | 1,250.00 | 50.00 | 33.60 | 1,166.40 |
| S02 | IL | 980.00 | 0.00 | 27.44 | 952.56 |
| S03 | MO | 825.00 | 25.00 | 22.40 | 802.60 |
| S04 | IL | 640.00 | 15.00 | 17.50 | 590.00 |

<details>
<summary>Check the results and review criteria</summary>

S01 and S02 balance. S03 is $25.00 above the expected $777.60. S04 is $17.50 below the expected $607.50. The combined difference of $7.50 hides two exceptions. Review the refund on S03 and the fee on S04 against the processor statements before making any adjustment.

A passing response calculates all four deposits to the cent, identifies both exceptions by site and leaves unresolved entries unchanged.

</details>

### Proposed pilot and commercial terms

We propose delivering a limited, versioned data extract, field definitions, a record of how the data was created and separate validation checks. Reviewers could test record linkage, missing values, duplicate detection and reconciliation by location. Customer and employee identities, credentials and private accounting exports are excluded.

We invite a written licensing offer covering permitted uses, compensation, retention, redistribution and acceptance criteria. Any historical extract would require separate source verification, rights review and agreement on privacy controls.

## RL pilot

**Phase two　 /　 Reinforcement learning and revenue sharing**

The internal evaluation library covers **45 task types and 11,700 generated cases**. Internal checks exercised scoring, retries, invalid answers, session resets and database recovery. These checks measure software behavior. Independent performance evaluation remains open.

A follow-on pilot could score whether an agent finds both settlement errors, requests the right evidence and avoids duplicate postings. We propose agreeing on held-out cases, expert review, revenue sharing and reporting terms before commercial deployment.

---

## Internal planning coverage

**March 2016 – December 2027** · 142 months · 284 location periods

Springfield, Missouri and Springfield, Illinois each have five full-time planning positions and one regular part-time nail technician. The owner and executive director manages both locations separately.

| Period | Months | Location months | Workforce months | Classification |
|---|---:|---:|---:|---|
| March 2016 – December 2026 | 130 | 260 | 1,560 | Expanded pro forma comparison |
| January – December 2027 | 12 | 24 | 144 | Continuing budget |
| Combined | 142 | 284 | 1,704 | Planning |

The ten-position baseline remains available for comparison. The twelve-position analysis adds nail service capacity, payroll, supplies, processing costs and executive travel. The 2027 budget uses original closing balances and excludes the retrospective adjustment from opening cash.

<details>
<summary><strong>View annual coverage by reporting period</strong></summary>

| Year | Months | Locations | Workforce months | Reporting scope |
|---|---:|---:|---:|---|
| 2016 | 10 | 2 | 120 | March–December |
| 2017 | 12 | 2 | 144 | January–December |
| 2018 | 12 | 2 | 144 | January–December |
| 2019 | 12 | 2 | 144 | January–December |
| 2020 | 12 | 2 | 144 | January–December |
| 2021 | 12 | 2 | 144 | January–December |
| 2022 | 12 | 2 | 144 | January–December |
| 2023 | 12 | 2 | 144 | January–December |
| 2024 | 12 | 2 | 144 | January–December |
| 2025 | 12 | 2 | 144 | January–December |
| 2026 | 12 | 2 | 144 | January–December |
| 2027 | 12 | 2 | 144 | Annual budget |

The two part-time schedules run Thursday through Saturday from 10 AM to 4 PM Central. Owner travel requires approval. Development data and budget scenarios are separate from historical accounting evidence.

---

</details>

<details>
<summary><strong>Explore the archived ten-position baseline and operating architecture</strong></summary>

# BeautiUnlimited Salon & Spa LLC
## Two-Location Pro Forma Financial Overview
March 9, 2016 – December 31, 2026 • 130 months • 260 location reports • 1,300 individual payroll records

[Interactive dashboard](https://vhane-create.github.io/BeautiUnlimited-Business-Operations-2026/) · [Statements](Data/Statements.csv) · [Manual](Reports/Operations.md) · [Control results](Reports/QA.md) · [Dictionary](Reports/Dictionary.csv)

In the 2026 plan, gross sales reach $1,762,026 and net income reaches $369,919. Utilization reaches 91.2%, making provider capacity a key consideration for expansion. The pro forma analysis is isolated from production books, official payroll and licensing records.

### Operating architecture
```mermaid
flowchart TD
 A[Service and retail activity] --> B[Sales and inventory]
 A --> C[Time and incentives]
 B --> D[Accounting journal]
 C --> D
 D --> E[QuickBooks development files]
 D --> F[Excel reporting data]
 F --> G[Reconciliation]
 E --> G
 G --> H[GitHub reporting]
```

</details>

## Directory

<details>
<summary><strong>Browse all 40 project folders</strong></summary>
1. [Corporate Business Profile](01-Corporate-Business-Profile/README.md)
2. [Executive Leadership](02-Executive-Leadership/README.md)
3. [Company History](03-Company-History/README.md)
4. [Organizational Structure](04-Organizational-Structure/README.md)
5. [Business Operations](05-Business-Operations/README.md)
6. [Financial Management](06-Financial-Management/README.md)
7. [QuickBooks Accounting](07-QuickBooks-Accounting/README.md)
8. [Advanced Excel Models](08-Advanced-Excel-Models/README.md)
9. [Workforce Management](09-Workforce-Management/README.md)
10. [Payroll Administration](10-Payroll-Administration/README.md)
11. [Customer Management](11-Customer-Management/README.md)
12. [Inventory Management](12-Inventory-Management/README.md)
13. [Vendor Management](13-Vendor-Management/README.md)
14. [Revenue Management](14-Revenue-Management/README.md)
15. [Profitability Analysis](15-Profitability-Analysis/README.md)
16. [Executive Dashboards](16-Executive-Dashboards/README.md)
17. [SQL Analytics](17-SQL-Analytics/README.md)
18. [Python Analytics](18-Python-Analytics/README.md)
19. [Business Intelligence](19-Business-Intelligence/README.md)
20. [Internal Controls](20-Internal-Controls/README.md)
21. [Financial Reconciliation](21-Financial-Reconciliation/README.md)
22. [Standard Operating Procedures](22-Standard-Operating-Procedures/README.md)
23. [Business Process Automation](23-Business-Process-Automation/README.md)
24. [Corporate Governance](24-Corporate-Governance/README.md)
25. [Strategic Business Planning](25-Strategic-Business-Planning/README.md)
26. [Financial Modeling](26-Financial-Modeling/README.md)
27. [Business Valuation](27-Business-Valuation/README.md)
28. [Risk Management](28-Risk-Management/README.md)
29. [Data Documentation](29-Data-Documentation/README.md)
30. [Technology Integration](30-Technology-Integration/README.md)
31. [Location 1 Operations](31-Location-1-Operations/README.md)
32. [Location 2 Operations](32-Location-2-Operations/README.md)
33. [Consolidated Financial Management](33-Consolidated-Financial-Management/README.md)
34. [Monthly Reporting 2016–2026](34-Monthly-Reporting-2016-2026/README.md)
35. [Quarterly Reporting](35-Quarterly-Reporting/README.md)
36. [Annual Reporting](36-Annual-Reporting/README.md)
37. [Employee Productivity](37-Employee-Productivity/README.md)
38. [Accounting Procedures](38-Accounting-Procedures/README.md)
39. [Quality Assurance](39-Quality-Assurance/README.md)
40. [Master Documentation](40-Master-Documentation/README.md)


</details>
