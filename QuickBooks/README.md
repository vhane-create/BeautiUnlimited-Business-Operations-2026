# QuickBooks Online • sandbox batch controls


1. Confirm the developer sandbox company and disable live feeds. Select US dollars and accrual reports. Set L1 and L2 as locations and Production, Retail and Operations as classes.
2. Compare Accounts.csv with default accounts. Map Number, Name, Type and DetailType. Use existing control accounts where required. Confirm local detail-type labels. Add vendors, customers and service or noninventory items in that order.
3. Import Invoices.csv and Bills.csv as separate test batches where supported. Match dates as MM/DD/YYYY. Set the site per batch if location mapping is unavailable. Check the preview total against source amounts. Keep the same reference ID on retry.
4. JournalSample.csv contains December 2026 depreciation for both locations. Map JournalNo, JournalDate, AccountName, Debits, Credits and Description. Compare the two journals to the asset schedule. Do not combine a full summary journal with detail imports for the same activity.
5. Data/Journal.csv is the complete double-entry reference, including aggregate control accounts. AR and AP detail requires names. Use Receipts, Inventory and Payroll as reconciliation schedules. Purchase orders, class mapping and payroll objects may require native test forms. Never send, pay or file test documents.
6. Compare the sandbox trial balance for the imported subset against the same rows only. Archive the import result and investigate rejects before resubmission. No production deployment is included.
