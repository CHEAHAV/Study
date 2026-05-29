
from enum import Enum
from pydantic import BaseModel


class ApproveSchema(BaseModel):
  id: str
  comment: str | None = None



class CommentSchema(BaseModel):
  comment: str


class RecordType(str, Enum):
  ALL     = "ALL"
  AUTH     = "AUTH"
  UNAUTH   = "UNAUTH"
  HISTORY  = "HISTORY"
  DELETED  = "DELETED"
  REJECTED = "REJECTED"

class RecordEditType(str, Enum):
  AUTH   = "AUTH"
  UNAUTH = "UNAUTH"
class ExportType(str, Enum):
  CSV   = "CSV"
  EXCEL = "EXCEL"
  PDF   = "PDF"
class RestoreSchema(BaseModel):
  id           : str
  record_type  : RecordType
  re_version   : str | None = None
  re_deleted_at: str | None = None