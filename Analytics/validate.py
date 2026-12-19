from pathlib import Path
import csv,sqlite3,os,json
from collections import defaultdict
os.chdir(Path(__file__).resolve().parents[1])
db=sqlite3.connect(':memory:')
schema=[];dictionary=[];count=0
for path in sorted(Path('Data').glob('*.csv')):
 with path.open() as f:
  r=csv.reader(f);cols=next(r);rows=list(r)
 def numeric(v):
  try:float(v);return True
  except:return False
 types=['REAL' if all(numeric(row[i]) for row in rows if row[i]) and c not in ['Period','Account'] else 'TEXT' for i,c in enumerate(cols)]
 stmt='CREATE TABLE "'+path.stem+'" ('+', '.join('"'+k+'" '+t for k,t in zip(cols,types))+');'
 db.execute(stmt);schema.append(stmt);db.executemany('INSERT INTO "'+path.stem+'" VALUES ('+','.join(['?']*len(cols))+')',rows)
 dictionary.extend([[path.stem,k,t,len(rows)] for k,t in zip(cols,types)])
Path('Analytics/schema.sql').write_text('\n'.join(schema))
with open('Reports/Dictionary.csv','w') as f:csv.writer(f).writerows([['Dataset','Field','Type','Rows']]+dictionary)
tests={
'Coverage':'select count(*) from Monthly having count(*)<>260 or count(distinct Period)<>130 or count(distinct Site||Period)<>260',
'Seats':'select Period from Payroll group by Period having count(*)<>10 or count(distinct Employee)<>10',
'Payroll totals':'select Site,Period from Payroll join Monthly using(Site,Period) group by Site,Period having abs(sum(Expense)-Direct-Support)>.005',
'Payroll deductions':'select Employee from Payroll where abs(Gross-Federal-State-SS-Medicare-NetPay)>.005 or abs(Gross+SS+Medicare+Benefits+Unemployment-Expense)>.005',
'Commissions':'select Employee,Period from Sales join (select Employee,Period,Commission as paid from Payroll) using(Employee,Period) group by Employee,Period having abs(sum(Commission)-paid)>.005',
'Capacity':'select Employee from Time where BookedMin>AvailableMin',
'Inventory':'select SKU from Stock where abs(Opening+Purchased-Used+Adjustments-Closing)>.005',
'Stock valuation':'select Period,Site from Stock join Monthly using(Period,Site) group by Period,Site having abs(sum(Closing)-Inventory)>.005 or abs(sum(Used)-Materials)>.005 or abs(sum(Purchased)-AP)>.005',
'Journal':'select JournalNo from Journal group by JournalNo having abs(sum(Debits)-sum(Credits))>.005',
'Trial balance':'select Period,Site from Trial group by Period,Site having abs(sum(Debit)-sum(Credit))>.005',
'Statement equations':'select Period from Statements where abs(Assets-Liabilities-Equity)>.005 or abs(OpeningCash+CFO-Capex+Capital-Draws-Cash)>.005 or abs(OpeningEquity+NetIncome+Capital-Draws-Equity)>.005 or abs(Revenue-Materials-Direct-GrossProfit)>.005 or abs(EBITDA-Depreciation-NetIncome)>.005',
'Location rollup':"select Period from Statements group by Grain,Period having count(*)<>3 or "+' or '.join("abs(sum(case when Site='All' then -1 else 1 end*"+k+"))>.005" for k in 'Gross Revenue GrossProfit EBITDA NetIncome Cash Assets Equity Liabilities CFO'.split()),
'Duplicate sales':'select Receipt from Sales group by Receipt having count(*)<>1',
'Recorded sales':'select Period,Site from Sales join Monthly using(Period,Site) group by Period,Site having abs(sum(Net)-Revenue)>.005',
'Cash clearing':'select Period from Reconciliation where abs(Card-Fees-Deposit)>.005 or abs(Checking+Savings-Cash)>.005 or abs(NetPay+AccruedPayroll-PayrollExpense)>.005',
'Gift balances':'select Period from Recognition where abs(Opening+Issued-Redeemed-Closing)>.005',
'Invoice balance':'select Period,Site from Sales join Monthly using(Period,Site) group by Period,Site having abs(sum(case when Method="Invoice" then Net else 0 end)-AR)>.005'}
queries=['SELECT Year, Site, SUM(Revenue) AS NetSales, SUM(NetIncome)/SUM(Revenue) AS Margin FROM Monthly GROUP BY Year, Site','SELECT Employee,Year,SUM(Revenue)/SUM(Hours+OT+PTO) AS RevenuePerHour FROM Payroll GROUP BY Employee,Year','SELECT SKU,SUM(Profit) AS ProductProfit FROM Streams GROUP BY SKU ORDER BY ProductProfit DESC']
Path('Analytics/review.sql').write_text(';\n'.join(queries+[f'-- {k}\n{v}' for k,v in tests.items()])+';\n')
for n,q in enumerate(queries):
 cur=db.execute(q)
 with open('Reports/'+['Financial','Efficiency','Mix'][n]+'.csv','w') as f:csv.writer(f).writerows([[x[0] for x in cur.description]]+cur.fetchall())
results={k:len(db.execute(v).fetchall()) for k,v in tests.items()}
print(results)
Path('Reports/QA.md').write_text('# Financial planning control results\n\nEach count shows how many exceptions the control identified across the full financial plan.\n\n| Control | Exceptions |\n|---|---:|\n'+'\n'.join(f'| {k} | {v} |' for k,v in results.items()))
assert not any(results.values())
