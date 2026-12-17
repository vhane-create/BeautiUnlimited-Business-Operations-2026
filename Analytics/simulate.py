"""BeautiUnlimited | deterministic planning case. Run only inside a fresh simulation copy."""
from pathlib import Path
from datetime import date,timedelta
from collections import defaultdict,Counter
from calendar import monthrange
import csv,random,math,os
os.chdir(Path(__file__).resolve().parents[1])
rng=random.Random(20160309)
tables=defaultdict(list)
def add(k,**r):tables[k].append(r);return r
def write(path,rows):
 with open(path,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def money(x):return round(x+1e-9,2)
def total(rows,k):return money(sum(r[k] for r in rows))
names='Hair services|Hair extensions|Coloring|Chemical treatments|Luxury salon|Spa treatments|Skincare|Retail beauty|Haircare products|Monthly memberships|Premium packages|Gift card redemption|Bridal|Special event|Product sales'.split('|')
mins=[60,150,105,100,120,75,60,0,0,45,120,60,115,80,0]
price=[145,495,295,255,375,175,155,58,48,99,345,150,355,220,39]
cost=[.045,.21,.09,.07,.07,.06,.08,.45,.42,.05,.075,.04,.09,.05,.48]
roles=['Location manager','Senior hairstylist','Hairstylist','Esthetician','Client service coordinator']
depart=['Admin','Hair','Hair','Spa','Front desk']
for j,n in enumerate(names):add('Catalog',SKU=f'S{j+1:02}',Stream=n,Minutes=mins[j],ListPrice=price[j],CostRate=cost[j],Class='Service' if mins[j] else 'Retail')
accounts={1000:'Operating',1010:'Savings',1020:'Processor clearing',1100:'Receivables',1200:'Inventory',1300:'Prepaid insurance',1500:'Equipment',1590:'Accumulated depreciation',2000:'Payables',2010:'Company card',2020:'Accrued utilities',2030:'Payroll payable',2040:'Sales tax payable',2050:'Gift liability',3000:'Capital',3010:'Draws',4000:'Services',4010:'Retail',4100:'Discounts',4110:'Refunds',5000:'Materials',5010:'Provider labor',6000:'Support labor',6010:'Rent',6020:'Utilities',6030:'Insurance',6040:'Marketing',6050:'Maintenance',6060:'Merchant fees',6070:'Depreciation',6080:'Administration'}
def acct(a):return str(a)+' '+accounts[a]
for i,n in enumerate(['Studio supply','Property group','Utilities group','Risk services','Media group','Equipment care','Office services','Fixtures']):
 add('Vendors',Vendor=f'V{i+1:02}',Name='SIM '+n,Terms='Net 15' if not i else 'Current',Review='Quarterly')
def journal(dr,cr,v,label):
 v=money(v)
 if v<0:return journal(cr,dr,-v,label)
 if not v:return
 code=f'J{len(tables["Journal"])//2+1:06}'
 for a,d,c in [(dr,v,0),(cr,0,v)]:
  balances[a]=money(balances[a]+d-c)
  add('Journal',JournalNo=code,JournalDate=end.strftime('%m/%d/%Y'),AccountName=accounts[a],Debits=d or '',Credits=c or '',Description='SIM '+label,Location=site,Class='Production' if a in [4000,5010,5000] else 'Retail' if a==4010 else 'Operations',Period=month,Account=a)
def dates(y,m):return [date(y,m,i) for i in range(1,monthrange(y,m)[1]+1) if date(y,m,i)>=date(2016,3,9) and date(y,m,i).weekday() in range(1,6)]
for loc in [1,2]:
 site='L'+str(loc);balances=Counter();assets=[];prevCash=prevEquity=0
 pool=[f'{site}C{i:04}' for i in range(600)];nextid=600
 for i in range(130):
  y,m=2016+(i+2)//12,1+(i+2)%12;month=f'{y}-{m:02}';end=date(y,m,monthrange(y,m)[1]);days=dates(y,m);quarter=f'{y}Q{(m-1)//3+1}'
  if m==1:
   rng.shuffle(pool);pool=pool[:int(len(pool)*.82)]
   while len(pool)<600:pool.append(f'{site}C{nextid:04}');nextid+=1
  age=y-2016;scale=.57*1.058**age*(.985 if y==2025 else 1);wage=.69*1.0378**age
  utilization=[.57,.61,.65,.69,.59,.70,.73,.77,.81,.85,.91][age]*[.93,.96,1,1,1.04,1,.98,.97,.99,1.01,1.05,1.055][m-1]*(1.012 if loc==1 else .988)
  split=len(days)/23 if not i else 1
  payroll=[];sales=[];streams=defaultdict(list);working=0
  for j,role in enumerate(roles):
   emp=f'BU{(loc-1)*5+j+1:03}';rate=money([33,25,21,22,19][j]*wage)
   if i==0:add('Positions',Employee=emp,Site=site,Role=role,Department=depart[j],ReportsTo=f'BU{(loc-1)*5+1:03}' if j else 'Owner',Basis='Salary' if j==0 else 'Hourly',Shift='Tue-Sat 09:00-18:00',AnnualPTO=80,Training='Safety and service recovery' if j else 'Close and incident response')
   pto=ot=hours=busy=available=0;person=[]
   for day in days:
    leave=8 if m not in [1,12] and day==days[(j*3+loc)%len(days)] else 0
    extra=1 if not leave and j and day.weekday()==5 and rng.random()<.16 else 0
    hours+=8-leave;pto+=leave;ot+=extra
    limit=0 if leave or j in [0,4] else 435
    available+=limit;used=0
    target=min(limit,limit*utilization*rng.uniform(.925,1.075))
    while used+45<=limit and used<target-19:
     choices={1:[1,2,4,10,12,2,1,3],2:[0,0,2,3,11,13,0,13],3:[5,6,9,6,5,9]}[j]
     valid=[k for k in choices if mins[k]<=limit-used]
     if not valid:break
     k=rng.choice(valid);cid=rng.choice(pool);appt='A%07d'%(len(tables['Appointments'])+1);start=540+used+(60 if used>=210 else 0)
     add('Appointments',Appointment=appt,Date=day,Site=site,Employee=emp,Customer=cid,StartMinute=start,Duration=mins[k],Status='Completed',Rating=rng.choices([3,4,5],[2,18,80])[0])
     used+=mins[k]
     for sku in [k]+([rng.choice([7,8,14])] if rng.random()<.46 else []):
      gross=money(price[sku]*scale*(1.012 if loc==1 else .988));disc=money(gross*.1) if rng.random()<.12 and sku!=11 else 0;refund=money(gross*.25) if rng.random()<.012 and sku!=11 else 0
      net=money(gross-disc-refund);tax=money(net*.08) if not mins[sku] else 0
      mode='Gift' if sku==11 else ('Invoice' if sku==12 and rng.random()<.55 else 'Card')
      line=add('Sales',Receipt='T%07d'%(len(tables['Sales'])+1),Date=day,Period=month,Site=site,Employee=emp,Customer=cid,Appointment=appt,SKU=f'S{sku+1:02}',Stream=names[sku],Minutes=mins[sku],Gross=gross,Discount=disc,Refund=refund,Net=net,Tax=tax,Method=mode,Cost=money(gross*cost[sku]),Commission=money(net*(.075 if mins[sku] else .04)))
      sales.append(line);person.append(line);streams[sku].append(line)
    busy+=used
    add('Time',Date=day,Site=site,Employee=emp,Regular=8-leave,PTO=leave,Overtime=extra,AvailableMin=limit,BookedMin=used)
   base=money(rate*2080/12*split if not j else rate*(hours+pto));commission=total(person,'Commission');bonus=money(250*wage) if m in [3,6,9,12] and utilization>.75 else 0
   premium=money(ot*(rate*1.5+.5*(commission+bonus)/max(1,hours+ot)));gross=money(base+commission+bonus+premium)
   fed,state,ss,med,ui,benefit=[money(gross*t) for t in [.115 if y<2018 else .105,.0375 if (y,m)<(2017,7) else .0495,.062,.0145,.016 if y<2022 else .012,.055 if y<2021 else .065]]
   netpay=money(gross-fed-state-ss-med);expense=money(gross+ss+med+ui+benefit)
   payroll.append(add('Payroll',Period=month,Quarter=quarter,Year=y,Site=site,Employee=emp,Role=role,Rate=rate,Hours=hours,PTO=pto,OT=ot,Base=base,OTPay=premium,Commission=commission,Bonus=bonus,Gross=gross,Federal=fed,State=state,SS=ss,Medicare=med,NetPay=netpay,Unemployment=ui,Benefits=benefit,Expense=expense,ServiceComm=total([z for z in person if z['Minutes']],'Commission'),RetailComm=total([z for z in person if not z['Minutes']],'Commission'),Customers=len(set(z['Customer'] for z in person)),Revenue=total(person,'Net'),Minutes=busy,Capacity=available))
   working+=available
  for k,rows in streams.items():
   v=total(rows,'Net');labor=money(sum((p['Expense']-p['Commission']*1.1535)*sum(x['Minutes'] for x in rows if x['Employee']==p['Employee'])/max(1,p['Minutes']) for p in payroll))
   cm=money(v-total(rows,'Cost')-total(rows,'Commission')*1.1535)
   add('Streams',Period=month,Site=site,SKU=rows[0]['SKU'],Stream=names[k],Units=len(rows),Minutes=total(rows,'Minutes'),Gross=total(rows,'Gross'),Sales=v,Materials=total(rows,'Cost'),Commission=total(rows,'Commission'),Labor=labor,Contribution=cm,Profit=money(cm-labor))
  opening=balances.copy()
  def settle(a,b,label):journal(a,b,-opening[a],label)
  for a in [2000,2010,2020,2030,2040]:settle(a,1000,'Prior settlement')
  journal(1000,1100,opening[1100],'Prior invoice collections')
  capital=350000 if not i else 0
  journal(1000,3000,capital,'Opening funds')
  capex=90000 if not i else 30000 if m==4 and y in [2021,2025] else 0
  if capex:assets.append((i,capex,month));journal(1500,1000,capex,'Equipment installation')
  dep=0
  for idx,amt,dt in assets:
   charge=money(amt/60) if i-idx<60 else 0;dep+=charge
   add('Assets',Period=month,Site=site,Placed=dt,Cost=amt,LifeMonths=60,Depreciation=charge,BookValue=max(0,amt-(i-idx+1)*amt/60))
  journal(6070,1590,dep,'Straight line')
  gross=total(sales,'Gross');rev=total(sales,'Net');retail=total([x for x in sales if not x['Minutes']],'Gross');tax=total(sales,'Tax')
  discounts=total(sales,'Discount');refund=total(sales,'Refund');gift=total([x for x in sales if x['Method']=='Gift'],'Net');ar=total([x for x in sales if x['Method']=='Invoice'],'Net')
  issued=money(gift+100*scale)
  journal(1020,4000,gross-retail,'Delivered services');journal(1020,4010,retail,'Products transferred');journal(4100,1020,discounts,'Promotion');journal(4110,1020,refund,'Returns');journal(1020,2040,tax,'Product tax')
  journal(1020,2050,issued,'Gift issue');journal(2050,1020,gift,'Gift tender');journal(1100,1020,ar,'Invoice')
  card=balances[1020];fee=money(card*.028);deposit=money(card-fee)
  journal(6060,1020,fee,'Processing');journal(1000,1020,deposit,'Settlement')
  add('Recognition',Period=month,Site=site,Opening=-opening[2050],Issued=issued,Redeemed=gift,Closing=-balances[2050],Retail=retail,Services=gross-retail,Promotions=discounts,Refunds=refund,Net=rev)
  materials=total(sales,'Cost');buy=money(materials+max(0,round(rev*.09)-opening[1200]))
  journal(1200,2000,buy,'V01 replenishment');journal(5000,1200,materials,'Materials consumed')
  add('Inventory',Period=month,Site=site,PO='PO'+site+month,Vendor='V01',Opening=opening[1200],Purchases=buy,Used=materials,Closing=balances[1200],DaysCover=money(balances[1200]*30/materials))
  direct=total(payroll[1:4],'Expense');support=money(total(payroll,'Expense')-direct);paid=total(payroll,'NetPay')
  journal(5010,2030,direct,'Providers');journal(6000,2030,support,'Management and desk');journal(2030,1000,paid,'Net pay')
  rent,utility,ins,marketing,maintenance,admin=[money(v*wage*split) for v in [5700,1090+200*math.cos(m*.52),850,2200,950+(2500 if m==7 else 0),3850]]
  if i==0 or m==1:journal(1300,1000,ins+(12-m)*money(850*wage),'Coverage premium')
  for account,credit,v in [(6010,1000,rent),(6020,2020,utility),(6030,1300,ins),(6040,2010,marketing),(6050,2010,maintenance),(6080,1000,admin)]:journal(account,credit,v,accounts[account])
  for j,v in enumerate([buy,rent,utility,ins,marketing,maintenance,admin,capex]):
   if v:add('Procurement',Period=month,Site=site,Vendor=f'V{j+1:02}',Amount=v,Type=['Bill','Lease','Accrual','Amortization','Card','Card','Expense','Equipment'][j])
  gp=money(rev-materials-direct);ebitda=money(gp-support-rent-utility-ins-marketing-maintenance-admin-fee);profit=money(ebitda-dep)
  draw=money(max(0,min(profit*.45,balances[1000]-65000)));journal(3010,1000,draw,'Distribution')
  journal(1010,1000,money(max(0,balances[1000]-120000)*.08),'Treasury transfer')
  cash=money(balances[1000]+balances[1010]);ca=money(cash+balances[1100]+balances[1200]+balances[1300]);fixed=money(balances[1500]+balances[1590]);liab=money(-sum(v for k,v in balances.items() if 2000<=k<3000));equity=money(prevEquity+profit+capital-draw)
  cfo=money(profit+dep-sum(balances[k]-opening[k] for k in [1100,1200,1300,2000,2010,2020,2030,2040,2050]))
  assert abs(ca+fixed-liab-equity)<.01 and abs(prevCash+cfo-capex+capital-draw-cash)<.01 and not balances[1020]
  add('Reconciliation',Period=month,Site=site,Card=card,Fees=fee,Deposit=deposit,Clearing=balances[1020],PriorCard=-opening[2010],CardPaid=-opening[2010],CardCharges=marketing+maintenance,CardClosing=-balances[2010],NetPay=paid,AccruedPayroll=-balances[2030],PayrollExpense=money(direct+support),SalesTax=tax,Checking=balances[1000],Savings=balances[1010],Cash=cash,AP=buy,AR=ar)
  for k in accounts:add('Trial',Period=month,Site=site,Account=k,Name=accounts[k],Debit=max(0,balances[k]),Credit=max(0,-balances[k]))
  add('Monthly',Period=month,Quarter=quarter,Year=y,Site=site,Gross=gross,Discount=discounts,Refund=refund,Revenue=rev,Materials=materials,Direct=direct,GrossProfit=gp,Support=support,Rent=rent,Utilities=utility,Insurance=ins,Marketing=marketing,Maintenance=maintenance,Admin=admin,Fees=fee,EBITDA=ebitda,Depreciation=dep,NetIncome=profit,OpeningCash=prevCash,CFO=cfo,Capex=capex,Capital=capital,Draws=draw,Cash=cash,AR=ar,Inventory=balances[1200],Prepaid=balances[1300],FixedAssets=fixed,Assets=money(ca+fixed),AP=buy,Liabilities=liab,OpeningEquity=prevEquity,Equity=equity,Visits=sum(bool(z['Minutes']) for z in sales),Booked=total(payroll,'Minutes'),Capacity=working,Budget=round(72500*scale*utilization*split/.91,-2))
  prevEquity=equity;prevCash=cash
def group(table,keys):
 g=defaultdict(list)
 for x in tables[table]:g[tuple(x[k] for k in keys)].append(x)
 return g
for unit in ['Period','Quarter','Year']:
 for (time,),rows in group('Monthly',[unit]).items():
  for site in ['L1','L2','All']:
   sub=[x for x in rows if site=='All' or x['Site']==site]
   d={}
   for k in list(rows[0])[4:]:
    sample=sub
    if k in 'Cash AR Inventory Prepaid FixedAssets Assets AP Liabilities Equity'.split():sample=[x for x in sub if x['Period']==sub[-1]['Period']]
    if k.startswith('Opening'):sample=[x for x in sub if x['Period']==sub[0]['Period']]
    d[k]=total(sample,k)
   assert abs(d['Assets']-d['Liabilities']-d['Equity'])<.01
   add('Statements',Grain=unit,Period=time,Site=site,**d)
 if unit!='Period':
  for (time,site,emp),rows in group('Payroll',[unit,'Site','Employee']).items():
   add('PaySummary',Grain=unit,Period=time,Site=site,Employee=emp,**{k:total(rows,k) for k in list(rows[0])[7:]})
prev=set();old=0
for r in tables['Statements']:
 if r['Site']=='All' and r['Grain']=='Year':
  y=r['Period'];a=[x for x in tables['Appointments'] if x['Date'].year==y];current={x['Customer'] for x in a}
  add('Clients',Year=y,Customers=len(current),Returning=len(current&prev),Acquired=len(current-prev),Retention=len(current&prev)/len(prev) if prev else '',Rating=sum(x['Rating'] for x in a)/len(a))
  print(y,r['Gross'],round(r['Gross']/(old or 1)-1,3),round(r['GrossProfit']/r['Revenue'],3),r['NetIncome'],round(r['NetIncome']/r['Revenue'],3),r['Cash'],tables['Clients'][-1]['Retention'])
  prev=current;old=r['Gross']
print('range', [r['Gross'] for r in tables['Statements'] if r['Site']=='All' and r['Grain']=='Period' and r['Period'].startswith('2026')])
for k,rows in tables.items():write('Data/'+k+'.csv',rows)
def types(a):
 if a<=1010:return 'Bank','Checking' if a==1000 else 'Savings'
 if a==1100:return 'Accounts receivable (A/R)','Accounts Receivable (A/R)'
 if a<1500:return 'Other Current Assets','Other Current Assets'
 if a<2000:return 'Fixed Assets','Accumulated Depreciation' if a==1590 else 'Machinery & Equipment'
 if a==2000:return 'Accounts payable (A/P)','Accounts Payable (A/P)'
 if a==2010:return 'Credit Card','Credit Card'
 if a<3000:return 'Other Current Liabilities','Other Current Liabilities'
 if a<4000:return 'Equity',"Owner's Equity"
 if a<5000:return 'Income','Service/Fee Income' if a!=4010 else 'Sales of Product Income'
 if a<6000:return 'Cost of Goods Sold','Supplies & Materials - COGS'
 return 'Expenses','Other Business Expenses'
write('QuickBooks/Accounts.csv',[dict(Number=a,Name=n,Type=types(a)[0],DetailType=types(a)[1]) for a,n in accounts.items()])
write('QuickBooks/Vendors.csv',[dict(Name=x['Name'],Company=x['Name']) for x in tables['Vendors']])
write('QuickBooks/Customers.csv',[dict(Name='SIM '+c) for c in sorted({x['Customer'] for x in tables['Sales']})])
write('QuickBooks/Items.csv',[dict(Name=x['Stream'],SKU=x['SKU'],Type='Service' if x['Minutes'] else 'NonInventory',SalesPrice=x['ListPrice'],IncomeAccount='Services' if x['Minutes'] else 'Retail') for x in tables['Catalog']])
def us(d):return d.strftime('%m/%d/%Y')
write('QuickBooks/Invoices.csv',[dict(InvoiceNo=x['Receipt'],Customer='SIM '+x['Customer'],InvoiceDate=us(x['Date']),DueDate=us(x['Date']+timedelta(days=30)),Item=x['Stream'],Quantity=1,Rate=x['Net'],Amount=x['Net'],Location=x['Site']) for x in tables['Sales'] if x['Method']=='Invoice'])
write('QuickBooks/Bills.csv',[dict(BillNo=x['PO'],Supplier='SIM Studio supply',BillDate=us(date.fromisoformat(x['Period']+'-25')),DueDate=us(date.fromisoformat(x['Period']+'-25')+timedelta(days=15)),Account='Inventory',Amount=x['Purchases'],Location=x['Site']) for x in tables['Inventory']])
write('QuickBooks/JournalSample.csv',[{k:v for k,v in r.items() if k not in ['Period','Account']} for r in tables['Journal'] if r['Period']=='2026-12' and r['Account'] in [1500,1590,6070]])
for x in tables['Reconciliation']:
 for k in ['AP','AR']:
  add('Aging',Period=x['Period'],Site=x['Site'],Type=k,Current=x[k],PastDue30=0,PastDue60=0,PastDue90=0)
write('Data/Aging.csv',tables['Aging'])
for x in tables['Sales']:
 if x['Method']!='Invoice':add('Receipts',Receipt=x['Receipt'],Date=x['Date'],Location=x['Site'],Customer='SIM '+x['Customer'],Item=x['Stream'],Tender=x['Method'],Amount=money(x['Net']+x['Tax']))
write('Data/Receipts.csv',tables['Receipts'])
print(min(x['Cash'] for x in tables['Monthly']),min(x['Checking'] for x in tables['Reconciliation']))
for (site,),rs in group('Inventory',['Site']).items():
 opening=Counter()
 for x in rs:
  remaining=x['Closing'];month=x['Period']
  for j in range(15):
   sku=f'S{j+1:02}';z=next((s for s in tables['Streams'] if s['SKU']==sku and s['Site']==site and s['Period']==month),{})
   used=z.get('Materials',0);close=money(x['Closing']/15) if j<14 else remaining;remaining=money(remaining-close)
   unit=money(price[j]*cost[j]);q=math.ceil(z.get('Units',0)/3)
   add('Stock',Period=month,Site=site,SKU=sku,Vendor='V01',Opening=opening[j],Purchased=money(close+used-opening[j]),Used=used,Adjustments=0,Closing=close,StandardCost=unit,Units=z.get('Units',0),Safety=math.ceil(q*.3),Reorder=q+math.ceil(q*.3),PO=x['PO'])
   opening[j]=close
write('Data/Stock.csv',tables['Stock'])
