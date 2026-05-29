from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from api.currency.models import TBL_CURRENCY
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
from sqlalchemy.orm import aliased

class ACC_SETTING_CRUD_API(CRUDAPI):
    query_fields = ["id"]
    T1  = aliased(TBL_TRANSACTION)
    T2  = aliased(TBL_TRANSACTION)
    T3  = aliased(TBL_TRANSACTION)
    T4  = aliased(TBL_TRANSACTION)
    T5  = aliased(TBL_TRANSACTION)
    T6  = aliased(TBL_TRANSACTION)
    T7  = aliased(TBL_TRANSACTION)
    T8  = aliased(TBL_TRANSACTION)
    T9  = aliased(TBL_TRANSACTION)
    T10 = aliased(TBL_TRANSACTION)
    T11 = aliased(TBL_TRANSACTION)
    T12 = aliased(TBL_TRANSACTION)
    T13 = aliased(TBL_TRANSACTION)
    T14 = aliased(TBL_TRANSACTION)
    T15 = aliased(TBL_TRANSACTION)
    T16 = aliased(TBL_TRANSACTION)
    T17 = aliased(TBL_TRANSACTION)
    T18 = aliased(TBL_TRANSACTION)
    T19 = aliased(TBL_TRANSACTION)
    T20 = aliased(TBL_TRANSACTION)
    T21 = aliased(TBL_TRANSACTION)
    T22 = aliased(TBL_TRANSACTION)
    T23 = aliased(TBL_TRANSACTION)
    T24 = aliased(TBL_TRANSACTION)
    T25 = aliased(TBL_TRANSACTION)
    T26 = aliased(TBL_TRANSACTION) 
    T27 = aliased(TBL_TRANSACTION) 
    
    C1  = aliased(TBL_CHART_OF_ACCOUNT)
    C2  = aliased(TBL_CHART_OF_ACCOUNT)
    C3  = aliased(TBL_CHART_OF_ACCOUNT)
    C4  = aliased(TBL_CHART_OF_ACCOUNT)
    C5  = aliased(TBL_CHART_OF_ACCOUNT)
    C6  = aliased(TBL_CHART_OF_ACCOUNT)
    C7  = aliased(TBL_CHART_OF_ACCOUNT)
    C8  = aliased(TBL_CHART_OF_ACCOUNT)
    C9  = aliased(TBL_CHART_OF_ACCOUNT)
    C10 = aliased(TBL_CHART_OF_ACCOUNT)
    C11 = aliased(TBL_CHART_OF_ACCOUNT)
    C12 = aliased(TBL_CHART_OF_ACCOUNT)
    C13 = aliased(TBL_CHART_OF_ACCOUNT)
    C14 = aliased(TBL_CHART_OF_ACCOUNT)
    C15 = aliased(TBL_CHART_OF_ACCOUNT)
    C16 = aliased(TBL_CHART_OF_ACCOUNT)
    C17 = aliased(TBL_CHART_OF_ACCOUNT)
    C18 = aliased(TBL_CHART_OF_ACCOUNT)
    C19 = aliased(TBL_CHART_OF_ACCOUNT)
    C20 = aliased(TBL_CHART_OF_ACCOUNT)
    C21 = aliased(TBL_CHART_OF_ACCOUNT)

    def get_header(self):
        return [
            {"field": "id", "text":"ID"},
            {"field": "base_currency", "text":"Base Currency"},
            {"field": "description", "model": TBL_CURRENCY, "label":"base_currency_name", "text":"Base Currency Name"},
            {"field": "auto_year_end", "text":"Auto Year End"},
            {"field": "month_of_year_end", "text":"Month Of Year End"},
            {"field": "close_till_unbalance", "text":"Close Till Unbalance"},
            {"field": "inventory_foc_price", "text":"Inventory FOC Price"},

           {"field": "income_summary_coa", "text":"Income Summary COA"},
            {"field": "current_year_profit_coa", "text":"Current Year Profit COA"},
            {"field": "retained_earning_coa", "text":"Retained Earning COA"},
            {"field": "equivalent_coa", "text":"Equivalent COA"},
            {"field": "loss_on_exchange_coa", "text":"Loss On Exchange COA"},
            {"field": "gain_on_exchange_coa", "text":"Gain On Exchange COA"},
            {"field": "realize_loss_on_exchange_coa", "text":"Realize Loss On Exchange COA"},
            {"field": "realize_gain_on_exchange_coa", "text":"Realize Gain On Exchange COA"},
            {'field': '', 'concat': [{'field': 'income_summary_coa'}, {"field": "account_title", "model": self.C1, 'separator':' - '}], "label":"income_summary_coa_name", "text":"Income Summary COA Name"},
            {'field': '', 'concat': [{'field': 'current_year_profit_coa'}, {"field": "account_title", "model": self.C2, 'separator':' - '}], "label":"current_year_profit_coa_name", "text":"Current Year Profit COA Name"},
            {'field': '', 'concat': [{'field': 'retained_earning_coa'}, {"field": "account_title", "model": self.C3, 'separator':' - '}], "label":"retained_earning_coa_name", "text":"Retained Earning COA Name"},
            {'field': '', 'concat': [{'field': 'equivalent_coa'}, {"field": "account_title", "model": self.C4, 'separator':' - '}], "label":"equivalent_coa_name", "text":"Equivalent COA Name"},
            {'field': '', 'concat': [{'field': 'loss_on_exchange_coa'}, {"field": "account_title", "model": self.C5, 'separator':' - '}], "label":"loss_on_exchange_coa_name", "text":"Loss On Exchange COA Name"},
            {'field': '', 'concat': [{'field': 'gain_on_exchange_coa'}, {"field": "account_title", "model": self.C6, 'separator':' - '}], "label":"gain_on_exchange_coa_name", "text":"Gain On Exchange COA Name"},
            {'field': '', 'concat': [{'field': 'realize_loss_on_exchange_coa'}, {"field": "account_title", "model": self.C7, 'separator':' - '}], "label":"realize_loss_on_exchange_coa_name", "text":"Realize Loss On Exchange COA Name"},
            {'field': '', 'concat': [{'field': 'realize_gain_on_exchange_coa'}, {"field": "account_title", "model": self.C8, 'separator':' - '}], "label":"realize_gain_on_exchange_coa_name", "text":"Realize Gain On Exchange COA Name"},

             {"field": "close_year_trans", "text":"Close Year Trans"},
            {"field": "close_month_trans", "text":"Close Month Trans"},
            {"field": "fund_deposit_trans", "text":"Fund Deposit Trans"},
            {"field": "fund_withdrawal_trans", "text":"Fund Withdrawal Trans"},
            {"field": "fund_transfer_trans", "text":"Fund Transfer Trans"},
            {"field": "till_open_trans", "text":"Till Open Trans"},
            {"field": "till_close_trans", "text":"Till Close Trans"},
            {"field": "till_transfer_trans", "text":"Till Transfer Trans"},
            {"field": "cash_deposit_trans", "text":"Cash Transfer Trans"},
            {"field": "cash_withdrawal_trans", "text":"Cash Withdrawal Trans"},
            {"field": "income_posting_trans", "text":"Income Posting Trans"},
            {"field": "expense_posting_trans", "text":"Expense Posting Trans"},
            {"field": "expense_clearing_trans", "text":"Expense Clearing Trans"},
            {"field": "income_clearing_trans", "text":"Income Clearing Trans"},
            {"field": "till_wallet_transfer_trans", "text":"Till Wallet Transfer Trans"},
            {"field": "buy_foreign_trans", "text":"Buy Foreign Trans"},
            {"field": "sell_foreign_trans", "text":"Sell Foreign Trans"},
            {"field": "revaluation_trans", "text":"Revaluation Trans"},
            {"field": "wallet_transfer_trans", "text":"Wallet Transfer Trans"},
            {"field": "wallet_close_trans", "text":"Wallet Close Trans"},
            {"field": "wallet_open_trans", "text":"Wallet Open Trans"},
            {"field": "sale_trans", "text":"Sale Trans"},
            {"field": "purchase_trans", "text":"Purchase Trans"},
            {"field": "open_register_trans", "text":"Open Register Trans"},
            {"field": "close_register_trans", "text":"Close Register Trans"},
            {"field": "sale_return_trans", "text":"Sale Return Trans"},
            {"field": "inventory_adjustment_trans", "text":"Inventory Adjustment Trans"},
            {"field": "description", "model": self.T1, "label":"close_year_trans_name", "text":"Close Yea Trans Name"},
            {"field": "description", "model": self.T2, "label":"close_month_trans_name", "text":"Close Month Trans Name"},
            {"field": "description", "model": self.T3, "label":"fund_deposit_trans_name", "text":"Fund Deposit Trans Name"},
            {"field": "description", "model": self.T4, "label":"fund_withdrawal_trans_name", "text":"Fund Withdrawal Trans Name"},
            {"field": "description", "model": self.T5, "label":"fund_transfer_trans_name", "text":"Fund Transfer Trans Name"},
            {"field": "description", "model": self.T6, "label":"till_open_trans_name", "text":"Till Open Trans Name"},
            {"field": "description", "model": self.T7, "label":"till_close_trans_name", "text":"Till Close Trans Name"},
            {"field": "description", "model": self.T8, "label":"till_transfer_trans_name", "text":"Till Transfer Trans Name"},
            {"field": "description", "model": self.T9, "label":"cash_deposit_trans_name", "text":"Cash Deposit Trans Name"},
            {"field": "description", "model": self.T10, "label":"cash_withdrawal_trans_name", "text":"Cash Withdrawal Trans Name"},
            {"field": "description", "model": self.T11, "label":"income_posting_trans_name", "text":"Income Posting Trans Name"},
            {"field": "description", "model": self.T12, "label":"expense_posting_trans_name", "text":"Expense Posting Trans Name"},
            {"field": "description", "model": self.T13, "label":"expense_clearing_trans_name", "text":"Expense Clearing Trans Name"},
            {"field": "description", "model": self.T14, "label":"income_clearing_trans_name", "text":"Income Clearing Trans Name"},
            {"field": "description", "model": self.T15, "label":"till_wallet_transfer_trans_name", "text":"Till Wallet Transfer Trans Name"},
            {"field": "description", "model": self.T16, "label":"buy_foreign_trans_name", "text":"Buy Foreign Trans Name"},
            {"field": "description", "model": self.T17, "label":"sell_foreign_trans_name", "text":"Sell Foreign Trans Name"},
            {"field": "description", "model": self.T18, "label":"revaluation_trans_name", "text":"Revaluation Trans Name"},
            {"field": "description", "model": self.T19, "label":"wallet_transfer_trans_name", "text":"Wallet Transfer Trans Name"},
            {"field": "description", "model": self.T20, "label":"wallet_close_trans_name", "text":"Wallet Close Trans Name"},
            {"field": "description", "model": self.T21, "label":"wallet_open_trans_name", "text":"Wallet Open Trans Name"},
            {"field": "description", "model": self.T22, "label":"sale_trans_name", "text":"Sale Trans Name"},
            {"field": "description", "model": self.T23, "label":"purchase_trans_name", "text":"Purchase Trans Name"},
            {"field": "description", "model": self.T24, "label":"open_register_trans_name", "text":"Open Register Trans Name"},
            {"field": "description", "model": self.T25, "label":"close_register_trans_name", "text":"Close Register Trans Name"},
            {"field": "description", "model": self.T26, "label":"sale_return_trans_name", "text":"Sale Return Trans Name"},
            {"field": "description", "model": self.T27, "label":"inventory_adjustment_trans_name", "text":"Inventory Adjustment Trans Name"},

        ]
        
    def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_CURRENCY, TBL_CURRENCY.id == model.base_currency).\
            outerjoin(self.C1,  self.C1.id  == model.income_summary_coa).\
            outerjoin(self.C2,  self.C2.id  == model.current_year_profit_coa).\
            outerjoin(self.C3,  self.C3.id  == model.retained_earning_coa).\
            outerjoin(self.C4,  self.C4.id  == model.equivalent_coa).\
            outerjoin(self.C5,  self.C5.id  == model.loss_on_exchange_coa).\
            outerjoin(self.C6,  self.C6.id  == model.gain_on_exchange_coa).\
            outerjoin(self.C7,  self.C7.id  == model.realize_loss_on_exchange_coa).\
            outerjoin(self.C8,  self.C8.id  == model.realize_gain_on_exchange_coa).\
            outerjoin(self.T1,  self.T1.id  == model.close_year_trans).\
            outerjoin(self.T2,  self.T2.id  == model.close_month_trans).\
            outerjoin(self.T3,  self.T3.id  == model.fund_deposit_trans).\
            outerjoin(self.T4,  self.T4.id  == model.fund_withdrawal_trans).\
            outerjoin(self.T5,  self.T5.id  == model.fund_transfer_trans).\
            outerjoin(self.T6,  self.T6.id  == model.till_open_trans).\
            outerjoin(self.T7,  self.T7.id  == model.till_close_trans).\
            outerjoin(self.T8,  self.T8.id  == model.till_transfer_trans).\
            outerjoin(self.T9,  self.T9.id  == model.cash_deposit_trans).\
            outerjoin(self.T10, self.T10.id == model.cash_withdrawal_trans).\
            outerjoin(self.T11, self.T11.id == model.income_posting_trans).\
            outerjoin(self.T12, self.T12.id == model.expense_posting_trans).\
            outerjoin(self.T13, self.T13.id == model.expense_clearing_trans).\
            outerjoin(self.T14, self.T14.id == model.income_clearing_trans).\
            outerjoin(self.T15, self.T15.id == model.till_wallet_transfer_trans).\
            outerjoin(self.T16, self.T16.id == model.buy_foreign_trans).\
            outerjoin(self.T17, self.T17.id == model.sell_foreign_trans).\
            outerjoin(self.T18, self.T18.id == model.revaluation_trans).\
            outerjoin(self.T19, self.T19.id == model.wallet_transfer_trans).\
            outerjoin(self.T20, self.T20.id == model.wallet_close_trans).\
            outerjoin(self.T21, self.T21.id == model.wallet_open_trans).\
            outerjoin(self.T22, self.T22.id == model.sale_trans).\
            outerjoin(self.T23, self.T23.id == model.purchase_trans).\
            outerjoin(self.T24, self.T24.id == model.open_register_trans).\
            outerjoin(self.T25, self.T25.id == model.close_register_trans).\
            outerjoin(self.T26, self.T26.id == model.sale_return_trans) .\
            outerjoin(self.T27, self.T27.id == model.inventory_adjustment_trans)

      
    def get_header_sub(self):
        return {
            'setting_detail': [
                 {'field': 'id', "text":"ID"}, 
                {'field': 'currency_id',"text":"Currency"},
                {'field': 'description', 'model': TBL_CURRENCY, 'label': 'currency_name', "text":"Currency Name"},
                {'field': 'position_coa', "text":"Position COA"},
                { 'concat': [{'field': 'position_coa'}, {'field': 'account_title', 'model': self.C1, 'separator':' - '}], 'label': 'position_coa_name',"text":"Position COA Name"},
                {'field': 'shortage_coa', "text":"Shortage COA"},
                {'field': '', 'concat': [{'field': 'shortage_coa'}, {'field': 'account_title', 'model': self.C2, 'separator':' - '}], 'label': 'shortage_coa_name', "text":"Shortage COA Name"},
                {'field': 'surplus_coa',"text":"Surplus COA"},
                {'field': '', 'concat': [{'field': 'surplus_coa'}, {'field': 'account_title', 'model': self.C3, 'separator':' - '}], 'label': 'surplus_coa_name', "text":"Surplus COA Name"},
                {'field': 'teller_suspense_coa', "text":"Teller Suspense COA"},
                {'field': '', 'concat': [{'field': 'teller_suspense_coa'}, {'field': 'account_title', 'model': self.C4, 'separator':' - '}], 'label': 'teller_suspense_coa_name', "text":"Teller Suspense COA Name"},
                {'field': 'sale_return_coa', "text":"Sale Return COA"},
                {'field': '', 'concat': [{'field': 'sale_return_coa'}, {'field': 'account_title', 'model': self.C5, 'separator':' - '}], 'label': 'sale_return_coa_name',"text":"Sale Return COA Name"},
                {'field': 'sale_discount_receivable_coa', "text":"Sale Discount Receivable COA"},
                {'field': '', 'concat': [{'field': 'sale_discount_receivable_coa'}, {'field': 'account_title', 'model': self.C6, 'separator':' - '}], 'label': 'sale_discount_receivable_coa_name', "text":"Sale Discount Receivable COA Name"},
                {'field': 'tax_expense_on_foc_coa', 'text': 'Tax Expense On FOC COA'},
                {'field': 'vat_input_coa', 'text': 'Vat Input COA'},
                {'field': '', 'concat': [{'field': 'vat_input_coa'}, {'field': 'account_title', 'model': self.C9, 'separator':' - '}], 'label': 'vat_input_coa_name','text': 'Vat Input COA Name'},
                {'field': 'vat_output_coa','text': 'Vat Input COA'},
                {'field': '', 'concat': [{'field': 'vat_output_coa'}, {'field': 'account_title', 'model': self.C10, 'separator':' - '}], 'label': 'vat_output_coa_name' ,'text': 'Vat Input COA Name'},
                {'field': 'merchandise_inventory_coa', 'text': 'Merchandise Inventory COA'},
                {'field': '', 'concat': [{'field': 'merchandise_inventory_coa'}, {'field': 'account_title', 'model': self.C11, 'separator':' - '}], 'label': 'merchandise_inventory_coa_name', 'text': 'Merchandise Inventory COA Name'},
                {'field': 'cost_of_goods_sold_coa', 'text': 'Cost Of Goods Sole COA'},
                {'field': '', 'concat': [{'field': 'cost_of_goods_sold_coa'}, {'field': 'account_title', 'model': self.C12, 'separator':' - '}], 'label': 'cost_of_goods_sold_coa_name','text': 'Cost Of Goods Sole COA Name'},
                {'field': 'purchase_payable_coa', 'text': 'Purchase Payable COA'},
                {'field': '', 'concat': [{'field': 'purchase_payable_coa'}, {'field': 'account_title', 'model': self.C13, 'separator':' - '}], 'label': 'purchase_payable_coa_name', 'text': 'Purchase Payable COA Name'},
                {'field': 'purchase_discount_coa','text': 'Purchase Discount COA'},
                {'field': '', 'concat': [{'field': 'purchase_discount_coa'}, {'field': 'account_title', 'model': self.C14, 'separator':' - '}], 'label': 'purchase_discount_coa_name', 'text': 'Purchase Discount COA Name'},
                {'field': 'inventory_foc_coa', 'text': 'Inventory FOC COA'},
                {'field': '', 'concat': [{'field': 'inventory_foc_coa'}, {'field': 'account_title', 'model': self.C15, 'separator':' - '}], 'label': 'inventory_foc_coa_name', 'text': 'Inventory FOC COA Name'},
                {'field': 'sale_receivable_coa', 'text': 'Sale Receivable COA'},
                {'field': '', 'concat': [{'field': 'sale_receivable_coa'}, {'field': 'account_title', 'model': self.C16, 'separator':' - '}], 'label': 'sale_receivable_coa_name', 'text': 'Sale Receivable COA Name'},
                {'field': 'sale_revenue_coa','text': 'Sale Revenue COA'},
                {'field': '', 'concat': [{'field': 'sale_revenue_coa'}, {'field': 'account_title', 'model': self.C17, 'separator':' - '}], 'label': 'sale_revenue_coa_name', 'text': 'Sale Revenue COA Name'},
                {'field': 'sale_discount_coa', 'text': 'Sale Discount COA'},
                {'field': '', 'concat': [{'field': 'sale_discount_coa'}, {'field': 'account_title', 'model': self.C18, 'separator':' - '}], 'label': 'sale_discount_coa_name', 'text': 'Sale Discount COA Name'},
                {'field': 'inventory_in_suspend_coa', 'text': 'Inventory In Suspend COA'},
                {'field': '', 'concat': [{'field': 'inventory_in_suspend_coa'}, {'field': 'account_title', 'model': self.C19, 'separator':' - '}], 'label': 'inventory_in_suspend_coa_name', 'text': 'Inventory In Suspend COA Name'},
                {'field': 'sale_discount_foc_coa', 'text': 'Sale Discount FOC COA'},
                {'field': '', 'concat': [{'field': 'sale_discount_foc_coa'}, {'field': 'account_title', 'model': self.C20, 'separator':' - '}], 'label': 'sale_discount_foc_coa_name', 'text': 'Sale Discount FOC COA Name'},
                {'field': 'rounding_account_coa', 'text': 'Rounding Account COA'},
                {'field': '', 'concat': [{'field': 'rounding_account_coa'}, {'field': 'account_title', 'model': self.C21, 'separator':' - '}], 'label': 'rounding_account_coa_name', 'text': 'Rounding Account COA Name'},

            ]
        }
        
    def get_vsi_query(self, record_type=''):
        model = getattr(self.moduleList, str(self.sub_models.get('setting_detail').__name__) + record_type)
        return { 
            'setting_detail': db.query(model).\
                outerjoin(TBL_CURRENCY, TBL_CURRENCY.id == model.currency_id).\
                outerjoin(self.C1,  self.C1.id  == model.position_coa).\
                outerjoin(self.C2,  self.C2.id  == model.shortage_coa).\
                outerjoin(self.C3,  self.C3.id  == model.surplus_coa).\
                outerjoin(self.C4,  self.C4.id  == model.teller_suspense_coa).\
                outerjoin(self.C5,  self.C5.id  == model.sale_return_coa).\
                outerjoin(self.C6,  self.C6.id  == model.sale_discount_receivable_coa).\
                outerjoin(self.C7,  self.C7.id  == model.tax_expense_on_foc_coa).\
                outerjoin(self.C9,  self.C9.id  == model.vat_input_coa).\
                outerjoin(self.C10, self.C10.id == model.vat_output_coa).\
                outerjoin(self.C11, self.C11.id == model.merchandise_inventory_coa).\
                outerjoin(self.C12, self.C12.id == model.cost_of_goods_sold_coa).\
                outerjoin(self.C13, self.C13.id == model.purchase_payable_coa).\
                outerjoin(self.C14, self.C14.id == model.purchase_discount_coa).\
                outerjoin(self.C15, self.C15.id == model.inventory_foc_coa).\
                outerjoin(self.C16, self.C16.id == model.sale_receivable_coa).\
                outerjoin(self.C17, self.C17.id == model.sale_revenue_coa).\
                outerjoin(self.C18, self.C18.id == model.sale_discount_coa).\
                outerjoin(self.C19, self.C19.id == model.inventory_in_suspend_coa).\
                outerjoin(self.C20, self.C20.id == model.sale_discount_foc_coa).\
                outerjoin(self.C21, self.C21.id == model.rounding_account_coa)
        }
        

crud = ACC_SETTING_CRUD_API('AccSetting','acc-setting', TBL_ACC_SETTING,
    { 'setting_detail':TBL_ACC_SETTING_DETAIL },
    schema=AccSettingSchema, 
    sub_schema=AccSettingDetailListSchema
)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['AccSetting'])

@app.get("/api/v1/wb/get-base-currency", tags=['Base Currency'])
async def get_base_currency(current_user: User = Depends(get_current_active_user)):
    try:
        acc_obj = db.query(TBL_ACC_SETTING).first()
        return acc_obj.base_currency
    
    except Exception as e:
        raise e
    
    finally:
        db.close()    
    