from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator

class TransactionSchema(BaseModel):
	id: str 
	description  : str = Field( default="", title="Description", min_length=0, max_length=200)
	description_lc : str = Field( default="", title="Description(LC)", min_length=0, max_length=200)

