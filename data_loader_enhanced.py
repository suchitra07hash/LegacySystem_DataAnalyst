from db_setup import Base, Session, Branch, Product, Customer, DepositAccount, DepositTransaction, LoanAccount, engine
from db_setup import LoanApplication, InterestRateConfig, TransactionFee, LoanPayment, AccountAudit
from faker import Faker
from datetime import datetime, timedelta
import random
from decimal import Decimal

fake = Faker()
session = Session()

# Clear existing data from all tables
session.query(LoanPayment).delete()
session.query(AccountAudit).delete()
session.query(TransactionFee).delete()
session.query(InterestRateConfig).delete()
session.query(LoanApplication).delete()
session.query(DepositTransaction).delete()
session.query(LoanAccount).delete()
session.query(DepositAccount).delete()
session.query(Customer).delete()
session.query(Product).delete()
session.query(Branch).delete()
session.commit()

print("Loading production-like dummy data with business logic...\n")

# ============================================================================
# 1. Create Branches (20 branches)
# ============================================================================
print("Loading Branches...")
branches = []
regions = ['NW', 'NE', 'SW', 'SE', 'MW', 'SC']
states = ['CA', 'NY', 'TX', 'FL', 'IL', 'PA', 'OH', 'GA', 'NC', 'MI', 'NJ', 'VA', 'WA', 'AZ', 'MA', 'TN', 'LA', 'CO', 'MD', 'MN']

for i in range(20):
    branch = Branch(
        branch_id=f'BR{i:05d}',
        branch_nm=fake.company() + ' Branch',
        city_nm=fake.city(),
        state_cd=random.choice(states),
        zip_cd=fake.postcode(),
        phone_nr=fake.phone_number()[:14],
        routing_nr=str(random.randint(10000000, 99999999)),
        open_dt=fake.date_between(start_date='-10y'),
        branch_stat_cd=random.choice(['A', 'I']),
        rgn_cd=random.choice(regions),
        crtd_ts=datetime.now(),
        updt_ts=datetime.now()
    )
    branches.append(branch)
    session.add(branch)

session.commit()
print(f"✓ Created {len(branches)} branches\n")

# ============================================================================
# 2. Create Products (16 products)
# ============================================================================
print("Loading Products...")
products = []
product_types = [
    ('SAV', 'Savings', 'SAVINGS'),
    ('CHK', 'Checking', 'CHECKING'),
    ('MMK', 'Money Market', 'DEPOSIT'),
    ('CDA', 'CD Account', 'DEPOSIT'),
    ('PRL', 'Personal Loan', 'LOAN'),
    ('HML', 'Home Loan', 'LOAN'),
    ('CRL', 'Car Loan', 'LOAN'),
    ('BLN', 'Business Loan', 'LOAN'),
]

for i, (typ_cd, typ_nm, sub_typ) in enumerate(product_types):
    for j in range(2):
        product = Product(
            prod_cd=f'{typ_cd}{j:03d}',
            prod_nm=f'{typ_nm} - Variant {j+1}',
            prod_typ_cd=typ_cd[0],
            prod_sub_typ=sub_typ,
            min_amt=Decimal(str(random.randint(100, 5000))),
            max_amt=Decimal(str(random.randint(100000, 500000))),
            base_rate=Decimal(str(round(random.uniform(0.5, 8.5), 3))),
            tenure_mo=random.choice([None, 12, 24, 36, 60, 120]),
            prod_desc=f'{typ_nm} product with competitive rates',
            eff_dt=fake.date_between(start_date='-5y'),
            exp_dt=None if random.random() > 0.3 else fake.date_between(start_date='-1y'),
            crtd_ts=datetime.now()
        )
        products.append(product)
        session.add(product)

session.commit()
print(f"✓ Created {len(products)} products\n")

# ============================================================================
# 3. Create Interest Rate Configurations (for different products)
# ============================================================================
print("Loading Interest Rate Configurations...")
int_rate_configs = []
for product in products:
    for tenure in [12, 24, 36, 60, 120]:
        config = InterestRateConfig(
            rate_cfg_id=f'RCF{len(int_rate_configs):06d}',
            prod_cd=product.prod_cd,
            eff_dt=product.eff_dt,
            int_rate=Decimal(str(round(random.uniform(2.0, 10.0), 3))),
            min_tenor_mo=tenure,
            max_tenor_mo=tenure + 12,
            cust_seg_cd=random.choice(['GOLD', 'SLVR', 'BRNZ', 'STND']),
            exp_dt=None,
            crtd_ts=datetime.now(),
            updt_ts=datetime.now()
        )
        int_rate_configs.append(config)
        session.add(config)

session.commit()
print(f"✓ Created {len(int_rate_configs)} interest rate configurations\n")

# ============================================================================
# 4. Create Transaction Fees
# ============================================================================
print("Loading Transaction Fees...")
fee_types = [
    ('MAINT', 'Monthly Maintenance Fee', Decimal('5.00')),
    ('OVERDR', 'Overdraft Fee', Decimal('35.00')),
    ('TSFR', 'Fund Transfer Fee', Decimal('3.00')),
    ('CHEQ', 'Cheque Book Fee', Decimal('10.00')),
    ('ATM', 'ATM Out-of-Network Fee', Decimal('2.50')),
    ('XFER', 'International Transfer Fee', Decimal('50.00')),
]

for i, (fee_typ, fee_nm, fee_am) in enumerate(fee_types):
    fee = TransactionFee(
        fee_id=f'FEE{i:06d}',
        fee_typ_cd=fee_typ,
        fee_nm=fee_nm,
        acct_typ_cd=random.choice(['SAV', 'CHK', 'MMK', None]),
        fee_am=fee_am,
        eff_dt=fake.date_between(start_date='-2y'),
        exp_dt=None,
        fee_desc=f'Fee for {fee_nm}',
        crtd_ts=datetime.now(),
        updt_ts=datetime.now()
    )
    session.add(fee)

session.commit()
print(f"✓ Created {len(fee_types)} transaction fee types\n")

# ============================================================================
# 5. Create Customers (500)
# ============================================================================
print("Loading Customers...")
customers = []

for i in range(500):
    birth_dt = fake.date_of_birth(minimum_age=18, maximum_age=80)
    customer = Customer(
        cust_id=f'CUST{i:06d}',
        branch_id=random.choice(branches).branch_id,
        first_nm=fake.first_name(),
        last_nm=fake.last_name(),
        birth_dt=birth_dt,
        ssn_last4=str(random.randint(1000, 9999)),
        email_tx=fake.email(),
        phone_nr=fake.phone_number()[:14],
        addr1_tx=fake.street_address(),
        city_nm=fake.city(),
        state_cd=random.choice(states),
        zip_cd=fake.postcode(),
        kyc_stat_cd=random.choice(['P', 'V', 'R']),
        cred_score_nr=random.randint(300, 850),
        cust_since_dt=fake.date_between(start_date='-10y'),
        cust_stat_cd=random.choice(['A', 'I', 'S']),
        cust_seg_cd=random.choice(['GOLD', 'SLVR', 'BRNZ', 'STND']),
        crtd_ts=datetime.now(),
        updt_ts=datetime.now()
    )
    customers.append(customer)
    session.add(customer)

session.commit()
print(f"✓ Created {len(customers)} customers\n")

# ============================================================================
# 6. Create Loan Applications (200 applications)
# ============================================================================
print("Loading Loan Applications...")
loan_apps = []
app_statuses = ['PE', 'AP', 'RJ']  # Pending, Approved, Rejected

for i in range(200):
    appl_dt = fake.date_between(start_date='-2y')
    app_status = random.choice(app_statuses)
    
    loan_app = LoanApplication(
        appl_id=f'APPL{i:06d}',
        cust_id=random.choice(customers).cust_id,
        loan_typ_cd=random.choice(['PERS', 'HOME', 'AUTO', 'BIZZ']),
        appl_am=Decimal(str(round(random.uniform(10000, 500000), 2))),
        appl_dt=appl_dt,
        appl_stat_cd=app_status,
        tenor_mo=random.choice([12, 24, 36, 60, 120]),
        appr_by_ofcr=fake.name() if app_status != 'PE' else None,
        appr_dt=appl_dt + timedelta(days=random.randint(5, 30)) if app_status != 'PE' else None,
        rejection_reason='Credit score too low' if app_status == 'RJ' else None,
        crtd_ts=datetime.now(),
        updt_ts=datetime.now()
    )
    loan_apps.append(loan_app)
    session.add(loan_app)

session.commit()
print(f"✓ Created {len(loan_apps)} loan applications\n")

# ============================================================================
# 7. Create Deposit Accounts (1000)
# ============================================================================
print("Loading Deposit Accounts...")
deposit_accounts = []
deposit_products = [p for p in products if p.prod_typ_cd in ['S', 'C', 'M']]

for i in range(1000):
    open_dt = fake.date_between(start_date='-8y')
    deposit_account = DepositAccount(
        acct_id=f'DA{i:08d}',
        cust_id=random.choice(customers).cust_id,
        prod_cd=random.choice(deposit_products).prod_cd,
        branch_id=random.choice(branches).branch_id,
        acct_nr=str(random.randint(1000000000000000, 9999999999999999)),
        acct_typ_cd=random.choice(['SAV', 'CHK', 'MMK']),
        open_dt=open_dt,
        matur_dt=None if random.random() > 0.3 else open_dt + timedelta(days=random.randint(180, 1825)),
        cur_bal_am=Decimal(str(round(random.uniform(100, 50000), 2))),
        avail_bal_am=Decimal(str(round(random.uniform(100, 50000), 2))),
        int_rate=Decimal(str(round(random.uniform(0.1, 6.5), 3))),
        int_ytd_am=Decimal(str(round(random.uniform(0, 5000), 2))),
        od_lmt_am=Decimal(str(round(random.uniform(0, 10000), 2))) if random.random() > 0.5 else None,
        ccy_cd='USD',
        acct_stat_cd=random.choice(['A', 'C', 'F']),
        last_txn_dt=fake.date_between(start_date='-30d'),
        close_dt=None if random.random() > 0.2 else fake.date_between(start_date='-2y'),
        crtd_ts=datetime.now(),
        updt_ts=datetime.now()
    )
    deposit_accounts.append(deposit_account)
    session.add(deposit_account)

session.commit()
print(f"✓ Created {len(deposit_accounts)} deposit accounts\n")

# ============================================================================
# 8. Create Deposit Transactions (5000)
# ============================================================================
print("Loading Deposit Transactions...")
txn_types = ['D', 'W', 'T', 'I']
txn_channels = ['ATM', 'ONL', 'MOB', 'BRN', 'CHK']

transaction_count = 0
for account in deposit_accounts[:500]:
    num_txns = random.randint(5, 15)
    
    for txn_idx in range(num_txns):
        txn_dt = fake.date_time_between(start_date='-6m')
        transaction = DepositTransaction(
            txn_id=f'TXN{transaction_count:09d}',
            acct_id=account.acct_id,
            txn_dt=txn_dt,
            val_dt=txn_dt.date(),
            txn_typ_cd=random.choice(txn_types),
            txn_chnl_cd=random.choice(txn_channels),
            txn_am=Decimal(str(round(random.uniform(10, 5000), 2))),
            run_bal_am=Decimal(str(round(random.uniform(100, 50000), 2))),
            txn_desc_tx=fake.sentence(nb_words=5),
            ref_nr=f'REF{random.randint(100000, 999999)}',
            txn_stat_cd=random.choice(['P', 'C', 'F']),
            crtd_ts=datetime.now()
        )
        session.add(transaction)
        transaction_count += 1

session.commit()
print(f"✓ Created {transaction_count} deposit transactions\n")

# ============================================================================
# 9. Create Loan Accounts (300) - linked to approved applications
# ============================================================================
print("Loading Loan Accounts...")
loan_products = [p for p in products if p.prod_typ_cd in ['L']]
approved_apps = session.query(LoanApplication).filter_by(appl_stat_cd='AP').all()

loan_accounts = []
for i in range(min(300, len(approved_apps))):
    appl = approved_apps[i]
    disb_dt = appl.appr_dt
    tenure_mo = appl.tenor_mo
    
    coll_val = Decimal(str(round(random.uniform(20000, 500000), 2))) if random.random() > 0.3 else None
    
    loan_account = LoanAccount(
        loan_id=f'LOAN{i:06d}',
        appl_id=appl.appl_id,
        cust_id=appl.cust_id,
        branch_id=random.choice(branches).branch_id,
        prod_cd=random.choice(loan_products).prod_cd,
        loan_nr=str(random.randint(10000000000000, 99999999999999)),
        loan_typ_cd=appl.loan_typ_cd,
        disb_dt=disb_dt,
        matur_dt=disb_dt + timedelta(days=tenure_mo*30),
        orig_am=appl.appl_am,
        outst_bal_am=Decimal(str(round(float(appl.appl_am) * random.uniform(0.5, 0.9), 2))),
        int_rate=Decimal(str(round(random.uniform(3.5, 12.5), 3))),
        rate_typ_cd=random.choice(['F', 'V']),
        tenr_mo=tenure_mo,
        emi_am=Decimal(str(round(random.uniform(500, 10000), 2))),
        emi_due_dy=random.randint(1, 28),
        nxt_due_dt=fake.date_between(start_date='-30d', end_date='+30d'),
        tot_paid_am=Decimal(str(round(random.uniform(0, 100000), 2))),
        tot_int_paid_am=Decimal(str(round(random.uniform(0, 50000), 2))),
        coll_typ_cd=random.choice([None, 'PROP', 'VEHI', 'GOLD']),
        coll_val_am=coll_val,
        loan_ofcr_tx=fake.name(),
        loan_stat_cd=random.choice(['AC', 'CL', 'DF', 'AR']),
        crtd_ts=datetime.now(),
        updt_ts=datetime.now()
    )
    loan_accounts.append(loan_account)
    session.add(loan_account)

session.commit()
print(f"✓ Created {len(loan_accounts)} loan accounts\n")

# ============================================================================
# 10. Create Loan Payments (500 payments across loans)
# ============================================================================
print("Loading Loan Payments...")
payment_count = 0
for loan in loan_accounts[:250]:
    num_payments = random.randint(2, 8)
    
    for pmt_idx in range(num_payments):
        pymnt_dt = fake.date_between(start_date='-6m')
        pymnt_am = loan.emi_am * Decimal(str(random.uniform(0.9, 1.1)))
        prin_am = pymnt_am * Decimal(str(random.uniform(0.7, 0.9)))
        int_am = pymnt_am - prin_am
        penalty = Decimal(str(round(random.uniform(0, 500), 2))) if random.random() > 0.7 else Decimal('0')
        
        payment = LoanPayment(
            pymnt_id=f'PMNT{payment_count:06d}',
            loan_id=loan.loan_id,
            pymnt_dt=pymnt_dt,
            pymnt_am=pymnt_am,
            prin_am=prin_am,
            int_am=int_am,
            penalty_am=penalty,
            pymnt_mod_cd=random.choice(['CASH', 'CHQE', 'XFER', 'ACH']),
            pymnt_stat_cd=random.choice(['P', 'C', 'F']),
            crtd_ts=datetime.now(),
            updt_ts=datetime.now()
        )
        session.add(payment)
        payment_count += 1

session.commit()
print(f"✓ Created {payment_count} loan payments\n")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "="*60)
print("COMPREHENSIVE DATA LOADING SUMMARY")
print("="*60)
print(f"Branches:                    {session.query(Branch).count():>6}")
print(f"Products:                    {session.query(Product).count():>6}")
print(f"Interest Rate Configs:       {session.query(InterestRateConfig).count():>6}")
print(f"Transaction Fees:            {session.query(TransactionFee).count():>6}")
print(f"Customers:                   {session.query(Customer).count():>6}")
print(f"Loan Applications:           {session.query(LoanApplication).count():>6}")
print(f"Deposit Accounts:            {session.query(DepositAccount).count():>6}")
print(f"Deposit Transactions:        {session.query(DepositTransaction).count():>6}")
print(f"Loan Accounts:               {session.query(LoanAccount).count():>6}")
print(f"Loan Payments:               {session.query(LoanPayment).count():>6}")
print(f"Account Audit Records:       {session.query(AccountAudit).count():>6}")
print("="*60)
print("✓ All data loaded successfully with business logic!")
print("="*60)

session.close()
