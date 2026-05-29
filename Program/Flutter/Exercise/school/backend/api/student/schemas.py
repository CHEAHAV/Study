
from pydantic import BaseModel, Field


class StudentSchema(BaseModel):
    id             : str | None = None
    fullname       : str        = Field(..., title= "Full Name", max_length= 100)
    fullname_lc    : str | None = Field(..., title= "Full Name (Local)", max_length= 100)
    age            : int        = Field(..., le=150)
    address        : str | None = Field(default= None, title= "Address", max_length= 100)
    phone_number   : str | None = Field(default= None, title= "Phone Number", max_length=100)
    school_name    : str | None = Field(default= None, title= "School Name", max_length=100)
    school_address : str | None = Field(default= None, title= "School Address", max_length=100)
    teacher_id     : str | None = Field(default= None, title= "Teacher ID", max_length= 100)


