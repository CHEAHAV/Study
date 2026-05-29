from api.currency.models import TBL_CURRENCY
from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum
from core.db import db
from typing import Dict,Any

class YesNoOpt(str, Enum):
  Yes = "Y"
  No = "N"

class BalanceSide(str, Enum):
  Debit = "Dr"
  Credit = "Cr"

class Classification(str, Enum):
    Assets= "A"
    Liability= 'L'
    CapitalEquity='C' 
    Income='I'
    Expense='E'
    OffBalanceSheet='O'

class FundTransferSchema(BaseModel):
    id: str 
    currency: str
    debit_account: str
    debit_coa: str
    credit_account: str
    credit_coa: str
    transaction_date: str
    # transaction_code: str
    amount: float= Field( default=0.0, title="Amount", gt=0)
    # lcy_amount: float=0.0
    # exchange_rate: float=0.0
    reference : str= Field( default="", title="Reference", min_length=0, max_length=50)
    note  : str = Field( default="", title="Note", min_length=0, max_length=200)
    purpose_id : str = Field( default="", title="Purpose", min_length=0)
    attachment : str = Field( default="", title="Attachment")
     
    class Config:
        # arbitrary_types_allowed = True
        orm_mode = True
        schema_extra = {
            "example": {
                "id": "1",
                "currency": "USD",
                "debit_account": "",
                "debit_coa": "11110201",
                "credit_account": "",
                "credit_coa": "51420201",
                "transaction_date": "2024-07-22",
                # "transaction_code": "1",
                "amount": 0.0,
                # "lcy_amount": 0.0,
                # "exchange_rate": 0.0,
                "reference": "reference",
                "note": "note",
                "purpose_id": "PP001",
                "attachment": "attachment"
            }
        }
    @root_validator(pre=True)
    def validate_fields(cls, values: Dict[str, Any]):
        # user = values.get('current_user')
        # print('ooooooooooooo',values)
        return values

    @validator('currency')
    def validate_currency(cls, value: str, values, **kwargs):
        # print('4444444444',values,cls, value, kwargs)
        if not value:
            raise ValueError('This field is required.')
        else:
            cobj = db.query(TBL_CURRENCY).filter(TBL_CURRENCY.id==value).first()
            if not cobj:
                raise ValueError('Invalid Currency')
            
            return value

    # @validator("start_date", "end_date", pre=True)
    # def parse_date(cls, value):
    # 	return datetime.strptime(value, "%Y-%m-%d").date()


