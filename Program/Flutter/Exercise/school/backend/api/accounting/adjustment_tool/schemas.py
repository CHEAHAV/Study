from .models import *
from pydantic import BaseModel, Field
from enum import Enum


class DebitCreditEnum(str, Enum):
	Dr = "Dr"
	Cr = "Cr"
 
class AdjustmentToolSchema(BaseModel):
	id              : str
	currency_id     : str= Field(default="USD")
	transaction_date: str= Field(default="2025-01-01")
	total_dr_amount : float= Field(default=0)
	total_cr_amount : float= Field(default=0)
	note            : str= Field(default="AJT")
	attachment      : str | None = None

class AdjustmentToolDetailSchema(BaseModel):
	id                 : str | None = None
	debit_credit       : DebitCreditEnum = Field(default="")
	account_id         : str | None = None
	chart_of_account_id: str    = Field(default="101")
	amount             : float      = Field(default=0)
	exchange_rate      : float      = Field(default=0)
	lcy_amount         : float      = Field(default=0)
	transaction_code   : str        = Field(default="")
	reference          : str | None = None
	note               : str | None = None
	product_id         : str | None = None
	invoice_id         : str | None = None
	customer_id        : str | None = None
	supplier_id        : str | None = None

class AdjustmentToolListSchema(BaseModel):
	debit_credit: list[AdjustmentToolDetailSchema] | None = None




