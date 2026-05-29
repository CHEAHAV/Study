from .models import *
from pydantic import BaseModel, validator,root_validator, Field
from core.db import db

class GenderSchema(BaseModel):
    id: str | None = None
    description: str = Field(default=None, title="Description", min_length=1, max_length=10)
    description_lc: str = Field(default=None, title="Description LC", min_length=1, max_length=10)
    
    @root_validator(pre=False,allow_reuse=True)
    def validate_valid_value(cls, values:dict):
        lang    = values.get('lang')
        id      = values.get('id')
        desc    = values.get('description')
        desc_lc = values.get('description_lc')
        is_manual_validation = values.get('is_manual_validation', False)
        error_list = {}
        if is_manual_validation:
            if id:
                obj = db.query(TBL_GENDER).\
                    filter(TBL_GENDER.id != id).\
                    filter(TBL_GENDER.description == desc).\
                    first()
                if obj:
                    error_list.update({"description":f'Description is already exist'})
                    
                obj = db.query(TBL_GENDER).\
                    filter(TBL_GENDER.id != id).\
                    filter(TBL_GENDER.description_lc == desc_lc).\
                    first()
                if obj:
                    error_list.update({"description_lc":f'Description(LC) is already exist'})
                
            else:
                obj = db.query(TBL_GENDER).\
                    filter(TBL_GENDER.description == desc).\
                    first()
                if obj:
                    error_list.update({"description":f'Description is already exist'})
                
                obj = db.query(TBL_GENDER).\
                    filter(TBL_GENDER.id != id).\
                    filter(TBL_GENDER.description_lc == desc_lc).\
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
        
    #     if len(value) > 10:
    #         raise ValueError('description is too long')
        
    #     obj = db.query(TBL_GENDER).filter(TBL_GENDER.description == value).first()
    #     if obj:
    #         raise ValueError('description is already exist')
    #     return value

    # @validator('description_lc', allow_reuse=True)
    # def validate_name(cls, value: str):
    #     if not value:
    #         raise ValueError('description_lc is required')
        
    #     if len(value) > 10:
    #         raise ValueError('description is too long')
        
    #     obj = db.query(TBL_GENDER).filter(TBL_GENDER.description_lc == value).first()
    #     if obj:
    #         raise ValueError('description_lc is already exist')
    #     return value
