from core.model import *

class ADJUSTMENT_TOOL_PARENT():
    currency_id		    =	Column(String(3))
    transaction_date	=	Column(String(10))
    exchange_rate	    =	Column(Numeric(28,9),default=0)
    total_dr_amount 	= 	Column(Numeric(28,9),default=0)
    total_cr_amount 	= 	Column(Numeric(28,9),default=0)
    note 			    =	Column(String(255))
    attachment		    =	Column(String(200))

class TBL_ADJUSTMENT_TOOL(ADJUSTMENT_TOOL_PARENT,CoreModel):
    pass

class TBL_ADJUSTMENT_TOOL_UNAUTH(ADJUSTMENT_TOOL_PARENT,CoreModel):
    pass

class TBL_ADJUSTMENT_TOOL_HISTORY(ADJUSTMENT_TOOL_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_ADJUSTMENT_TOOL_DELETED(ADJUSTMENT_TOOL_PARENT,CoreModel):
    pass

class TBL_ADJUSTMENT_TOOL_REJECTED(ADJUSTMENT_TOOL_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(String(30), default='', primary_key=True)

class ADJUSTMENT_TOOL_DETAIL_PARENT():
    parent_id           = Column(String(64))
    debit_credit        = Column(String(2))
    account_id          = Column(String(64))
    chart_of_account_id = Column(String(64))
    amount              = Column(Numeric(28,9),default=0)
    exchange_rate       = Column(Numeric(28,9),default=0)
    lcy_amount          = Column(Numeric(28,9),default=0)
    transaction_code    = Column(String(64))
    reference           = Column(String(50))
    note                = Column(String(255))
    product_id          = Column(String(64))
    invoice_id          = Column(String(64))
    customer_id         = Column(String(64))
    supplier_id         = Column(String(64))

class TBL_ADJUSTMENT_TOOL_DETAIL(ADJUSTMENT_TOOL_DETAIL_PARENT,CoreModel):
    pass

class TBL_ADJUSTMENT_TOOL_DETAIL_UNAUTH(ADJUSTMENT_TOOL_DETAIL_PARENT,CoreModel):
    pass

class TBL_ADJUSTMENT_TOOL_DETAIL_HISTORY(ADJUSTMENT_TOOL_DETAIL_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_ADJUSTMENT_TOOL_DETAIL_DELETED(ADJUSTMENT_TOOL_DETAIL_PARENT,CoreModel):
    pass

class TBL_ADJUSTMENT_TOOL_DETAIL_REJECTED(ADJUSTMENT_TOOL_DETAIL_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)

