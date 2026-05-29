from .models import *
from pydantic import BaseModel,EmailStr, Field, root_validator, validator
from enum import Enum
from core.db import db
from typing import Dict,Any


class CurrencyExchangeSchema(BaseModel):
    id              : str | None= None
    from_currency_id: str
    from_account_id : str
    to_currency_id  : str
    to_account_id   : str
    from_amount     : float= Field( default=0.0, title="Amount", gt=0)
    to_amount       : float= Field( default=0.0, title="Result Amount")
    exchange_rate   : float= Field( default=0.0, title="Exchange Rate")
    lcy_amount      : float= Field( default=0.0, title="LCY Amount")
    gain_loss_amount: float= Field( default=0.0, title="Gain Loss Amount")
    buy_rate        : float= Field( default=0.0, title="Buy Rate")
    sell_rate       : float= Field( default=0.0, title="Sell Rate")
    transaction_date: str
    purpose_id      : str | None= None
    reference       : str | None= None
    note            : str | None= None
    