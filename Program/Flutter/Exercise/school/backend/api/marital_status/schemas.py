from .models import *
from pydantic import BaseModel, validator, root_validator
from core.db import db
from core.lib import getLang as ___


class MaritalStatusSchema(BaseModel):
    id: str | None = None
    description: str
    description_lc: str

    @root_validator(pre=True, allow_reuse=True)
    def validate_duplicate_marital_status(cls, values: dict):
        description = values.get('description')
        description = str(description).strip()
        marital_status_id = values.get('id')
        lang = values.get('lang', 'en')
        error_list = {}

        if not description:
            error_list.update(
                dict(name=f"Marital Status {___('Description is required',{},lang)}.")
            )
        obj = (
            db.query(TBL_MARITAL_STATUS)
            .filter(TBL_MARITAL_STATUS.description == description)
            .first()
        )

        if obj is not None and obj.id != marital_status_id:
            error_list.update(
                dict(
                    name=f"Marital Status {___('Description already exists',{},lang)}."
                )
            )

        if error_list:
            raise ValueError(error_list)
        else:
            return values
