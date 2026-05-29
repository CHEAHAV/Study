from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Text, Date, Numeric, func, case, Sequence, Time
from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.dialects.postgresql import JSON, JSONB

# Base = declarative_base()

@as_declarative()
class Base:
    # id: Any
    __name__: str

    #to generate tablename from classname
    @declared_attr
    def __tablename__(cls) -> str:
        return cls.__name__.lower()
        # return cls.__name__

class CoreModel(Base):
    __abstract__    = True
            
    id              = Column(String(42),primary_key=True, index=True)
    company_id      = Column(String(42),primary_key=True, index=True)
    re_version      = Column(Integer, default=0)
    re_status       = Column(String(10), default='')
    re_created_by   = Column(String(42), default='')
    re_updated_by   = Column(String(42), default='')
    re_deleted_by   = Column(String(42), default='')
    re_created_at   = Column(DateTime)
    re_updated_at   = Column(DateTime)
    re_deleted_at   = Column(DateTime)
    re_is_public    = Column(Boolean, default=False)
    flow_status     = Column(String(14), default='')
    status_detail   = Column(JSONB)
    system_date     = Column(String(30), default='')
    branch_id       = Column(String(42), default='')
    authorization   = Column(JSONB)
    comment         = Column(JSONB)
    
    def __repr__(self) -> str:
        return super().__repr__() + f'({self.id})'