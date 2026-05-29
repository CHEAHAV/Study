from core.model import *

class ACCOUNTING_PERIOD_PARENT():
    current_month 		= Column(String(3))
    previous_month 		= Column(String(3))
    previous_year 		= Column(String(3))
    adjusted_prev_month	= Column(String(3))
    adjusted_prev_year	= Column(String(3))

class TBL_ACCOUNTING_PERIOD(ACCOUNTING_PERIOD_PARENT,CoreModel):
    pass

class TBL_ACCOUNTING_PERIOD_UNAUTH(ACCOUNTING_PERIOD_PARENT,CoreModel):
    pass

class TBL_ACCOUNTING_PERIOD_HISTORY(ACCOUNTING_PERIOD_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_ACCOUNTING_PERIOD_DELETED(ACCOUNTING_PERIOD_PARENT,CoreModel):
    pass

class TBL_ACCOUNTING_PERIOD_REJECTED(ACCOUNTING_PERIOD_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)

class TBL_ADJUSTMENT(CoreModel):
	id 	= 	Column(Integer, Sequence('TBL_ADJUSTMENT_seq', start=1, increment=1),primary_key=True, index=True, autoincrement=True)
	month  = Column(Integer)
	year   = Column(Integer)
	amount = Column(Numeric(28, 9),default=0)
	
class TBL_ADJUSTMENT_DETAIL(CoreModel):
	id 	= 	Column(Integer, Sequence('TBL_ADJUSTMENT_DETAIL_seq', start=1, increment=1),primary_key=True, index=True, autoincrement=True)
	currency				=	Column(String(3))
	debit_credit			=	Column(String(2))
	chart_of_account		=	Column(String(15))
	loan_class				=	Column(String(5))
	transaction_date		=	Column(String(10))
	transaction_code		=	Column(String(5))
	operation_id			= 	Column(String(20)) # Funtransfer ID, Loan ID,...
	module_type				=	Column(String(5)) # Loan, Funt, Joul, FunDe, ...
	reference				=	Column(String(50))
	account_id				=	Column(String(15)) # DDA, blank
	note					=	Column(String(150))
	amount 					=	Column(Numeric(20,9)) 
	lcy_amount				=	Column(Numeric(20,9))