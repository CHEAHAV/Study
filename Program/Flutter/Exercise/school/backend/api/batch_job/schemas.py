from .models import *
from pydantic import BaseModel, Field

class BatchJobSchema(BaseModel):
    id           : str  = Field(default=None, title="ID", max_length=64)
    tool_name    : str  = Field(default=None, title="Tool Name", max_length=64)
    description  : str  = Field(default=None, title="Description", max_length=64)
    enable       : bool = Field(default=False, title="Enable")
    order        : int  = Field(default=None, title="Order")