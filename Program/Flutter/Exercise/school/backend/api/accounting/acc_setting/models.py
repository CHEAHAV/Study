from core.model import *

class ACC_SETTING_PARENT():
    base_currency               = Column(String(64))
    auto_year_end               = Column(Boolean)
    month_of_year_end           = Column(Integer)
    close_till_unbalance        = Column(Boolean)
    inventory_foc_price         = Column(String(10))

    income_summary_coa          = Column(String(64)) # C1
    current_year_profit_coa     = Column(String(64)) # C2
    retained_earning_coa        = Column(String(64)) # C3
    equivalent_coa              = Column(String(64)) # C4
    loss_on_exchange_coa        = Column(String(64)) # C5
    gain_on_exchange_coa        = Column(String(64)) # C6
    realize_loss_on_exchange_coa = Column(String(64)) # C7
    realize_gain_on_exchange_coa = Column(String(64)) # C8
    
    close_year_trans            = Column(String(64)) # T1
    close_month_trans           = Column(String(64)) # T2
    fund_deposit_trans          = Column(String(64)) # T3
    fund_withdrawal_trans       = Column(String(64)) # T4
    fund_transfer_trans         = Column(String(64)) # T5
    till_open_trans             = Column(String(64)) # T6
    till_close_trans            = Column(String(64)) # T7
    till_transfer_trans         = Column(String(64)) # T8
    cash_deposit_trans          = Column(String(64)) # T9
    cash_withdrawal_trans       = Column(String(64)) # T10
    income_posting_trans        = Column(String(64)) # T11
    expense_posting_trans       = Column(String(64)) # T12
    expense_clearing_trans      = Column(String(64)) # T13
    income_clearing_trans       = Column(String(64)) # T14
    till_wallet_transfer_trans  = Column(String(64)) # T15
    buy_foreign_trans           = Column(String(64)) # T16
    sell_foreign_trans          = Column(String(64)) # T17
    revaluation_trans           = Column(String(64)) # T18
    wallet_transfer_trans       = Column(String(64)) # T19
    wallet_close_trans          = Column(String(64)) # T20
    wallet_open_trans           = Column(String(64)) # T21
    sale_trans                  = Column(String(64)) # T22
    purchase_trans              = Column(String(64)) # T23
    open_register_trans         = Column(String(64)) # T24
    close_register_trans        = Column(String(64)) # T25
    sale_return_trans           = Column(String(64)) # T26
    inventory_adjustment_trans  = Column(String(64)) # T27


class TBL_ACC_SETTING(ACC_SETTING_PARENT,CoreModel):
    pass

class TBL_ACC_SETTING_UNAUTH(ACC_SETTING_PARENT,CoreModel):
    pass

class TBL_ACC_SETTING_HISTORY(ACC_SETTING_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_ACC_SETTING_DELETED(ACC_SETTING_PARENT,CoreModel):
    pass

class TBL_ACC_SETTING_REJECTED(ACC_SETTING_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(String(30), default='', primary_key=True)


class ACC_SETTING_DETAIL_PARENT():
    parent_id                    = Column(String(64))
    currency_id                  = Column(String(64))
    position_coa                 = Column(String(64)) # C1
    shortage_coa                 = Column(String(64)) # C2
    surplus_coa                  = Column(String(64)) # C3
    teller_suspense_coa          = Column(String(64)) # C4
    sale_return_coa              = Column(String(64)) # C5
    sale_discount_receivable_coa = Column(String(64)) # C6
    tax_expense_on_foc_coa       = Column(String(64)) # C7
    vat_input_coa                = Column(String(64)) # C9
    vat_output_coa               = Column(String(64)) # C10
    merchandise_inventory_coa    = Column(String(64)) # C11
    cost_of_goods_sold_coa       = Column(String(64)) # C12
    purchase_payable_coa         = Column(String(64)) # C13
    purchase_discount_coa        = Column(String(64)) # C14
    inventory_foc_coa            = Column(String(64)) # C11
    sale_receivable_coa          = Column(String(64)) # C16
    sale_revenue_coa             = Column(String(64)) # C17
    sale_discount_coa            = Column(String(64)) # C18
    inventory_in_suspend_coa     = Column(String(64)) # C19
    sale_discount_foc_coa        = Column(String(64)) # C20
    rounding_account_coa         = Column(String(64)) # C21
    
	
class TBL_ACC_SETTING_DETAIL(ACC_SETTING_DETAIL_PARENT,CoreModel):
    pass

class TBL_ACC_SETTING_DETAIL_UNAUTH(ACC_SETTING_DETAIL_PARENT,CoreModel):
    pass

class TBL_ACC_SETTING_DETAIL_HISTORY(ACC_SETTING_DETAIL_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_ACC_SETTING_DETAIL_DELETED(ACC_SETTING_DETAIL_PARENT,CoreModel):
    pass

class TBL_ACC_SETTING_DETAIL_REJECTED(ACC_SETTING_DETAIL_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
