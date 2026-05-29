from .models import *
from pydantic import BaseModel, Field
from decimal import Decimal

class CountrySchema(BaseModel):
    id               : str     = Field(default=None, title="ID", min_length=1, max_length=64)
    description      : str     = Field(default=None, title="Description", min_length=1, max_length=50)
    buy_rate         : Decimal = Field(default=None, title="Buy Rate", max_digits=41, decimal_places=16)
    sell_rate        : Decimal = Field(default=None, title="Sell Rate", max_digits=41, decimal_places=16)
    mid_rate         : Decimal = Field(default=None, title="Mid Rate", max_digits=41, decimal_places=16)
    reporting_rate   : Decimal = Field(default=None, title="Reporting Rate", max_digits=41, decimal_places=16)
    gdt_rate         : Decimal = Field(default=None, title="GDT Rate", max_digits=41, decimal_places=16)
    minimum_unit     : str     = Field(default=None, title="Minimum Unit", min_length=1, max_length=10)
    decimal_place    : str     = Field(default=None, title="Decimal Place", min_length=1, max_length=2)
    currency_sign    : str     = Field(default=None, title="Currency Sign", min_length=1, max_length=10)
    revaluation_rate: Decimal  = Field(default=None, title="Revaluation Rate", max_digits=41, decimal_places=16)
    other_rate       : Decimal = Field(default=None, title="Other Rate", max_digits=41, decimal_places=16)
    system_date      : str     = Field(default=None, title="System Date", min_length=1, max_length=10)


class CommentCountrySchema(BaseModel):
    comment: str
