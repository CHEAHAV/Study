from core.model import *

class ACCOUNT_PRODUCT_PARENT():
    name	                = Column(String(150))
    currency 				= Column(String(3))
    account_product_type	= Column(String(15))#Vault, Till, Wallet , DrawDown, Surplus, Shortage, Saving
    chart_of_account		= Column(String(20))
    interest_rate			= Column(Numeric(28,9), default='0.0')
    charged_rate			= Column(Numeric(28,9), default='0.0')
    tax_rate				= Column(Numeric(28,9), default='0.0')
    interest_day_basis 		= Column(String(8))
    interest_accrual_basis 	= Column(String(8))
    interest_capitalization = Column(String(8))
    closing_option 			= Column(String(20))
    dormant_day 			= Column(Numeric(20,0), default='0.0')
    account_type 			= Column(String(20))#Cash,Income,Expense,Payable,Receivable,Suspend,Clearing,Normal
    interest_expense_coa 	= Column(String(150))
    interest_payable_coa	= Column(String(150))
    interest_income_coa		= Column(String(150))
    interest_receivable_coa = Column(String(150))

class TBL_ACCOUNT_PRODUCT(ACCOUNT_PRODUCT_PARENT,CoreModel):
    pass

class TBL_ACCOUNT_PRODUCT_UNAUTH(ACCOUNT_PRODUCT_PARENT,CoreModel):
    pass

class TBL_ACCOUNT_PRODUCT_HISTORY(ACCOUNT_PRODUCT_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_ACCOUNT_PRODUCT_DELETED(ACCOUNT_PRODUCT_PARENT,CoreModel):
    pass

class TBL_ACCOUNT_PRODUCT_REJECTED(ACCOUNT_PRODUCT_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
