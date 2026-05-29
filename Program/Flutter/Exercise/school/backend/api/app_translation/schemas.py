from .models import *
from pydantic import BaseModel, Field
from core.db import db

class AppTranslationSchema(BaseModel):
    id   : str | None
    key  : str
    label: str
    lang : str = Field(..., regex='^[a-z]{2}$')  # ISO 639-1 language code