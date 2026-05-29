

from pydantic import BaseModel


class Item(BaseModel):
    name : str
    description : str | None = None
    price : float = 0.00
    tax : float = 0.00