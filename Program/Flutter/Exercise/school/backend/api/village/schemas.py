from .models import *
from pydantic import BaseModel, EmailStr, root_validator, validator


class VillageSchema(BaseModel):
    id: str | None = None
    name: str
    name_lc: str
    commune_id: str
