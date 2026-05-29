from typing import Any, Dict

from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.currency.models import TBL_CURRENCY
from core.db import db
from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum
from core.lib import getLang as ___


class AccountType(str, Enum):
  Cash = "Cash"
  Income = "Income"
  Expense = "Expense"
  Payable = "Payable"
  Receivable = "Receivable"
  Suspend = "Suspend"
  Clearing = "Clearing"
  Normal = "Normal"
  

class AccountProductType(str, Enum):
  Vault      = "Vault"
  Till       = "Till"
  Wallet     = "Wallet"
  EWallet    = "EWallet"
  Bank       = "Bank"
  BankSaving = "BankSaving"
  DrawDown   = "DrawDown"
  Surplus    = "Surplus"
  Shortage   = "Shortage"
  Saving     = "Saving"
  Suspend    = "Suspend"
  PettyCash  = "PettyCash"
  


class AccountProductSchema(BaseModel):
    id: str= Field( default="", title="ID", min_length=0, max_length=64)
    name: str= Field( default="", title="Account Product Name", min_length=0, max_length=150)
    currency: str= Field( default="", title="Currency", min_length=0, max_length=64)
    account_product_type: AccountProductType = Field( default=AccountProductType.Vault, title="Account Product Type", min_length=0, max_length=64)
    chart_of_account: str= Field( default="", title="Chart Of Account", min_length=0, max_length=64)
    interest_rate: float=0.0
    charged_rate: float=0.0
    tax_rate: float=0.0
    account_type : AccountType= Field( default=AccountType.Cash, title="Account Type", min_length=0, max_length=64)
    interest_day_basis: str= Field( default="", title="Interest Day Basis", min_length=0, max_length=64)
    interest_accrual_basis: str= Field( default="", title="Interest Accrual Basis", min_length=0, max_length=64)
    interest_capitalization: str= Field( default="", title="Interest Capitalization", min_length=0, max_length=64)
    closing_option: str= Field( default="", title="Closing Option", min_length=0, max_length=64)
    dormant_day : float=0.0
    interest_expense_coa : str= Field( default="", title="Interest Expense COA", min_length=0, max_length=64)
    interest_payable_coa: str= Field( default="", title="Interest Payable COA", min_length=0, max_length=64)
    interest_income_coa	: str= Field( default="", title="Interest Income COA", min_length=0, max_length=64)
    interest_receivable_coa: str= Field( default="", title="Interest Receivable COA", min_length=0, max_length=64)
    
    # class Config:
    #     arbitrary_types_allowed = True
    #     schema_extra = {
    #         "example": {
    #             "id": "VAULTUSD",
    #             "name": "Vault Account USD",
    #             "currency": "USD",
    #             "account_product_type": "VAULT",
    #             "chart_of_account": "1111111",
    #             "interest_rate": 0.0,
    #             "charged_rate": 0.0,
    #             "tax_rate": 0.0,
    #             "interest_day_basis": "0",
    #             "interest_accrual_basis": "0",
    #             "interest_capitalization": "0",
    #             "closing_option": "closing_option",
    #             "dormant_day": 0.0,
    #             "account_type": "Cash",
    #             "interest_expense_coa": "",
    #             "interest_payable_coa": "",
    #             "interest_income_coa": "",
    #             "interest_receivable_coa": ""
    #         }
    #     }
        
    # @root_validator(pre=True)
    # def validate_fields(cls, values: Dict[str, Any]):
    #     lang = values.get('lang')
    #     cObj = db.query(TBL_CURRENCY).filter(TBL_CURRENCY.id==values.get('currency')).first()
    #     if not cObj:
    #         raise ValueError('Currency not found')
          
    #     coaObj = db.query(TBL_CHART_OF_ACCOUNT).\
    #       filter(TBL_CHART_OF_ACCOUNT.id==values.get('chart_of_account')).\
    #       filter(TBL_CHART_OF_ACCOUNT.currency==values.get('currency')).\
    #       first()
    #     if not coaObj:
    #         raise ValueError('Chart of Account not found')
        
    #     if values.get('account_product_type') not in ['Vault', 'Till', 'Wallet', 'DrawDown', 'Surplus', 'Shortage', 'Saving']:
    #         raise ValueError('Invalid Account Product Type')
          
    #     if values.get('account_type') not in ['Cash', 'Income', 'Expense', 'Payable', 'Receivable', 'Suspend', 'Clearing', 'Normal']:
    #         raise ValueError('Invalid Account Type')
          
    #     return values
    
    @root_validator(pre=True,allow_reuse=True)
    def validate_values(cls, values:dict):
      error_list = {}
      lang = values.get('lang', 'en')
      name = values.get('name')
      currency = values.get('currency')
      account_product_type = values.get('account_product_type')
      chart_of_account = values.get('chart_of_account')

      if not name : 
          error_list.update(dict(name=f"{___('required_data',{},lang)} name"))
          
      if not currency : 
          error_list.update(dict(currency=f"{___('required_data',{},lang)} currency"))
      
      if not account_product_type : 
          error_list.update(dict(account_product_type=f"{___('required_data',{},lang)} account_product_type"))
          
      if not chart_of_account : 
          error_list.update(dict(chart_of_account=f"{___('required_data',{},lang)} chart_of_account"))
      
      if error_list:
          raise ValueError(error_list)
      
      return values
    
    