from .models import *
from pydantic import BaseModel, validator
from core.db import db


class SectorSchema(BaseModel):
    id: str | None = None
    description: str
    description_lc: str
    main: str | None = None
 
    # class Config:
    #     orm_mode = True
    #     schema_extra = {
    #         "example": {
    #             "description": "Tourism",
    #             "description_lc": "វិស័យទេសចរណ៌",
    #             "main": "",
    #             "order": 1,
    #             "active": True,
    #         }
    # }


    # @validator('description', allow_reuse=True)
    # def validate_description(cls, value: str):
    #     if not value:
    #         raise ValueError('description is required')
    #     obj = db.query(TBL_SECTOR).filter(
    #         TBL_SECTOR.description == value).first()
    #     if obj:
    #         raise ValueError('description is already exist')
    #     return value
    
    # @validator('description_lc', allow_reuse=True)
    # def validate_name(cls, value: str):
    #     if not value:
    #         raise ValueError('description_lc is required')
    #     obj = db.query(TBL_SECTOR).filter(
    #         TBL_SECTOR.description_lc == value).first()
    #     if obj:
    #         raise ValueError('description_lc is already exist')
    #     return value

    