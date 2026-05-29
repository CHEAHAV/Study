from api.currency.models import TBL_CURRENCY
from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum
from core.db import db
from typing import Dict,Any


class FundWithdrawalSchema(BaseModel):
    id: str 
    currency: str
    debit_account: str
    debit_coa: str
    credit_account: str
    credit_coa: str
    transaction_date: str
    amount: float= Field( default=0.0, title="Amount", gt=0)
    reference : str= Field( default="", title="Reference", min_length=0, max_length=50)
    note  : str = Field( default="", title="Note", min_length=0, max_length=200)
    purpose : str = Field( default="", title="Purpose", min_length=0)
     
    class Config:
        # arbitrary_types_allowed = True
        orm_mode = True
        schema_extra = {
            "example": {
                "id": "FD001",
                "currency": "USD",
                "debit_account": "",
                # "debit_coa": "11110201",
                # "credit_account": "",
                # "credit_coa": "51420201",
                "transaction_date": "2024-07-22",
                "amount": 0.0,
                "reference": "",
                "note": "",
                "purpose": ""
            }
        }
    
    @root_validator(pre=True)
    def validate_fields(cls, values: Dict[str, Any]):
        # user = values.get('current_user')
        # print('ooooooooooooo',values)
        return values

    


