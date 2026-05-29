from typing import Dict
from .models import *
from pydantic import BaseModel, EmailStr, root_validator, validator, Field
from core.db import db


class ReligionSchema(BaseModel):
    id      : str | None = None
    name    : str
    name_lc : str