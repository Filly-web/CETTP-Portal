# CETTP V3.12.42 – Bank Reconciliation Date Detection Fix

## Issue addressed
Bank statement imports using the `Oper. Date` header were rejected with `Transaction date is required`, even when the Excel cells contained valid native dates.

## Changes
- Recognise `Oper. Date`, `Oper Date`, `Operation Date`, `Operational Date`, `Transaction Date`, `Transaction Dt`, `Trans Date`, `Trans. Date`, `Trans Dt`, `Txn Date`, `Posting Date`, `GL Date`, `Value Date`, and common alternatives.
- Prefer the operational/transaction date over the value date when both are populated.
- Fall back to Value Date when the preferred date cell is blank or no operational date column is available.
- Skip blank cells when resolving column aliases, so a blank preferred field does not prevent a populated fallback from being used.
- Continue to parse native Excel date cells, Excel serial dates, and supported date strings including `dd.mm.yyyy`.
- Add regression tests for the supplied bank statement layout and value-date fallback.

## Compatibility
No database schema changes or migration required. Existing import formats and reconciliation logic are retained.
