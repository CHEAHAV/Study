from pydantic import BaseModel

class ProcessingStatus(BaseModel):
    filename : str
    status : str
    row_count : int | None
    