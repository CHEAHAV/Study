from .models import *
from pydantic import BaseModel, validator
from core.db import db

class TitleSchema(BaseModel):
    id: str | None = None
    description: str
    description_lc: str

    # @validator('description', allow_reuse=True)
    # def validate_description(cls, value: str):
    #     if not value:
    #         raise ValueError('description is required')
    #     obj = db.query(TBL_TITLE).filter(
    #         TBL_TITLE.description == value).first()
    #     if obj:
    #         raise ValueError('description is already exist')
    #     return value

    # @validator('description_lc', allow_reuse=True)
    # def validate_name(cls, value: str):
    #     if not value:
    #         raise ValueError('description_lc is required')
    #     obj = db.query(TBL_TITLE).filter(
    #         TBL_TITLE.description_lc == value).first()
    #     if obj:
    #         raise ValueError('description_lc is already exist')
    #     return value
