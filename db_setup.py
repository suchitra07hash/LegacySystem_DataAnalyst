from sqlalchemy import create_engine, Column, String, Integer, Float, Date, DateTime, Text, Numeric, SmallInteger, CheckConstraint, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import os

Base = declarative_base()

# Database connection - SQLite3
DATABASE_URL = 'sqlite:///banking.db'
engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)

class Branch(Base):
    __tablename__ = 'fsbk_branch'
    branch_id = Column(String(8), primary_key=True)
    branch_nm = Column(String(60), nullable=False)
    city_nm = Column(String(40), nullable=False)
    state_cd = Column(String(2), nullable=False)
    zip_cd = Column(String(10), nullable=False)
    phone_nr = Column(String(14))
    routing_nr = Column(String(9), nullable=False)
    open_dt = Column(Date, nullable=False)
    branch_stat_cd = Column(String(1), nullable=False, default='A')
    rgn_cd = Column(String(4), nullable=False)
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')
    updt_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class Product(Base):
    __tablename__ = 'fsbk_product'
    prod_cd = Column(String(12), primary_key=True)
    prod_nm = Column(String(80), nullable=False)
    prod_typ_cd = Column(String(1), nullable=False)
    prod_sub_typ = Column(String(20), nullable=False)
    min_amt = Column(Numeric(15,2), nullable=False)
    max_amt = Column(Numeric(15,2), nullable=False)
    base_rate = Column(Numeric(5,3), nullable=False)
    tenure_mo = Column(SmallInteger)
    prod_desc = Column(String(255))
    eff_dt = Column(Date, nullable=False)
    exp_dt = Column(Date)
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class Customer(Base):
    __tablename__ = 'fsbk_customer'
    cust_id = Column(String(10), primary_key=True)
    branch_id = Column(String(8), ForeignKey('fsbk_branch.branch_id'), nullable=False)
    first_nm = Column(String(40), nullable=False)
    last_nm = Column(String(40), nullable=False)
    birth_dt = Column(Date, nullable=False)
    ssn_last4 = Column(String(4), nullable=False)
    email_tx = Column(String(100), nullable=False)
    phone_nr = Column(String(14), nullable=False)
    addr1_tx = Column(String(80), nullable=False)
    city_nm = Column(String(40), nullable=False)
    state_cd = Column(String(2), nullable=False)
    zip_cd = Column(String(10), nullable=False)
    kyc_stat_cd = Column(String(1), nullable=False, default='P')
    cred_score_nr = Column(SmallInteger)
    cust_since_dt = Column(Date, nullable=False)
    cust_stat_cd = Column(String(1), nullable=False, default='A')
    cust_seg_cd = Column(String(4))
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')
    updt_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class DepositAccount(Base):
    __tablename__ = 'fsbk_depst_acct'
    acct_id = Column(String(12), primary_key=True)
    cust_id = Column(String(10), ForeignKey('fsbk_customer.cust_id'), nullable=False)
    prod_cd = Column(String(12), ForeignKey('fsbk_product.prod_cd'), nullable=False)
    branch_id = Column(String(8), ForeignKey('fsbk_branch.branch_id'), nullable=False)
    acct_nr = Column(String(16), nullable=False, unique=True)
    acct_typ_cd = Column(String(3), nullable=False)
    open_dt = Column(Date, nullable=False)
    matur_dt = Column(Date)
    cur_bal_am = Column(Numeric(15,2), nullable=False, default=0)
    avail_bal_am = Column(Numeric(15,2), nullable=False, default=0)
    int_rate = Column(Numeric(5,3), nullable=False)
    int_ytd_am = Column(Numeric(15,2), default=0)
    od_lmt_am = Column(Numeric(15,2), default=0)
    ccy_cd = Column(String(3), nullable=False, default='USD')
    acct_stat_cd = Column(String(1), nullable=False, default='A')
    last_txn_dt = Column(Date)
    close_dt = Column(Date)
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')
    updt_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class DepositTransaction(Base):
    __tablename__ = 'fsbk_depst_txn'
    txn_id = Column(String(20), primary_key=True)
    acct_id = Column(String(12), ForeignKey('fsbk_depst_acct.acct_id'), nullable=False)
    txn_dt = Column(DateTime, nullable=False)
    val_dt = Column(Date, nullable=False)
    txn_typ_cd = Column(String(1), nullable=False)
    txn_chnl_cd = Column(String(3), nullable=False)
    txn_am = Column(Numeric(15,2), nullable=False)
    run_bal_am = Column(Numeric(15,2), nullable=False)
    txn_desc_tx = Column(String(100))
    ref_nr = Column(String(20))
    txn_stat_cd = Column(String(1), nullable=False, default='P')
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class LoanAccount(Base):
    __tablename__ = 'fsbk_loan_acct'
    loan_id = Column(String(12), primary_key=True)
    appl_id = Column(String(12), ForeignKey('fsbk_loan_appl.appl_id'))
    cust_id = Column(String(10), ForeignKey('fsbk_customer.cust_id'), nullable=False)
    branch_id = Column(String(8), ForeignKey('fsbk_branch.branch_id'), nullable=False)
    prod_cd = Column(String(12), ForeignKey('fsbk_product.prod_cd'), nullable=False)
    loan_nr = Column(String(14), nullable=False, unique=True)
    loan_typ_cd = Column(String(4), nullable=False)
    disb_dt = Column(Date, nullable=False)
    matur_dt = Column(Date, nullable=False)
    orig_am = Column(Numeric(15,2), nullable=False)
    outst_bal_am = Column(Numeric(15,2), nullable=False)
    int_rate = Column(Numeric(5,3), nullable=False)
    rate_typ_cd = Column(String(1), nullable=False)
    tenr_mo = Column(SmallInteger, nullable=False)
    emi_am = Column(Numeric(15,2), nullable=False)
    emi_due_dy = Column(SmallInteger, nullable=False)
    nxt_due_dt = Column(Date, nullable=False)
    tot_paid_am = Column(Numeric(15,2), nullable=False, default=0)
    tot_int_paid_am = Column(Numeric(15,2), nullable=False, default=0)
    coll_typ_cd = Column(String(4))
    coll_val_am = Column(Numeric(15,2))
    loan_ofcr_tx = Column(String(40))
    loan_stat_cd = Column(String(2), nullable=False, default='AC')
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')
    updt_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class LoanApplication(Base):
    __tablename__ = 'fsbk_loan_appl'
    appl_id = Column(String(12), primary_key=True)
    cust_id = Column(String(10), ForeignKey('fsbk_customer.cust_id'), nullable=False)
    loan_typ_cd = Column(String(4), nullable=False)
    appl_am = Column(Numeric(15,2), nullable=False)
    appl_dt = Column(Date, nullable=False)
    appl_stat_cd = Column(String(2), nullable=False, default='PE')  # PE=Pending, AP=Approved, RJ=Rejected
    tenor_mo = Column(SmallInteger, nullable=False)
    appr_by_ofcr = Column(String(40))
    appr_dt = Column(Date)
    rejection_reason = Column(String(255))
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')
    updt_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class InterestRateConfig(Base):
    __tablename__ = 'fsbk_int_rate_cfg'
    rate_cfg_id = Column(String(12), primary_key=True)
    prod_cd = Column(String(12), ForeignKey('fsbk_product.prod_cd'), nullable=False)
    eff_dt = Column(Date, nullable=False)
    int_rate = Column(Numeric(5,3), nullable=False)
    min_tenor_mo = Column(SmallInteger)
    max_tenor_mo = Column(SmallInteger)
    cust_seg_cd = Column(String(4))  # Optional: segment-based pricing
    exp_dt = Column(Date)
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')
    updt_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class TransactionFee(Base):
    __tablename__ = 'fsbk_txn_fee'
    fee_id = Column(String(12), primary_key=True)
    fee_typ_cd = Column(String(4), nullable=False)  # MAINT, OVERDR, TSFR, CHEQ, etc
    fee_nm = Column(String(60), nullable=False)
    acct_typ_cd = Column(String(3))  # Optional: specific to account type
    fee_am = Column(Numeric(10,2), nullable=False)
    eff_dt = Column(Date, nullable=False)
    exp_dt = Column(Date)
    fee_desc = Column(String(255))
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')
    updt_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class LoanPayment(Base):
    __tablename__ = 'fsbk_loan_pymnt'
    pymnt_id = Column(String(12), primary_key=True)
    loan_id = Column(String(12), ForeignKey('fsbk_loan_acct.loan_id'), nullable=False)
    pymnt_dt = Column(Date, nullable=False)
    pymnt_am = Column(Numeric(15,2), nullable=False)
    prin_am = Column(Numeric(15,2), nullable=False)
    int_am = Column(Numeric(15,2), nullable=False)
    penalty_am = Column(Numeric(10,2), default=0)
    pymnt_mod_cd = Column(String(4), nullable=False)  # CASH, CHQE, XFER, etc
    pymnt_stat_cd = Column(String(1), nullable=False, default='P')  # P=Pending, C=Completed, F=Failed
    crtd_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')
    updt_ts = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

class AccountAudit(Base):
    __tablename__ = 'fsbk_acct_audit'
    audit_id = Column(String(12), primary_key=True)
    acct_id = Column(String(12), ForeignKey('fsbk_depst_acct.acct_id'), nullable=False)
    event_typ_cd = Column(String(10), nullable=False)  # UPDATE, DELETE, STATUS_CHANGE, etc
    old_val_tx = Column(Text)
    new_val_tx = Column(Text)
    changed_by_user = Column(String(40))
    event_dt = Column(DateTime, nullable=False, default='CURRENT_TIMESTAMP')

def create_triggers():
    """Create SQLite triggers for banking business logic"""
    conn = engine.raw_connection()
    cursor = conn.cursor()
    
    triggers = [
        # Trigger 1: Update last_txn_dt when a transaction is inserted
        """
        CREATE TRIGGER IF NOT EXISTS trg_update_last_txn_dt
        AFTER INSERT ON fsbk_depst_txn
        FOR EACH ROW
        BEGIN
            UPDATE fsbk_depst_acct 
            SET last_txn_dt = NEW.val_dt, updt_ts = CURRENT_TIMESTAMP
            WHERE acct_id = NEW.acct_id;
        END
        """,
        
        # Trigger 2: Auto-create account audit record when account is updated
        """
        CREATE TRIGGER IF NOT EXISTS trg_acct_audit_insert
        AFTER UPDATE ON fsbk_depst_acct
        FOR EACH ROW
        WHEN OLD.cur_bal_am != NEW.cur_bal_am OR OLD.acct_stat_cd != NEW.acct_stat_cd
        BEGIN
            INSERT INTO fsbk_acct_audit (audit_id, acct_id, event_typ_cd, old_val_tx, new_val_tx, changed_by_user, event_dt)
            VALUES (
                'AUD' || strftime('%Y%m%d%H%M%S', 'now') || CAST(ABS(RANDOM()) % 10000 AS TEXT),
                NEW.acct_id,
                CASE WHEN OLD.acct_stat_cd != NEW.acct_stat_cd THEN 'STATUS_CHANGE' ELSE 'BALANCE_UPDATE' END,
                'OldBalance: ' || OLD.cur_bal_am || ' Status: ' || OLD.acct_stat_cd,
                'NewBalance: ' || NEW.cur_bal_am || ' Status: ' || NEW.acct_stat_cd,
                'SYSTEM',
                CURRENT_TIMESTAMP
            );
        END
        """,
        
        # Trigger 3: Update loan account balance when payment is made
        """
        CREATE TRIGGER IF NOT EXISTS trg_update_loan_balance
        AFTER INSERT ON fsbk_loan_pymnt
        FOR EACH ROW
        WHEN NEW.pymnt_stat_cd = 'C'
        BEGIN
            UPDATE fsbk_loan_acct
            SET outst_bal_am = outst_bal_am - NEW.prin_am,
                tot_paid_am = tot_paid_am + NEW.prin_am + NEW.int_am,
                tot_int_paid_am = tot_int_paid_am + NEW.int_am,
                updt_ts = CURRENT_TIMESTAMP
            WHERE loan_id = NEW.loan_id;
        END
        """,
        
        # Trigger 4: Auto-update next due date after payment
        """
        CREATE TRIGGER IF NOT EXISTS trg_update_next_due_dt
        AFTER INSERT ON fsbk_loan_pymnt
        FOR EACH ROW
        WHEN NEW.pymnt_stat_cd = 'C'
        BEGIN
            UPDATE fsbk_loan_acct
            SET nxt_due_dt = date(NEW.pymnt_dt, '+1 month')
            WHERE loan_id = NEW.loan_id;
        END
        """,
        
        # Trigger 5: Close loan when fully paid
        """
        CREATE TRIGGER IF NOT EXISTS trg_close_loan_when_paid
        AFTER UPDATE ON fsbk_loan_acct
        FOR EACH ROW
        WHEN NEW.outst_bal_am <= 0 AND OLD.outst_bal_am > 0
        BEGIN
            UPDATE fsbk_loan_acct
            SET loan_stat_cd = 'CL'
            WHERE loan_id = NEW.loan_id;
        END
        """,
        
        # Trigger 6: Mark loan as default if payment is overdue by 90 days
        """
        CREATE TRIGGER IF NOT EXISTS trg_mark_loan_default
        AFTER INSERT ON fsbk_loan_pymnt
        FOR EACH ROW
        BEGIN
            UPDATE fsbk_loan_acct
            SET loan_stat_cd = 'DF'
            WHERE loan_id = NEW.loan_id
            AND julianday(CURRENT_DATE) - julianday(nxt_due_dt) > 90;
        END
        """,
        
        # Trigger 7: Update account status if overdraft limit exceeded
        """
        CREATE TRIGGER IF NOT EXISTS trg_update_acct_status_overdraft
        AFTER INSERT ON fsbk_depst_txn
        FOR EACH ROW
        BEGIN
            UPDATE fsbk_depst_acct
            SET acct_stat_cd = 'F'
            WHERE acct_id = NEW.acct_id
            AND cur_bal_am < 0
            AND od_lmt_am IS NULL;
        END
        """
    ]
    
    for trigger in triggers:
        try:
            cursor.execute(trigger)
            print(f"✓ Trigger created successfully")
        except Exception as e:
            print(f"Trigger creation note: {str(e)[:80]}")
    
    conn.commit()
    conn.close()

def create_database():
    Base.metadata.create_all(engine)
    print("Database and tables created successfully.")
    
    # Create SQLite triggers for business logic
    create_triggers()

if __name__ == "__main__":
    create_database()