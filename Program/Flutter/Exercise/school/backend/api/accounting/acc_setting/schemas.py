from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum


class YesNoOpt(str, Enum):
  Yes = True
  No = False


class AccSettingSchema(BaseModel):
    id: str 
    
    base_currency: str
    auto_year_end: bool
    month_of_year_end: str
    close_till_unbalance: bool
    inventory_foc_price: str
    
    income_summary_coa: str
    current_year_profit_coa: str
    retained_earning_coa: str
    equivalent_coa: str
    loss_on_exchange_coa: str
    gain_on_exchange_coa: str
    realize_loss_on_exchange_coa: str
    realize_gain_on_exchange_coa: str
    
    close_year_trans: str
    close_month_trans: str
    fund_deposit_trans: str
    fund_withdrawal_trans: str
    fund_transfer_trans: str
    till_open_trans: str
    till_close_trans: str
    till_transfer_trans: str
    cash_deposit_trans: str
    cash_withdrawal_trans: str
    income_posting_trans: str
    expense_posting_trans: str
    expense_clearing_trans: str
    income_clearing_trans: str
    till_wallet_transfer_trans: str
    buy_foreign_trans: str
    sell_foreign_trans: str
    revaluation_trans: str
    wallet_transfer_trans: str
    wallet_close_trans: str
    wallet_open_trans: str
    sale_trans: str
    sale_return_trans: str
    purchase_trans: str
    open_register_trans: str
    close_register_trans: str
    inventory_adjustment_trans: str
     
 
class AccSettingDetailSchema(BaseModel):
    id                          : str
    currency_id                 : str= Field( default="", title="Currency", min_length=0, max_length=3)
    position_coa                : str= Field( default="", title="Position COA", min_length=0, max_length=15)
    shortage_coa                : str= Field( default="", title="Shortage COA", min_length=0, max_length=15)
    surplus_coa                 : str= Field( default="", title="Surplus COA", min_length=0, max_length=15)
    teller_suspense_coa         : str= Field( default="", title="Teller Suspense COA", min_length=0, max_length=15)
    tax_expense_on_foc_coa      : str
    vat_input_coa               : str
    vat_output_coa              : str
    merchandise_inventory_coa   : str
    cost_of_goods_sold_coa      : str
    purchase_payable_coa        : str
    purchase_discount_coa       : str
    inventory_foc_coa           : str
    sale_receivable_coa         : str
    sale_revenue_coa            : str
    sale_return_coa             : str | None = None
    sale_discount_coa           : str
    sale_discount_receivable_coa: str
    inventory_in_suspend_coa    : str
    sale_discount_foc_coa       : str | None = None
    rounding_account_coa        : str | None = None

class AccSettingDetailListSchema(BaseModel):
    setting_detail: list[AccSettingDetailSchema]  | None = None 

