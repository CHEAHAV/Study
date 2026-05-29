from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum


class YesNoOpt(str, Enum):
  Yes = "Y"
  No = "N"

class EnDisableOpt(str, Enum):
  Enable = "E"
  Disable = "D"


class AccountingPeriodSchema(BaseModel):
    id: str 
    current_month 		: EnDisableOpt = Field(default=EnDisableOpt.Enable, title="Current Month", min_length=1, max_length=3)
    previous_month 		: EnDisableOpt = Field(default=EnDisableOpt.Disable, title="Previous Month", min_length=1, max_length=3)
    previous_year 		: EnDisableOpt = Field(default=EnDisableOpt.Disable, title="Previous Year", min_length=1, max_length=3)
    # adjusted_prev_month	: YesNoOpt = Field(default=YesNoOpt.No, title="Adjusted Prev Month", min_length=1, max_length=3)
    # adjusted_prev_year	: YesNoOpt = Field(default=YesNoOpt.No, title="Adjusted Prev Year", min_length=1, max_length=3)