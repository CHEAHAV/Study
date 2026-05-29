
from pydantic import BaseModel, Field


class TeacherSchema(BaseModel):
    id             : str | None = None
    fullname       : str        = Field(..., title="Full Name", max_length= 100)
    fullname_lc    : str | None = Field(default= None, title= "Full Name (Local)", max_length=100)
    age            : int        = Field(..., le=18)
    address        : str | None = Field(default=None, title="Address", max_length=100)
    phone_number   : str | None = Field(default= None, title= "Phone Number", max_length=100)
    email          : str | None = Field(default= None, title= "Email", max_length=100)
    password       : str | None = Field(default= None, title= "Password", max_length= 100)
    school_name    : str | None = Field(default= None, title= "School Name", max_length=100)
    school_address : str | None = Field(default= None, title= "School Address", max_length=100)
    principal_id   : str | None = Field(default= None, title= "Principal ID", max_length= 64)
