from pydantic import BaseModel, Field
from .models import *

class BookSchema(BaseModel):
    id         : str | None = Field(default = None, title = "ID", max_length = 64)
    name       : str        = Field(..., title = "Name", max_length = 100)
    name_lc    : str | None = Field(default = None, title = "Name(Local)", max_length = 100)
    student_id : str | None = Field(default = None, title = "Student ID", max_length = 64)