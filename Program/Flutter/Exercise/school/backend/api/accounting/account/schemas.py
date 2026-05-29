from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum


class YesNoOpt(str, Enum):
  Yes = "Y"
  No = "N"

class BalanceSide(str, Enum):
  Debit = "Dr"
  Credit = "Cr"


class AccountSchema(BaseModel):
	id: str 
	customer_id: str= Field( default="", title="Customer", min_length=0, max_length=64)
	account_name: str= Field( default="", title="Account Name", min_length=0, max_length=100)
	chart_of_account: str= Field( default="", title="Chart Of Account", min_length=0, max_length=20)
	balance_side: BalanceSide = Field( default=BalanceSide.Debit, title="Balance Side", min_length=0, max_length=2)
	currency : str= Field( default="", title="Currency", min_length=0, max_length=3)
	interest_rate : str= Field( default="", title="Interest Rate", min_length=0, max_length=11)
	fixed_rate : str= Field( default="", title="Fixed Rate", min_length=0, max_length=3)
	charge   : float=0.0
	open_date  : str= Field( default="", title="Open Date", min_length=0, max_length=15)
	accrue_interest : float=0.0
	accrue_cur_month : float=0.0
	accrue_int_book : float=0.0
	accrue_cur_capital: float=0.0
	next_accrue_date: str= Field( default="", title="Next Accrue Date", min_length=0, max_length=20)
	product : str= Field( default="", title="Product", min_length=0, max_length=64)
	balance : float=0.0
	available_bal : float=0.0
	blocked_bal : float=0.0
	account_status : str= Field( default="", title="Account Status", min_length=0, max_length=5)
	closing_date  : str= Field( default="", title="Closing Date", min_length=0, max_length=15)
	block : bool= False
	block_reason : str= Field( default="", title="Block Reason", min_length=0, max_length=100)
	last_tran_date : str= Field( default="", title="Last Tran Date", min_length=0, max_length=15)
	dormant : str= Field( default="", title="Dormant", min_length=0, max_length=3)
	officer_id : str= Field( default="", title="Officer ID", min_length=0, max_length=64)
	tax : str= Field( default="", title="Tax", min_length=0, max_length=64)
	maturity_date : str= Field( default="", title="Maturity Date", min_length=0, max_length=10)
	limited_amount : float=0.0
	type : str= Field( default="", title="Type", min_length=0, max_length=20)
	allow_negative : YesNoOpt = Field( default=YesNoOpt.No, title="Allow Negative", min_length=0, max_length=2)
	allowed_trans  : str= Field( default="A", title="Allowed", min_length=0, max_length=3)

class VaultSchema(BaseModel):
	id: str 
	account_name: str= Field( default="Vault", title="Vault Name", min_length=0, max_length=100)
	currency : str= Field( default="USD", title="Currency", min_length=0)
	branch_id : str= Field( default="WH001", title="Warehouse", min_length=0)
 
	class Config:
		orm_mode = True
		schema_extra = {
			"example": {
				"id": "Vault01",
				"account_name": "Vault",
				"currency": "USD",
				"branch_id": "WH001"
			}
		}
	
class TillSchema(BaseModel):
	id: str 
	account_name: str= Field( default="Till", title="Till Name", min_length=0, max_length=100)
	currency : str= Field( default="USD", title="Currency", min_length=0)
	branch_id : str= Field( default="WH001", title="Warehouse", min_length=0)
 
	class Config:
		orm_mode = True
		schema_extra = {
			"example": {
				"id": "Till01",
				"account_name": "Till",
				"currency": "USD",
				"branch_id": "WH001"
			}
		}

class WalletSchema(BaseModel):
	id: str 
	account_name: str= Field( default="Wallet", title="Wallet Name", min_length=0, max_length=100)
	currency : str= Field( default="USD", title="Currency", min_length=0)
	branch_id : str= Field( default="WH001", title="Warehouse", min_length=0)
 
	class Config:
		orm_mode = True
		schema_extra = {
			"example": {
				"id": "Wallet001",
				"account_name": "Wallet",
				"currency": "USD",
				"branch_id": "WH001"
			}
		}

class DrawDownSchema(BaseModel):
	id: str 
	customer_id: str= Field( default="CU0001", title="Customer", min_length=0, max_length=64)
	account_name: str= Field( default="DrawDown", title="Draw Down Name", min_length=0, max_length=100)
	currency : str= Field( default="USD", title="Currency", min_length=0)
	branch_id : str= Field( default="WH001", title="Warehouse", min_length=0)
 
	class Config:
		orm_mode = True
		schema_extra = {
			"example": {
				"id": "DD001",
				"customer_id": "CU0001",
				"account_name": "Draw Down",
				"currency": "USD",
				"branch_id": "WH001"
			}
		}

class BankAccountSchema(BaseModel):
	id: str 
	account_name: str= Field( default="BankAccount", title="Bank Account Name", min_length=0, max_length=100)
	bank_name: str= Field( default="BankAccount", title="Bank Account Name", min_length=0, max_length=100)
	currency : str= Field( default="USD", title="Currency", min_length=0)
	branch_id : str= Field( default="WH001", title="Warehouse", min_length=0)
 
	class Config:
		orm_mode = True
		schema_extra = {
			"example": {
				"id": "BA001",
				"account_name": "Bank Account",
				"bank_name": "Bank Name",
				"currency": "USD",
				"branch_id": "WH001"
			}
		}
  

class EWalletSchema(BaseModel):
	id: str 
	account_name: str= Field( default="Wallet", title="Wallet Name", min_length=0, max_length=100)
	currency : str= Field( default="USD", title="Currency", min_length=0)
	branch_id : str= Field( default="WH001", title="Warehouse", min_length=0)
 
	class Config:
		orm_mode = True
		schema_extra = {
			"example": {
				"id": "Wallet001",
				"account_name": "Wallet",
				"currency": "USD",
				"branch_id": "WH001"
			}
		}  
  

class AccountCreationSchema(BaseModel):
	id: str 
	customer_id: str= Field( default="", title="Customer", min_length=0, max_length=64)
	account_name: str= Field( default="", title="Account Name", min_length=0, max_length=100)
	bank_name: str= Field( default="", title="Bank Name", min_length=0, max_length=100)
	branch_id : str= Field( default="WH001", title="Warehouse", min_length=0)
	chart_of_account: str= Field( default="", title="Chart Of Account", min_length=0, max_length=20)
	balance_side: BalanceSide = Field( default=BalanceSide.Debit, title="Balance Side", min_length=0, max_length=2)
	currency : str= Field( default="", title="Currency", min_length=0, max_length=3)
	# interest_rate : str= Field( default="", title="Interest Rate", min_length=0, max_length=11)
	# fixed_rate : str= Field( default="", title="Fixed Rate", min_length=0, max_length=3)
	# charge   : float=0.0
	open_date  : str= Field( default="", title="Open Date", min_length=0, max_length=15)
	# accrue_interest : float=0.0
	# accrue_cur_month : float=0.0
	# accrue_int_book : float=0.0
	# accrue_cur_capital: float=0.0
	# next_accrue_date: str= Field( default="", title="Next Accrue Date", min_length=0, max_length=20)
	product : str = Field(..., title="Product", min_length=0, max_length=64)
	blocked_bal : float=0.0
	account_status : str= Field( default="", title="Account Status", min_length=0, max_length=5)
	closing_date  : str= Field( default="", title="Closing Date", min_length=0, max_length=15)
	block : bool= False
	block_reason : str= Field( default="", title="Block Reason", min_length=0, max_length=255)
	# last_tran_date : str= Field( default="", title="Last Tran Date", min_length=0, max_length=15)
	# dormant : str= Field( default="", title="Dormant", min_length=0, max_length=3)
	officer_id : str= Field( default="", title="Officer ID", min_length=0, max_length=64)
	# tax : str= Field( default="", title="Tax", min_length=0, max_length=64)
	# maturity_date : str= Field( default="", title="Maturity Date", min_length=0, max_length=10)
	# limited_amount : float=0.0
	type : str= Field( default="", title="Type", min_length=0, max_length=20)
	# allow_negative : YesNoOpt = Field( default=YesNoOpt.No, title="Allow Negative", min_length=0, max_length=2)
	# allowed_trans  : str= Field( default="A", title="Allowed", min_length=0, max_length=3)