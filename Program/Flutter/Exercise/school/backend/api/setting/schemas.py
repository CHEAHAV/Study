from .models import *
from pydantic import BaseModel,EmailStr, root_validator, validator



class SettingSchema(BaseModel):
	id: str
	value: str
	note: str | None = None

