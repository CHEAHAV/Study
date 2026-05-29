from typing import Dict
from .models import *
from pydantic import BaseModel, EmailStr, root_validator, validator, Field
from core.db import db


class PositionSchema(BaseModel):
    id: str | None = None
    description: str
    description_lc: str
    
    @root_validator(pre=True)
    def inject_user_id(cls, values: Dict):
        # Inject user_id into the Pydantic model before validation (modify or set field)
        # current_user = values.get("current_user")  # Get injected user context
        # if current_user and "user_id" not in values:
        #     values["user_id"] = current_user["id"]  # Inject user ID from context
        return values
    
    @root_validator(pre=False,allow_reuse=True)
    def validate_valid_value(cls, values:dict):
        lang    = values.get('lang')
        id      = values.get('id')
        desc    = values.get('description')
        desc_lc = values.get('description_lc')
        is_manual_validation = values.get('is_manual_validation', False)
        error_list = {}
        # if is_manual_validation:
        if id:
            obj = db.query(TBL_POSITION).\
                filter(TBL_POSITION.id != id).\
                filter(TBL_POSITION.description == desc).\
                first()
            if obj:
                error_list.update({"description":f'Description is already exist'})
                
            obj = db.query(TBL_POSITION).\
                filter(TBL_POSITION.id != id).\
                filter(TBL_POSITION.description_lc == desc_lc).\
                first()
            if obj:
                error_list.update({"description_lc":f'Description(LC) is already exist'})
            
        else:
            obj = db.query(TBL_POSITION).\
                filter(TBL_POSITION.description == desc).\
                first()
            if obj:
                error_list.update({"description":f'Description is already exist'})
            
            obj = db.query(TBL_POSITION).\
                filter(TBL_POSITION.id != id).\
                filter(TBL_POSITION.description_lc == desc_lc).\
                first()
            if obj:
                error_list.update({"description_lc":f'Description(LC) is already exist'})
                
        if error_list:
            # raise NameError(error_list)
            raise ValueError(error_list)
              
        return values

    # @validator('description', allow_reuse=True)
    # def validate_description(cls, value: str):
    #     if not value:
    #         raise ValueError('description is required')
    #     obj = db.query(TBL_POSITION).filter(TBL_POSITION.description == value).first()
    #     if obj:
    #         raise ValueError('description is already exist')
    #     return value

    # @validator('description_lc', allow_reuse=True)
    # def validate_name(cls, value: str):
    #     if not value:
    #         raise ValueError('description_lc is required')
    #     obj = db.query(TBL_POSITION).filter(TBL_POSITION.description_lc == value).first()
    #     if obj:
    #         raise ValueError('description_lc is already exist')
    #     return value
