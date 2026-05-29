from .models import *
from pydantic import BaseModel, Field

class DistrictSchema(BaseModel):
    id         : str | None = Field(default=None, title="ID", max_length=64)
    name       : str        = Field(..., title="Name", max_length=100)
    name_lc    : str        = Field(default=None, title="Name (Local)", max_length=100)
    province_id: str        = Field(default=None, title="Province ID", max_length=64)
