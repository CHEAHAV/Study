from core.model import *

class GL_LINE_REPORT_PARENT():
    title          = Column(String(250))
    title_lc       = Column(String(250))
    balance_period = Column(String(50))

class TBL_GL_LINE_REPORT(GL_LINE_REPORT_PARENT,CoreModel):
    pass

class TBL_GL_LINE_REPORT_UNAUTH(GL_LINE_REPORT_PARENT,CoreModel):
    pass

class TBL_GL_LINE_REPORT_HISTORY(GL_LINE_REPORT_PARENT,CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)

class TBL_GL_LINE_REPORT_DELETED(GL_LINE_REPORT_PARENT,CoreModel):
    pass

class TBL_GL_LINE_REPORT_REJECTED(GL_LINE_REPORT_PARENT,CoreModel):
    re_version    = Column(Integer, default=0, primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)

class GL_LINE_REPORT_DETAIL_PARENT():
    parent_id    = Column(String(64))
    line_number     = Column(Integer, default=0)
    description     = Column(String(250))
    tab_indent      = Column(Integer, default=0)
    style           = Column(String(50))
    color           = Column(String(25))
    line_type       = Column(String(15))
    list_coa        = Column(Text())


class TBL_GL_LINE_REPORT_DETAIL(GL_LINE_REPORT_DETAIL_PARENT,CoreModel):
    pass

class TBL_GL_LINE_REPORT_DETAIL_UNAUTH(GL_LINE_REPORT_DETAIL_PARENT,CoreModel):
    pass

class TBL_GL_LINE_REPORT_DETAIL_HISTORY(GL_LINE_REPORT_DETAIL_PARENT,CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)

class TBL_GL_LINE_REPORT_DETAIL_DELETED(GL_LINE_REPORT_DETAIL_PARENT,CoreModel):
    pass

class TBL_GL_LINE_REPORT_DETAIL_REJECTED(GL_LINE_REPORT_DETAIL_PARENT,CoreModel):
    re_version    = Column(Integer, default=0, primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)    
    
