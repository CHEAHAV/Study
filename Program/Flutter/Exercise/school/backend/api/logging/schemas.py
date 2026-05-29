from .models import *
from pydantic import BaseModel, validator
from core.db import db

class AppTourSchema(BaseModel):
    key: str
    title: str
    title_lc: str
    description: str
    description_lc: str
    icon: str
    order: int
    active: bool

