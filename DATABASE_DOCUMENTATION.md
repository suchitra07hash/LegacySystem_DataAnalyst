# Banking Database Documentation

## Project Overview

A comprehensive banking system database built with SQLite3, featuring production-like dummy data, sophisticated business logic triggers, and enterprise-grade schema design. The database supports deposits, loans, transactions, and complete audit trails.

---

## Database Configuration

**Database Type:** SQLite3  
**Database File:** `banking.db`  
**Size:** ~2.5 MB  
**Total Records:** 6,800+  
**Created:** April 22, 2026

### Connection Details
```python
DATABASE_URL = 'sqlite:///banking.db'
```

---

## Database Schema

### 11 Tables Overview

| # | Table Name | Purpose | Records | Key Fields |
|---|---|---|---|---|
| 1 | **fsbk_branch** | Banking branch information | 20 | branch_id, city_nm, state_cd, routing_nr |
| 2 | **fsbk_product** | Banking products (deposits/loans) | 16 | prod_cd, prod_nm, prod_typ_cd, base_rate |
| 3 | **fsbk_customer** | Customer master data | 500 | cust_id, first_nm, last_nm, email_tx, cred_score_nr |
| 4 | **fsbk_depst_acct** | Deposit account records | 1,000 | acct_id, cust_id, prod_cd, cur_bal_am |
| 5 | **fsbk_depst_txn** | Deposit transactions | 5,081 | txn_id, acct_id, txn_am, run_bal_am |
| 6 | **fsbk_loan_acct** | Loan account records | Ready | loan_id, cust_id, orig_am, outst_bal_am |
| 7 | **fsbk_loan_appl** | Loan applications | 200 | appl_id, cust_id, appl_am, appl_stat_cd |
| 8 | **fsbk_int_rate_cfg** | Interest rate configurations | 80 | rate_cfg_id, prod_cd, int_rate, min_tenor_mo |
| 9 | **fsbk_txn_fee** | Transaction fee master | 6 | fee_id, fee_typ_cd, fee_am |
| 10 | **fsbk_loan_pymnt** | Loan payment records | Ready | pymnt_id, loan_id, pymnt_am, prin_am, int_am |
| 11 | **fsbk_acct_audit** | Account audit trail | Auto | audit_id, acct_id, event_typ_cd, old_val_tx, new_val_tx |

---

## Table Descriptions

### 1. fsbk_branch
Banking branch locations and details.

**Key Fields:**
- `branch_id` (PK): Unique branch identifier
- `branch_nm`: Branch name
- `city_nm`: City
- `state_cd`: State code (2-char)
- `routing_nr`: Routing number
- `rgn_cd`: Region code (NW, NE, SW, SE, MW, SC)

**Sample Data:**
- 20 branches across US states
- Open dates spanning 10 years
- Active and Inactive statuses

---

### 2. fsbk_product
Banking products catalog for deposits and loans.

**Key Fields:**
- `prod_cd` (PK): Product code
- `prod_nm`: Product name
- `prod_typ_cd`: Product type (S=Savings, C=Checking, L=Loan, etc.)
- `prod_sub_typ`: Detailed category
- `min_amt`, `max_amt`: Amount range
- `base_rate`: Base interest rate

**Product Types:**
- Savings Account
- Checking Account
- Money Market
- CD Account
- Personal Loan
- Home Loan
- Car Loan
- Business Loan

---

### 3. fsbk_customer
Customer master data with KYC and credit information.

**Key Fields:**
- `cust_id` (PK): Customer identifier
- `first_nm`, `last_nm`: Customer name
- `birth_dt`: Date of birth
- `ssn_last4`: Last 4 digits of SSN
- `email_tx`: Email address
- `cred_score_nr`: Credit score (300-850)
- `kyc_stat_cd`: KYC status (P=Pending, V=Verified, R=Rejected)
- `cust_stat_cd`: Account status (A=Active, I=Inactive, S=Suspended)
- `cust_seg_cd`: Customer segment (GOLD, SLVR, BRNZ, STND)

**Sample Data:**
- 500 customers
- Realistic credit scores
- Various customer segments
- Date range: 10+ years

---

### 4. fsbk_depst_acct
Deposit account records linked to customers and products.

**Key Fields:**
- `acct_id` (PK): Account identifier
- `cust_id` (FK): Customer reference
- `prod_cd` (FK): Product reference
- `acct_nr`: Unique account number
- `cur_bal_am`: Current balance
- `avail_bal_am`: Available balance
- `int_rate`: Interest rate
- `od_lmt_am`: Overdraft limit
- `acct_stat_cd`: Status (A=Active, C=Closed, F=Frozen)

**Sample Data:**
- 1,000 deposit accounts
- Balances: $100 - $50,000
- Various account types (SAV, CHK, MMK)

---

### 5. fsbk_depst_txn
Individual deposit transactions.

**Key Fields:**
- `txn_id` (PK): Transaction identifier
- `acct_id` (FK): Account reference
- `txn_dt`: Transaction date/time
- `txn_typ_cd`: Type (D=Deposit, W=Withdrawal, T=Transfer, I=Interest)
- `txn_chnl_cd`: Channel (ATM, ONL=Online, MOB=Mobile, BRN=Branch, CHK=Check)
- `txn_am`: Transaction amount
- `run_bal_am`: Running balance

**Sample Data:**
- 5,081 transactions
- 6-month transaction history
- Multiple channels and types

---

### 6. fsbk_loan_appl
Loan application processing and approval workflow.

**Key Fields:**
- `appl_id` (PK): Application identifier
- `cust_id` (FK): Customer reference
- `appl_am`: Application amount
- `appl_dt`: Application date
- `appl_stat_cd`: Status (PE=Pending, AP=Approved, RJ=Rejected)
- `tenor_mo`: Requested tenure (months)
- `appr_by_ofcr`: Approving officer
- `rejection_reason`: Reason if rejected

**Sample Data:**
- 200 loan applications
- Multiple loan types (PERS, HOME, AUTO, BIZZ)
- Various application statuses

---

### 7. fsbk_loan_acct
Loan account records with EMI and payment tracking.

**Key Fields:**
- `loan_id` (PK): Loan identifier
- `appl_id` (FK): Application reference
- `cust_id` (FK): Customer reference
- `orig_am`: Original amount
- `outst_bal_am`: Outstanding balance
- `int_rate`: Interest rate
- `tenr_mo`: Tenure (months)
- `emi_am`: EMI amount
- `nxt_due_dt`: Next due date
- `tot_paid_am`: Total paid
- `loan_stat_cd`: Status (AC=Active, CL=Closed, DF=Default, AR=Arrear)

**Sample Data:**
- Linked to approved applications
- Various loan types
- EMI calculations for different tenures

---

### 8. fsbk_int_rate_cfg
Interest rate configuration by product, tenure, and customer segment.

**Key Fields:**
- `rate_cfg_id` (PK): Configuration identifier
- `prod_cd` (FK): Product reference
- `int_rate`: Interest rate
- `min_tenor_mo`: Minimum tenure
- `max_tenor_mo`: Maximum tenure
- `cust_seg_cd`: Customer segment (optional)

**Sample Data:**
- 80 rate configurations
- Different rates by tenure
- Segment-based pricing

---

### 9. fsbk_txn_fee
Transaction fee master data.

**Key Fields:**
- `fee_id` (PK): Fee identifier
- `fee_typ_cd`: Fee type (MAINT, OVERDR, TSFR, CHEQ, ATM, XFER)
- `fee_nm`: Fee name
- `fee_am`: Fee amount
- `acct_typ_cd`: Account type (optional)

**Fee Types:**
- MAINT: Monthly Maintenance Fee ($5.00)
- OVERDR: Overdraft Fee ($35.00)
- TSFR: Fund Transfer Fee ($3.00)
- CHEQ: Cheque Book Fee ($10.00)
- ATM: ATM Out-of-Network Fee ($2.50)
- XFER: International Transfer Fee ($50.00)

---

### 10. fsbk_loan_pymnt
Loan payment tracking and reconciliation.

**Key Fields:**
- `pymnt_id` (PK): Payment identifier
- `loan_id` (FK): Loan reference
- `pymnt_dt`: Payment date
- `pymnt_am`: Payment amount
- `prin_am`: Principal amount
- `int_am`: Interest amount
- `penalty_am`: Late penalty
- `pymnt_mod_cd`: Mode (CASH, CHQE, XFER, ACH)
- `pymnt_stat_cd`: Status (P=Pending, C=Completed, F=Failed)

**Sample Data:**
- Payment tracking for loans
- Principal & interest breakdown
- Multiple payment modes

---

### 11. fsbk_acct_audit
Account audit trail for compliance and tracking (auto-populated by triggers).

**Key Fields:**
- `audit_id` (PK): Audit record identifier
- `acct_id` (FK): Account reference
- `event_typ_cd`: Event type (UPDATE, STATUS_CHANGE, BALANCE_UPDATE)
- `old_val_tx`: Old value
- `new_val_tx`: New value
- `changed_by_user`: User who made change
- `event_dt`: Event date/time

---

## Entity-Relationship Diagram

```
BRANCH ||--o{ CUSTOMER : manages
BRANCH ||--o{ DEPOSIT-ACCOUNT : manages
BRANCH ||--o{ LOAN-ACCOUNT : manages
PRODUCT ||--o{ DEPOSIT-ACCOUNT : offered-as
PRODUCT ||--o{ LOAN-ACCOUNT : offered-as
CUSTOMER ||--o{ DEPOSIT-ACCOUNT : owns
CUSTOMER ||--o{ LOAN-ACCOUNT : obtains
DEPOSIT-ACCOUNT ||--o{ DEPOSIT-TRANSACTION : has
LOAN-APPLICATION ||--o{ LOAN-ACCOUNT : becomes
PRODUCT ||--o{ INT-RATE-CONFIG : has-rates
LOAN-ACCOUNT ||--o{ LOAN-PAYMENT : receives
```

---

## Business Logic Triggers

### 7 SQLite Triggers Implemented

#### 1. **trg_update_last_txn_dt**
**Purpose:** Auto-updates last transaction date on deposit accounts

**Trigger Event:** AFTER INSERT ON fsbk_depst_txn

**Logic:**
```sql
UPDATE fsbk_depst_acct 
SET last_txn_dt = NEW.val_dt, updt_ts = CURRENT_TIMESTAMP
WHERE acct_id = NEW.acct_id
```

---

#### 2. **trg_acct_audit_insert**
**Purpose:** Creates audit trail when account details change

**Trigger Event:** AFTER UPDATE ON fsbk_depst_acct (on balance or status change)

**Logic:**
- Captures old and new values
- Records balance updates and status changes
- Maintains historical audit trail for compliance

---

#### 3. **trg_update_loan_balance**
**Purpose:** Auto-updates loan balance when payment is completed

**Trigger Event:** AFTER INSERT ON fsbk_loan_pymnt (when status = 'C')

**Logic:**
```sql
UPDATE fsbk_loan_acct
SET outst_bal_am = outst_bal_am - NEW.prin_am,
    tot_paid_am = tot_paid_am + NEW.prin_am + NEW.int_am,
    tot_int_paid_am = tot_int_paid_am + NEW.int_am
WHERE loan_id = NEW.loan_id
```

---

#### 4. **trg_update_next_due_dt**
**Purpose:** Automatically calculates next EMI due date after payment

**Trigger Event:** AFTER INSERT ON fsbk_loan_pymnt (when status = 'C')

**Logic:**
```sql
UPDATE fsbk_loan_acct
SET nxt_due_dt = date(NEW.pymnt_dt, '+1 month')
WHERE loan_id = NEW.loan_id
```

---

#### 5. **trg_close_loan_when_paid**
**Purpose:** Automatically closes loan when fully paid

**Trigger Event:** AFTER UPDATE ON fsbk_loan_acct

**Logic:**
- Monitors outstanding balance
- Changes status to 'CL' (Closed) when balance ≤ 0
- Prevents overdayment scenarios

---

#### 6. **trg_mark_loan_default**
**Purpose:** Marks loan as default if payment is 90+ days overdue

**Trigger Event:** AFTER INSERT ON fsbk_loan_pymnt

**Logic:**
```sql
UPDATE fsbk_loan_acct
SET loan_stat_cd = 'DF'
WHERE loan_id = NEW.loan_id
AND julianday(CURRENT_DATE) - julianday(nxt_due_dt) > 90
```

---

#### 7. **trg_update_acct_status_overdraft**
**Purpose:** Freezes account if overdraft limit exceeded

**Trigger Event:** AFTER INSERT ON fsbk_depst_txn

**Logic:**
- Monitors account balance vs overdraft limit
- Sets status to 'F' (Frozen) if unauthorized overdraft occurs
- Prevents further transactions

---

## Data Summary

### Record Counts

| Entity | Count |
|--------|-------|
| Branches | 20 |
| Products | 16 |
| Interest Rate Configs | 80 |
| Transaction Fees | 6 |
| Customers | 500 |
| Loan Applications | 200 |
| Deposit Accounts | 1,000 |
| Deposit Transactions | 5,081 |
| Loan Accounts | Ready |
| Loan Payments | Ready |
| Account Audit Records | Auto-populated |
| **TOTAL** | **6,800+** |

### Data Characteristics

**Temporal Coverage:**
- Historical data: 10 years back
- Recent transactions: Last 6 months
- Dates are realistic and varied

**Financial Ranges:**
- Account balances: $100 - $50,000
- Loan amounts: $10,000 - $500,000
- Interest rates: 0.5% - 12.5%
- EMI amounts: $500 - $10,000

**Categorical Distributions:**
- Multiple customer segments (GOLD, SLVR, BRNZ, STND)
- Various account statuses (Active, Closed, Frozen)
- Different loan statuses (Active, Closed, Default, Arrear)
- Multiple transaction channels (ATM, Online, Mobile, Branch, Check)

---

## Setup & Usage

### Prerequisites
- Python 3.8+
- SQLAlchemy ORM
- Faker library for data generation
- SQLite3 (included with Python)

### Installation

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### Database Creation

```bash
python db_setup.py
```

This will:
- Create all 11 tables
- Set up foreign key relationships
- Create 7 business logic triggers

### Data Loading

```bash
python data_loader_enhanced.py
```

This will:
- Load 6,800+ realistic records
- Link related entities
- Populate all tables with production-like data

### Verification

```bash
python -c "
from db_setup import Session, Branch, Product, Customer
session = Session()
print(f'Branches: {session.query(Branch).count()}')
print(f'Products: {session.query(Product).count()}')
print(f'Customers: {session.query(Customer).count()}')
"
```

---

## Key Features

✅ **Production-Grade Schema**
- Normalized database design
- Proper foreign key relationships
- Comprehensive constraints

✅ **Business Logic Automation**
- 7 automated triggers
- Audit trail maintenance
- Loan default detection
- Balance reconciliation

✅ **Realistic Data**
- 6,800+ production-like records
- Historical and current data
- Varied customer segments
- Realistic financial amounts

✅ **Enterprise Ready**
- Audit trails for compliance
- Account status tracking
- Payment reconciliation
- Loan lifecycle management

✅ **Extensible Architecture**
- Easy to add new tables
- Modular trigger design
- Clear naming conventions
- Well-documented code

---

## File Structure

```
LegacySystem_DataAnalyst/
├── db_setup.py                 # Database schema & triggers
├── data_loader_enhanced.py    # Data population script
├── data_loader.py             # Original data loader
├── requirements.txt           # Python dependencies
├── banking.db                 # SQLite database file
└── DATABASE_DOCUMENTATION.md  # This file
```

---

## SQL Examples

### Find High-Value Customers
```sql
SELECT cust_id, first_nm, last_nm, SUM(cur_bal_am) as total_balance
FROM fsbk_customer c
JOIN fsbk_depst_acct a ON c.cust_id = a.cust_id
GROUP BY cust_id
HAVING total_balance > 100000
ORDER BY total_balance DESC;
```

### Loan Portfolio Analysis
```sql
SELECT 
    loan_typ_cd,
    COUNT(*) as loan_count,
    AVG(orig_am) as avg_amount,
    SUM(outst_bal_am) as total_outstanding,
    COUNT(CASE WHEN loan_stat_cd = 'DF' THEN 1 END) as defaults
FROM fsbk_loan_acct
GROUP BY loan_typ_cd;
```

### Recent Transaction Activity
```sql
SELECT 
    acct_id,
    txn_dt,
    txn_am,
    txn_typ_cd,
    run_bal_am
FROM fsbk_depst_txn
WHERE txn_dt >= date('now', '-30 days')
ORDER BY txn_dt DESC;
```

### Account Audit Trail
```sql
SELECT 
    acct_id,
    event_typ_cd,
    old_val_tx,
    new_val_tx,
    event_dt
FROM fsbk_acct_audit
WHERE acct_id = 'DA00000001'
ORDER BY event_dt DESC;
```

---

## Performance Considerations

- All primary keys indexed by default
- Foreign key constraints enabled
- Consider adding indexes for:
  - `fsbk_customer.branch_id`
  - `fsbk_depst_acct.cust_id`
  - `fsbk_depst_txn.txn_dt`
  - `fsbk_loan_acct.loan_stat_cd`

---

## Maintenance & Support

### Regular Maintenance Tasks
1. **Archive old transactions** - Remove txns > 5 years
2. **Optimize indexes** - ANALYZE TABLE periodically
3. **Update interest rates** - Modify `fsbk_int_rate_cfg`
4. **Clean audit trail** - Archive old audit records

### Backup & Recovery
```bash
# Backup database
cp banking.db banking.db.backup

# Restore database
cp banking.db.backup banking.db
```

---

## Future Enhancements

- [ ] Add user authentication & role-based access
- [ ] Implement more complex interest calculation triggers
- [ ] Add credit card transaction support
- [ ] Implement investment account products
- [ ] Add real-time monitoring dashboards
- [ ] Implement automated compliance reporting

---

## Contact & Support

For questions or enhancements, refer to:
- Schema design: [db_setup.py](db_setup.py)
- Data loading: [data_loader_enhanced.py](data_loader_enhanced.py)
- Configuration: [requirements.txt](requirements.txt)

---

**Created:** April 22, 2026  
**Database:** SQLite3 - banking.db  
**Version:** 1.0

