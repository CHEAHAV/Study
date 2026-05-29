from pydantic import BaseModel


class ExportSchema(BaseModel):
    table_name: str
    file_type : str = 'csv'
    note      : str = None