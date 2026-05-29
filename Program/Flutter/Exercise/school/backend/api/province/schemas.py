from .models import *
from pydantic import BaseModel, EmailStr, root_validator, validator, Field


class ProvinceSchema(BaseModel):
    id: str | None = None
    name: str = Field(default=None, title="Name of Province", min_length=1, max_length=100)
    name_lc: str = Field(default=None, title="Name of Province", min_length=1, max_length=100)
    country_id: str = Field(default=None, title="Country", min_length=1, max_length=100)
    image: str | None = None

class CommentProvinceSchema(BaseModel):
    comment: str
