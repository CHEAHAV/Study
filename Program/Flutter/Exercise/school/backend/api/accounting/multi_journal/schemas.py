from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum


class DebitCreditEnum(str, Enum):
	Dr = "Dr"
	Cr = "Cr"
 
class MultiJournalSchema(BaseModel):
	id: str 
	currency_id : str= Field(default="USD")
	transaction_date: str= Field(default="2025-01-01")
	# exchange_rate: float= Field(default=0)
	total_dr_amount : float= Field(default=0)
	total_cr_amount : float= Field(default=0)
	note : str= Field(default="MJ")
	attachment : str | None = None

class MultiJournalDetailSchema(BaseModel):
	id: str | None = None
	debit_credit: DebitCreditEnum = Field(default="")
	chart_of_account_id : str= Field(default="101")
	amount: float= Field(default=0)
	transaction_code: str= Field(default="MJ")
	reference : str= Field(default="MJ")
	note : str= Field(default="MJ")

class MultiJournalListSchema(BaseModel):
	debit_credit: list[MultiJournalDetailSchema] | None = None




