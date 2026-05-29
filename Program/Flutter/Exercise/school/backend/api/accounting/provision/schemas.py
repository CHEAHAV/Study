from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator

class ProvisionSchema(BaseModel):
	id: str 
	name  : str = Field( default="", title="Name", min_length=0, max_length=50)
	overdue_from : int = Field( default=0, title="Overdue From")
	overdue_to : int = Field( default=0, title="Overdue To")
	rate : float = Field( default=0.0, title="Rate")
	chart_of_account_id : str = Field( default="", title="Chart of Account", min_length=0, max_length=64)
