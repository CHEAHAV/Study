from .models import *
from pydantic import BaseModel, root_validator
from typing import Dict,Any
from core.db import db
from core.lib import getLang as ___

class SystemDateSchema(BaseModel):
	id: str | None = None
	current_system_date: str
 
	# User can create only one record
	@root_validator(pre=True, allow_reuse=True)
	def validate_fields(cls, values: Dict[str, Any]):
		current_id = values.get('id')
		lang = values.get('lang')
		system_date = db.query(TBL_SYSTEM_DATE).first()

		if system_date and current_id != system_date.id:
			raise ValueError(___('can_not_create_new_record',{},lang))
		
		return values
