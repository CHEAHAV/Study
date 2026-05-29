from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *

class ACCOUNT_PRODUCT_CRUD_API(CRUDAPI):
  list_all = True
  
  def get_header(self):
    return [
      {"field": "id", "text": "ID"},
      {"field": "name", "text": "Account Product Name"},
      {"field": "currency", "text": "Currency"},
      {"field": "description", "model": TBL_CURRENCY, "label":"currency_name", "text":"Currency Name"},
      {"field": "account_product_type", "text": "Account Product Type"},
      {"field": "chart_of_account", "text": "Chart Of Account"},
      {"field": "account_title", "model": TBL_CHART_OF_ACCOUNT, "label":"chart_of_account_name", "text":"Chart Of Account"},
      {"field": "balance_side", "text": "Balance Side", "model": TBL_CHART_OF_ACCOUNT, "label":"balance_side"},
      {"field": "interest_rate", "text": "Interest Rate"},
      {"field": "charged_rate", "text": "Charged Rate"},
      {"field": "tax_rate", "text": "Tax Rate"},
      {"field": "interest_day_basis", "text": "Interest Day Basis"},
      {"field": "interest_accrual_basis", "text": "Interest Accrual Basis"},
      {"field": "interest_capitalization", "text": "Interest Capitalization"},
      {"field": "closing_option", "text": "Closing Option"},
      {"field": "dormant_day", "text": "Dormant Day"},
      {"field": "account_type", "text": "Account Type"},
      {"field": "interest_expense_coa", "text": "Interest Expense COA"},
      {"field": "interest_payable_coa", "text": "Interest Payable COA"},
      {"field": "interest_income_coa", "text": "Interest Income COA"},
      {"field": "interest_receivable_coa", "text": "Interest Receivable COA"},
    ]
    
  def get_list_query(self, model):
    return db.query(model).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.chart_of_account).\
      outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency)
    

crud = ACCOUNT_PRODUCT_CRUD_API('AccountProduct','account-product', TBL_ACCOUNT_PRODUCT,{},schema=AccountProductSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Account Product'])
