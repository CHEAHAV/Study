from api.currency.models import TBL_CURRENCY
from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum
from core.db import db
from typing import Dict,Any


class BalancePeriod(str, Enum):
    as_of_balance = "as_of_balance"
    current_month = "current_month"
    current_year = "current_year"
    as_of_prev_month = "as_of_prev_month"
    as_of_prev_year = "as_of_prev_year"
  
  

class GLLineReportSchema(BaseModel):
    id: str 
    title: str
    title_lc: str | None = None
    balance_period: BalancePeriod
        
    @root_validator(pre=True)
    def validate_fields(cls, values: Dict[str, Any]):
        # user = values.get('current_user')
        # print('ooooooooooooo',values)
        return values


class GLLineReportDetailSchema(BaseModel):
    id: str | None = None
    line_number: int
    description: str
    tab_indent: int
    style: str
    color: str
    line_type: str
    list_coa: str
    


class GLLineReportListSchema(BaseModel):
    line_report_detail: list[GLLineReportDetailSchema]  | None = None 