from .models import *
from pydantic import BaseModel, Field

class CountrySchema(BaseModel):
    id     : str | None = None
    name   : str        = Field(..., title="Name", min_length=1, max_length=100)
    name_lc: str        = Field(default=None, title="Name (Local)", min_length=1, max_length=100)
    note   : str        = Field(default=None, title="Note", max_length=255)
    
