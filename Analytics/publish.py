from pathlib import Path
import os,csv,shutil,json
root=Path(__file__).resolve().parent
if root.name=='Analytics':root=root.parent
os.chdir(root)
def save(name,s):
 p=Path(name);p.parent.mkdir(exist_ok=True,parents=True);p.write_text(s.strip()+'\n')
def read(n):return list(csv.DictReader(open('Data/'+n+'.csv')))
def usd(v):return '${:,.2f}'.format(float(v))
def table(cols,rows):return '| '+' | '.join(cols)+' |\n|'+'---|'*len(cols)+'\n'+''.join('| '+' | '.join(map(str,r))+' |\n' for r in rows)
sections="""Corporate Business Profile|BeautiUnlimited Salon & Spa LLC combines hair services, skincare, spa appointments and product retail. Each location has five budgeted positions. Ten operating positions exclude the founder. Both locations use the same catalog and distinct cost centers.|Catalog
Executive Leadership|Founder and owner Vannetta Haney sets pricing, staffing and capital policy. Managers present monthly profit, appointment use and unresolved close items. The owner reviews both sites together before approving hiring or distributions. An independent reviewer checks owner transactions.|Positions
Company History|Operations began March 9, 2016. LLC formation followed April 11, 2022. The 2016 partial year and the 2020 demand contraction affect comparisons. The ten-year review covers operations through December 2026.|Statements
Organizational Structure|BU001 directs BU002–BU005 at L1. BU006 directs BU007–BU010 at L2. Senior stylists supervise complex color and extensions. Stylists deliver core services and events. Estheticians manage treatment protocols. Coordinators verify arrivals, tenders and rebooking. Managers own staffing, counts and close review.|Positions
Business Operations|Before opening, the manager verifies equipment, sanitation, stock and provider availability. The coordinator confirms appointment length and price. Providers document completion and product usage. At close, reconcile receipts, refunds and drawer counts. Log unresolved differences by site and assign the next review date.|Appointments
Financial Management|Bridge gross sales to net by subtracting promotions and refunds. Deduct materials and loaded provider payroll for gross profit. Support payroll, occupancy, administration, marketing, maintenance and settlement costs reduce EBITDA. Straight-line depreciation reduces operating income. The budget includes no borrowing or entity-level income tax. Owner distributions reduce equity.|Statements
QuickBooks Accounting|Use a separate US QuickBooks Online sandbox for import checks. Enable locations L1 and L2 and classes Production, Retail and Operations. Match account names to the chart of accounts before importing. Reconcile each batch to a dated trial balance. Keep detail imports separate from summarized journals to prevent duplicate postings.|Journal
Advanced Excel Models|The master controls apply pricing, demand and operating cost factors to 130 periods. Volume is capped by available minutes. Incremental operating income flows to equity and cash. The baseline budget retains the source budget and working-capital policy. Review the balance check after changing any factor.|Monthly
Workforce Management|The shift runs Tuesday through Saturday, 09:00–18:00 with one unpaid hour. Providers reserve 45 minutes for setup and cleanup. PTO replaces a scheduled shift in February through November. Cross-train the desk and manager for coverage. Before a provider absence, reassign appointments only within qualified capacity or offer a different date.|Time
Payroll Administration|Managers earn annualized salary. Other positions accrue hourly pay, PTO and overtime. Pay 7.5% of fulfilled net services and 4% of net retail. Reverse the related incentive on refunds. A quarter-end bonus applies above 75% planning demand. Managers approve time first, the owner reviews payroll totals and an independent reviewer matches the liability release.|Payroll
Customer Management|Assign a unique site-prefixed ID before booking. Confirm price, treatment constraints and follow-up preference. A returning client had a completed appointment in the preceding year. Contact dissatisfied clients through approved channels within one operating day. Review recovery outcomes and repeat visits weekly.|Clients
Inventory Management|Use SKU, location and period to match purchases, issues and ending values. V01 supplies materials and retail stock. The inventory budget divides the reserve equally among 15 categories. Standard unit cost is a catalog reference. Reorder units cover one-third of recent volume plus 30% safety stock. Investigate differences before posting an adjustment.|Stock
Vendor Management|Request two quotes for new recurring purchases above $1,000. Compare delivered cost, minimum order, lead time and return terms. Verify payee changes independently. The receiving manager signs the count. Match the order, receipt and bill before approval. Review service issues quarterly and renew terms 30 days before expiry.|Procurement
Revenue Management|Identify the contract, promised services, consideration and standalone prices. Allocate bundles in proportion to standalone selling prices. Recognize service at completion and merchandise at transfer. Budgeted memberships and packages are fulfilled within the month. Gift issuance creates a liability. Redemption releases it against the delivered service. Tax stays outside revenue.|Recognition
Profitability Analysis|Compare net sales per chair hour after consumables and incentive expense. Allocate the remaining cost of each provider by time delivered. Retail has no separate appointment minutes. Reprice a service only after checking rebooking, return risk and lost capacity. Reconcile product-level allocations to payroll before relying on small differences.|Streams
Executive Dashboards|The year and period filters determine the displayed performance. The annual chart retains every month for context. Site comparison always shows both locations. Gross sales include discounts before deductions. Utilization divides aggregate booked minutes by available minutes. Ending cash uses the final month.|Statements
SQL Analytics|The schema describes a separate table for each CSV. Period and Site join operations and ledger summaries. Aggregate each source before joining to avoid multiplying entries. The review queries produce site margin, employee efficiency and service profit followed by exception-only tests.|Monthly
Python Analytics|The planning script uses a fixed starting value of 20160309 to produce consistent appointment, sales, payroll and double-entry records. The validation routine runs independent SQL checks in memory and exports management results. Execute inside a clean project copy with Data, Reports, Analytics and QuickBooks directories.|Sales
Business Intelligence|Use a calendar keyed by month and a location dimension keyed by Site. Connect both to Monthly and Payroll with one-to-many relationships. Use Positions for employee slicing and Catalog for SKU slicing. Keep statements at one selected grain to avoid adding annual and monthly totals.|Catalog
Internal Controls|Separate custody, entry, approval and reconciliation. Require the owner to approve purchases above $1,000 and payroll changes. Require receipts and business purpose for reimbursements. An independent reviewer tests duplicate IDs, refunds and owner transactions monthly. Record the exception, cause, correction, reviewer and retest date.|Reconciliation
Financial Reconciliation|Trace merchant charges less processing fees to deposits. Prior card and payable balances settle the next month. Match net pay plus unpaid payroll costs to loaded expense. Confirm checking plus savings equals closing cash. Escalate any unexplained cent difference before locking the period.|Reconciliation
Standard Operating Procedures|Open with a two-person count, log the starting float and test the terminal. Record tender against a receipt. Match reversals to the original ID and require a second approval. Close by reconciling each tender and securing cash. During an outage number offline tickets, reconcile restored entries once and mark each ticket posted.|Receipts
Business Process Automation|The reporting sequence validates coverage, unique transaction IDs, balanced journal entries and statement roll-forwards. Failed assertions stop publication. Use the same starting value for comparisons. Save each report version and document changes to assumptions before approving a revised budget.|Trial
Corporate Governance|The owner sets spending limits and reviews monthly exceptions. Site managers review schedules weekly. Restrict payroll and bank permissions by role. Require individual logins and quarterly access certification. Revoke departing staff access on separation. Retain approval records and test restore procedures each quarter.|Positions
Strategic Business Planning|Prioritize retention above 75% and stable contribution per hour. At sustained utilization above 90%, move suitable demand to quieter days before extending hours. Review retail attachment, provider training and premium mix quarterly. Release expansion capital only when the downside forecast covers payroll and occupancy.|Clients
Financial Modeling|Start with the budget figures. Base uses unit multipliers. Growth assumes price +5%, volume +2% and costs +2.5%. Downside uses price −4%, demand −10% and costs +4.5%. Preserve noncash charges, capital spending and owner draws. Monitor cash shortfalls even when book equity remains positive.|Monthly
Business Valuation|Use five years of projected sales growth at 5.5%, constant operating margin, 2.5% reinvestment and 1.8% depreciation. Free cash approximates income plus depreciation less reinvestment. Discount at 12% with 2.5% terminal growth. NPV and IRR exclude terminal proceeds. Simple payback uses average annual cash generation.|Assets
Risk Management|Review concentration in senior providers and supplier dependency monthly. Transfer bookings only to qualified staff. Isolate damaged stock, document returns and activate an alternate supplier when coverage falls below lead time. If cash drops below payroll needs, suspend discretionary purchases and distributions for review.|Inventory
Data Documentation|L1 and L2 are sites. BU001–BU010 identify positions. V01–V08 identify counterparties. S01–S15 identify revenue streams. A identifies an appointment, T a sales line, J a journal and PO an order. Period uses YYYY-MM. Amounts are US dollars. Minutes represent productive time. The data dictionary lists physical types and record counts.|Positions
Technology Integration|QuickBooks import CSVs use account names and site codes. Excel consumes the same business keys. GitHub tracks changes to reporting scripts, public reports and controls. Preserve the transaction ID across exports. Reject duplicate keys and unmatched site codes before reloading any period.|Journal
Location 1 Operations|BU001 reviews provider coverage, retail stock and close controls for L1. Route extension and bridal services to BU002, standard hair services to BU003 and skincare to BU004. BU005 coordinates the front desk. Compare sales per available minute and protect breaks on high-volume days.|Monthly
Location 2 Operations|BU006 directs L2 and reviews staffing against daily demand. BU007 handles specialist services. BU008 covers styling and events. BU009 manages spa services. BU010 reviews arrivals and collections. Offer available appointments here when the first site reaches capacity.|Monthly
Consolidated Financial Management|Add both locations for operating flows and same-date balances. Transfers between checking and savings have zero consolidated cash effect. The budget excludes sales between locations. Review the combined debt, working-capital requirement and planned distributions at the final period date.|Statements
Monthly Reporting 2016–2026|Each period includes both sites. Reconcile revenue to activity, commissions to line items, stock movements to purchases and net cash to the balance sheet. Compare budget to net sales, identify the two largest cost deviations and assign actions before release.|Monthly
Quarterly Reporting|Aggregate flows since quarter start. Carry the final balance sheet and the first opening balances. Review compensation, payroll liabilities and capital spending. Test five transactions per process plus all material exceptions. Record the proposed correction and obtain a separate review.|PaySummary
Annual Reporting|Reconcile twelve monthly periods except 2016, which starts in March. Confirm asset lives and closing inventory. Review prepaid, deferred and accrued balances. Reconcile distributions to owner equity. Carry earnings into the next opening equity balance and lock the approved version.|Statements
Employee Productivity|Review sales per paid hour, utilization, customer load and repeat demand. Evaluate managers on close accuracy and team coverage. Evaluate coordinators on booking quality and issue resolution. Pair each provider with a coach for one observed service quarterly. Document a development goal and follow up in 30 days.|Payroll
Accounting Procedures|Daily, match appointments to receipts and invoices. Weekly, reconcile settlements and the company card. At month end, accrue utilities, amortize insurance and record depreciation. Review customer and supplier aging. At quarter end, tie payroll. At year end, confirm equity and opening balances. Approve adjustments through a separate reviewer.|Journal
Quality Assurance|Compare each operational key with its parent register. Confirm both sites balance, bank and card movements clear and sales match employee incentives. Review differences at the cent level. Preserve the failing output, correct its source and rerun the test before marking it resolved.|Trial
Master Documentation|Begin with the interactive dashboard, then use the reporting tables for detail. The financial reports use budget projections. Maintain accounting records, filings and licensing documents separately. Use the release directory to locate validation results, schema, accounting files and operating data.|Statements"""
descriptions=["Salon services, retail sales and staffing","Owner and manager responsibilities","Business opening and LLC formation dates","Reporting relationships and staff duties","Opening, appointments and closing procedures","Sales, expenses, income and cash flow","QuickBooks account setup and import controls","Excel pricing, capacity and budget calculations","Shift schedules, paid leave and coverage","Pay rates, commissions, bonuses and approvals","Client booking, follow-up and retention","Stock levels, purchase orders and reorder quantities","Supplier selection, receiving and bill approvals","Service revenue, merchandise sales and gift balances","Service costs and profit by product","Dashboard filters, sales and appointment utilization","SQL tables and financial review queries","Python routines for appointments, payroll and journal entries","Power BI reporting tables and relationships","Purchase approvals, reimbursements and account controls","Card deposits, payroll and cash reconciliation","Cash handling, refunds and closing procedures","Reporting checks and publication procedures","Spending limits, account access and record retention","Client retention, staffing capacity and expansion","Pricing, demand and operating cost forecasts","Five-year cash flow and business valuation","Staff coverage, supplier risks and cash reserves","Account codes, staff IDs and data definitions","QuickBooks, Excel and GitHub file connections","Location 1 staffing, services and annual results","Location 2 staffing, services and annual results","Combined sales, earnings and cash balances","Monthly revenue, inventory and budget review","Quarterly financial and payroll review","Year-end closing and annual statements","Staff productivity, coaching and client retention","Daily, monthly and year-end accounting procedures","Sales, payroll and account reconciliation checks","Dashboard, accounting and reporting guide"]
links=[];manual=[];annual=[x for x in read('Statements') if x['Grain']=='Year']
for i,line in enumerate(sections.splitlines(),1):
 title,body,src=line.split('|');folder=f'{i:02}-'+title.replace(' ','-').replace('–','-')
 links.append(f'{i}. [{title}]({folder}/README.md)')
 report=''
 if i in (6,15,16,25,31,32,33,36):
  site={31:'L1',32:'L2'}.get(i,'All')
  report=table(['Year','Gross sales','Net revenue','EBITDA','Income','Cash'],[[x['Period']]+[usd(x[k]) for k in ['Gross','Revenue','EBITDA','NetIncome','Cash']] for x in annual if x['Site']==site])
 save(folder+'/README.md',f'# {title}\n\n**{descriptions[i-1]}**\n\n{body}\n\n{report}\n\n[Related data](../Data/{src}.csv) · [Business directory](../README.md)')
 manual.append('## '+title+'\n\n'+body)
save('Reports/Operations.md','# BeautiUnlimited Salon & Spa LLC\n\nCorporate operations manual • Planning\n\n'+'\n\n'.join(manual))
if not Path('README.md').exists():
 save('README.md','''# BeautiUnlimited Salon & Spa LLC
## Two-location financial projections
March 9, 2016 – December 31, 2026 • 130 months • 260 location reports • 1,300 individual payroll records

[Interactive dashboard](https://vhane-create.github.io/BeautiUnlimited-Business-Operations-2026/) · [Statements](Data/Statements.csv) · [Manual](Reports/Operations.md) · [Control results](Reports/QA.md) · [Dictionary](Reports/Dictionary.csv)

In the 2026 plan, gross sales reach $1,762,026 and net income reaches $369,919. Utilization reaches 91.2%, making provider capacity a key consideration for expansion. Budget projections are separate from the accounting ledger, payroll records and licensing documents.

### Operating architecture
```mermaid
flowchart TD
 A[Service and retail activity] --> B[Sales and inventory]
 A --> C[Time and incentives]
 B --> D[Accounting journal]
 C --> D
 D --> E[QuickBooks import files]
 D --> F[Excel reporting data]
 F --> G[Reconciliation]
 E --> G
 G --> H[GitHub reporting]
```

### Directory
'''+'\n'.join(links))
save('QuickBooks/README.md','''# QuickBooks Online • Import and reconciliation controls

1. Confirm the QuickBooks sandbox company and disable live feeds. Select US dollars and accrual reports. Set L1 and L2 as locations and Production, Retail and Operations as classes.
2. Compare Accounts.csv with default accounts. Map Number, Name, Type and DetailType. Use existing control accounts where required. Confirm local detail-type labels. Add vendors, customers and service or noninventory items in that order.
3. Import Invoices.csv and Bills.csv in separate sandbox batches where supported. Match dates as MM/DD/YYYY. Set the site per batch if location mapping is unavailable. Check the preview total against source amounts. Keep the same reference ID on retry.
4. JournalSample.csv contains December 2026 depreciation for both locations. Map JournalNo, JournalDate, AccountName, Debits, Credits and Description. Compare the two journals to the asset schedule. Do not combine a full summary journal with detail imports for the same activity.
5. Data/Journal.csv is the complete double-entry reference, including aggregate control accounts. AR and AP detail requires names. Use Receipts, Inventory and Payroll as reconciliation schedules. Purchase orders, class mapping and payroll objects may require forms in the sandbox. Do not send, pay or file sandbox documents.
6. Compare the sandbox trial balance for the imported subset against the same rows only. Archive the import result and investigate rejects before resubmission. These instructions cover sandbox imports only.''')
save('Analytics/measures.dax','''Gross Sales := SUM(Monthly[Gross])
Net Sales := SUM(Monthly[Revenue])
Gross Margin := DIVIDE(SUM(Monthly[GrossProfit]),[Net Sales])
Net Margin := DIVIDE(SUM(Monthly[NetIncome]),[Net Sales])
Utilization := DIVIDE(SUM(Monthly[Booked]),SUM(Monthly[Capacity]))
Ticket := DIVIDE([Net Sales],SUM(Monthly[Visits]))
Labor Share := DIVIDE(SUM(Payroll[Expense]),[Net Sales])
Sales Variance := [Net Sales]-SUM(Monthly[Budget])
Closing Cash := CALCULATE(SUM(Monthly[Cash]),Monthly[Period]=MAX(Monthly[Period]))''')
save('Analytics/Monthly.pq','''(Folder as text) as table =>
let
 Source = Csv.Document(File.Contents(Folder & "/Monthly.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
 Headers = Table.PromoteHeaders(Source,[PromoteAllScalars=true]),
 Typed = Table.TransformColumnTypes(Headers,List.Transform(List.Skip(Table.ColumnNames(Headers),4),each {_,type number}),"en-US"),
 Keyed = Table.AddColumn(Typed,"SitePeriod",each [Site]&"-"&[Period],type text),
 Checked = if Table.RowCount(Table.Distinct(Keyed,{"SitePeriod"}))=Table.RowCount(Keyed) then Keyed else error "Duplicate site period"
in Checked''')
save('Reports/Assumptions.md','''# Operating Budget Assumptions
The opening budget allocates $350,000 to each location. Opening capital finances early losses, $90,000 equipment per site and working capital. The 2020 demand factor falls from 69% to 59% and rebounds to 70% in 2021. Seasonal factors range from 0.93 to 1.055. Promotional pricing reduces the 2025 list basis by 1.5%, raising the 2026 growth comparison. Prices grow from 57% of catalog at 5.8% annually, with site multipliers of 1.012 and 0.988. No external economic series is used.

Five weekly shifts include one unpaid hour. The calendar includes all Tuesday–Saturday dates. The appointment engine limits a provider to 435 minutes daily. A target booking factor and discrete service lengths drive appointments. Retail attaches with probability 46%. The 600-client pool per site retains 82% of eligible IDs. Reported retention uses actual simulated visits.

Base hourly equivalents are $33, $25, $21, $22 and $19 in role order, scaled by 0.69 × 1.0378 raised to years since 2016. Manager pay uses 2,080 hours per year. Overtime adds 1.5 times hourly rate and a blended variable-pay premium. The first salary and fixed costs use active shift days over 23. Annual PTO is 80 hours for full years.

Planning withholding uses 11.5% federal before 2018 and 10.5% thereafter, 3.75% state before July 2017 and 4.95% thereafter. Social Security and Medicare use 6.2% and 1.45% on each side. Blended unemployment expense is 1.6% before 2022 and 1.2% afterward. Benefits move from 5.5% to 6.5% in 2021. These planning proxies omit individual elections, caps and filing adjustments.

The budget assumes an 8% merchandise tax rate. Card cost is 2.8%. Invoice and vendor balances clear the next month. The ledger uses monthly summarized entries and a continuous pre-close trial balance. Gift issues exceed redemptions by a small monthly reserve. Cash distributions are limited to 45% of positive income subject to checking liquidity. Monthly cash and stock are ending balances.

Monthly budget uses $72,500 per site scaled for price and demand. The five-year cash forecast assumes neutral incremental working capital. Valuation is indicative. The forecast excludes owner compensation beyond distributions, financing and personal tax. These choices materially affect reported margin.''')

save('QuickBooks/BatchReview.md','''# Journal controls
The QuickBooks sandbox contains 31 BU accounts. Match journal numbers within the target company before accepting a batch. Compare debit and credit totals to the 7,543-entry ledger. Keep entries in other companies separate. Avoid duplicate posting of invoices, bills and summary entries. Review balances by site and period before consolidation.''')
