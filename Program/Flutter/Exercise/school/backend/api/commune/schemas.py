from .models import *
from pydantic import BaseModel, Field

class CommuneSchema(BaseModel):
    id         : str | None = Field(default=None, max_length=64, title="ID")
    name       : str        = Field(..., max_length=100, title="Name")
    name_lc    : str | None = Field(default=None, max_length=100, title="Name (Local)")
    district_id: str        = Field(..., max_length=64, title="District ID")
