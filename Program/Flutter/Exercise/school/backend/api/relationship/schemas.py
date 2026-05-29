from .models import *
from pydantic import BaseModel, validator
from core.db import db

class RelationshipSchema(BaseModel):
	id: str | None = None
	description: str
	description_lc: str | None = None

	@validator('description')
	def validate_required(cls, value: str):
	  if not value:
		  raise ValueError('This field is required.')
	  else:
		  return value