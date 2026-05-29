from .models import *
from pydantic import BaseModel,EmailStr, root_validator, validator
from enum import Enum


class YesNoOpt(str, Enum):
  Yes = "Y"
  No  = "N"

class BalanceSide(str, Enum):
  Debit  = "Dr"
  Credit = "Cr"
  
class PostingSide(str, Enum):
  Debit  = "Dr"
  Credit = "Cr"
  Both   = "Both"

class Classification(str, Enum):
	Assets          = "A"
	Liability       = 'L'
	CapitalEquity   = 'C'
	Income          = 'I'
	Expense         = 'E'
	OffBalanceSheet = 'O'

class ChartOfAccountSchema(BaseModel):
	id                    : str
	account_title         : str
	account_type          : str
	account_classification: Classification = Classification.Assets
	main_account          : str | None = None
	currency              : str
	posting_side          : PostingSide  = PostingSide.Both
	balance_side          : BalanceSide = BalanceSide.Debit
	allow_negative_balance: YesNoOpt = YesNoOpt.Yes
	allow_posting         : YesNoOpt = YesNoOpt.Yes
	allow_direct_posting  : YesNoOpt = YesNoOpt.Yes
	active                : YesNoOpt = YesNoOpt.Yes
	description           : str | None = None

