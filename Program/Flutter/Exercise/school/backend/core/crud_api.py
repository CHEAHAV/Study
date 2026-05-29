import time, math, uuid, os, csv, io
from datetime import datetime, date
from enum import Enum

from typing import Optional, Type, Dict
from pydantic import BaseModel, create_model
from sqlalchemy import inspect, func, cast, String, or_
from sqlalchemy.orm import Session
from fastapi import Depends, APIRouter, HTTPException, Body, status, Path, Query, File, Form, UploadFile, BackgroundTasks, Request
from fastapi.responses import StreamingResponse, FileResponse, JSONResponse
from fastapi.encoders import jsonable_encoder

from api.workflow.models import TBL_WORKFLOW_STATUS
from core.constants import ApproveSchema, ExportType, RecordEditType, RecordType, RestoreSchema
from core.crud_approve import CRUD_APPROVE
from core.crud_comment import CRUD_COMMENT
from core.crud_delete import CRUD_DELETE
from core.crud_helper import CRUD_HELPER
from core.crud_list import CRUD_LIST
from core.crud_post import CRUD_POST
from core.crud_put import CRUD_PUT
from core.crud_query import CRUD_QUERY
from core.crud_query_list import CRUD_QUERY_LIST
from core.crud_reject import CRUD_REJECT
from core.crud_restore import CRUD_RESTORE
from core.crud_view import CRUD_VIEW
from core.crud_export import CRUD_EXPORT
from core.db_session import SessionLocal, get_db
from .db import db
import core.lib as core_lib
from .security import User, Annotated, get_current_active_user
from api.module.models import TBL_FORM_MODULE, TBL_MODULE
from lib.render_api import render_detail
from core.logger import logger
from main import app
from config import BASE_DIR
___ = core_lib.getLang

_schema_cache_name: Dict[str, Type[BaseModel]] = {}

class CRUDAPI(CRUD_POST, CRUD_PUT, CRUD_DELETE, CRUD_APPROVE, CRUD_REJECT, CRUD_RESTORE, CRUD_VIEW, CRUD_LIST, CRUD_COMMENT, CRUD_QUERY, CRUD_QUERY_LIST, CRUD_EXPORT, CRUD_HELPER):
  
  filters        = None
  item           = None
  sub_item       = None
  current_user   = None
  base64_fields  = {}
  created_images = []
  registry       = []
  exclude_fields = ['re_status', 're_version', 're_deleted_at', 're_deleted_at', 're_created_at', 'comment',
                    'authorization', 'branch_id', 'system_date', 're_deleted_by', 're_created_by']

  def __init__(self, module, url, model, sub_models={}, tags=[], schema=BaseModel, sub_schema=BaseModel, schema_edit=None, sub_schema_edit=None, prefix_url='wb', company_id=''):
    # self.db = SessionLocal()
    self.db = db
    self.company_id = company_id
    try:
      CRUDAPI.registry.append(self)
      name = f"{schema.__name__}Extended"
      
      if name in _schema_cache_name:
        self.schema = _schema_cache_name[name]

      else:
        m_obj = self.db.query(TBL_MODULE).filter(TBL_MODULE.name == module).first()
        extra_fields = {'re_is_public': (Optional[bool], False)}
        if m_obj:
          ws_obj = self.db.query(TBL_WORKFLOW_STATUS).filter(TBL_WORKFLOW_STATUS.module_id == m_obj.id).first()
          extra_fields = {
            ws_obj.status_field : (Optional[str], None),
            'status_reason_id'  : (Optional[str], None),
            'status_reason_desc': (Optional[str], None),
            're_is_public'      : (Optional[bool], False)
          } if ws_obj else {}

        self.schema = create_model(name,__base__=schema, **extra_fields)
        _schema_cache_name[name] = self.schema
      
    except Exception as e:
      self.schema = schema
      
    self.model = model
    self.url = url
    self.module = module
    self.sub_schema = sub_schema
    self.schema_edit = schema_edit if schema_edit else self.schema
    self.sub_schema_edit = sub_schema_edit if sub_schema_edit else sub_schema
    self.sub_models = sub_models
    self.moduleList = __import__("main")
    self.main_url = f"/{prefix_url}/{self.url}" if prefix_url else f"/{self.url}"
    self.enable_sync = False # Default: no sync
    self.sub_model_sync_include = []  # optional sync include list
    self.sync_conditions_cache = {}  # Cache for conditions: {model_name: [SyncCondition]}
    self.router = APIRouter(
      tags=tags,
      prefix=self.main_url,
      responses={404: {"description": "Not found"}},
    )
    self.load_sync_conditions()

    
  

  def init_route(self, disable_route=[
    # 'list_live',
    # 'post',
    # 'put',
    # 'delete',
    # 'approve',
    # 'reject'
  ]):

    async def export(
      current_user: Annotated[User, Depends(get_current_active_user)],
      record_type : RecordType = RecordType.AUTH,
      export_type : ExportType = ExportType.CSV,
      column      : str = '',
      ids         : str = '',
      filters     : str = None,
      page        : Annotated[int | None, Query(ge=1)] = 1,
      size        : Annotated[int | None, Query(ge=1)] = 5000,
      sort        : str = '',
      search      : str='',
      lang        : str = 'en',
      sub_item    : str='',
      db          : Session = Depends(get_db)
    ):
      '''
      Export Option\n
      ids: id1,id2,id3,...\n
      column: field1,field2,field3
      '''
      self.db = db
      try:
        return self.export_file(page, size, current_user, record_type.value, export_type.value, ids, column, lang, filters, sort, search, sub_item)
      
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=core_lib.getLang('download_template_failed', lang=lang))
      finally:
        self.db.close()

    
    async def template(
      current_user: Annotated[User, Depends(get_current_active_user)],
      lang        : str = '',
      db          : Session = Depends(get_db)
    ):
      self.db = db
      try:
        lang = lang if lang else current_user.language
        if not core_lib.check_role_permission(self.db, current_user, self.module, 'EP')[0]:
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))

        file_name = f"{str(self.model.__name__).lower()}.xlsx"
        file_path = f"{BASE_DIR}/static/templates/{file_name}"
        
        if os.path.exists(file_path):
           return FileResponse(file_path, filename=file_name, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        else:
          return render_detail(status=False, title=___('notice', {}, lang), module='data', message=___('template_not_found', {}, lang))
  
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=core_lib.getLang('download_template_failed', lang=lang))
      
      finally:
        self.db.close()

              
    async def import_data(
      current_user: Annotated[User, Depends(get_current_active_user)],
      file        : UploadFile = File(...),
      lang        : str="",
      db          : Session = Depends(get_db)
    ):
      self.db = db
      self.current_user = current_user
      lang = lang if lang else current_user.language
      if not core_lib.check_role_permission(self.db, current_user, self.module, 'IP')[0]:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))

      try:
        # data = await core_lib.read_csv_excel_file(file, lang = lang, self=self)
        data = await core_lib.read_multi_sheet_csv_excel_file(file, lang = lang, self=self)
        model =  self.model if (self.get_num_of_auth() == 0) else getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')
        kwargs = { "sub_models": self.sub_models }
        core_lib.import_multi_data(self.db, self.module, model, data, current_user, **kwargs)
        core_lib.set_user_activity_log(self.db, current_user, self.module, 'IP', {})

        return JSONResponse(content={'ok': True, 'message': core_lib.getLang('data_imported_successful', lang=lang)})

      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
      
      finally:
        self.db.close()
      

    async def query(
      current_user: Annotated[User, Depends(get_current_active_user)],
      page        : Annotated[int | None, Query(ge=1)] = 1,
      size        : Annotated[int | None, Query(ge=1)] = 10,
      id          : str = '',
      filter      : str = '',
      sort        : str = '',
      search      : str='',
      lang        : str = '',
      sub_item    : str='',
      db          : Session = Depends(get_db)
    ):
      '''
      List data with pagination\n
      Data Format:\n
      filter: [{"field":"name","value":"an","operation":"=="},{"field":"name","value":"an","operation":"like"}]\n
      sort: field_name:asc,field_name:desc\n
      search: value\n
      sub_item: sub_item_key,relation_field,relation_model,parent_id\n
      Ex.\n
      sub_item_key: child,relation_field: gender_id, relation_model: TBL_GENDER,parent_id: 1\n
      Main table: Employee\n
      Sub table: Child\n
      Relation Table: Gender\n
      Expected: List of Gender which is related to Child of Employee
      '''
      self.db = db
      try:
        self.lang = lang if lang else current_user.language
        self.current_user = current_user
        sub_item, relation_field, relation_model, parent_id  = (sub_item.split(',') + ['', '', '','',''])[:4]
        
        if relation_field and relation_model:
          model = getattr(self.moduleList, relation_model)
          model2 = self.sub_models.get(sub_item)  
          obj = self.db.query(model).join(model2, getattr(model2,relation_field)==model.id).filter(model2.parent_id==parent_id)
          
        else:
          model = self.sub_models.get(sub_item) if sub_item else self.model
          obj = self.db.query(model)
          
        if id:
          obj = obj.filter(model.id == id)
        
        return self.query_data(obj, page, size, model, filter=filter, sort=sort, search=search, sub_item=sub_item, relation_field=relation_field, relation_model=relation_model, parent_id=parent_id)
      
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()

           
    async def list_live(
      current_user: Annotated[User, Depends(get_current_active_user)],
      record_type : RecordType,
      page        : Annotated[int | None, Query(ge=1)] = 1,
      size        : Annotated[int | None, Query(ge=1)] = 10,
      search      : str = '',
      filter      : str = '',
      sort        : str = '',
      column      : str = '',
      lang        : str = '',
      sub_item    : str='',
      db          : Session = Depends(get_db)
    ):
      '''
      List data with pagination\n
      Data Format:\n
      filter: [{"field":"name","value":"an","operation":"=="},{"field":"name","value":"an","operation":"like"}]\n
      search: [{"field":"name","value":"an"},{"field":"name","value":"an"}]\n
      sort: field_name:asc,field_name:desc\n
      column: field1,field2,field3\n
      sub_item: sub_item_key,parent_id
      '''
      self.db = db
      try:
        lang = lang if lang else current_user.language

        types = {'AUTH': 'LL', 'HISTORY': 'LH', 'UNAUTH': 'LU', 'DELETED': 'LD', 'REJECTED': 'LR'}
        mps = core_lib.check_role_permission(self.db, current_user, self.module, types.get(record_type))
        self.mps = mps[1]
        if not mps[0]:
          return self.permission_message(current_user)
  
        core_lib.set_user_activity_log(self.db, current_user, self.module, types.get(record_type), {})
        return self.list(page, size, current_user, record_type.value, column, lang, filter, sort, search, sub_item)
      
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()

    
    async def query_as_list(
      current_user: Annotated[User, Depends(get_current_active_user)],
      record_type : RecordType,
      page        : Annotated[int | None, Query(ge=1)] = 1,
      size        : Annotated[int | None, Query(ge=1)] = 10,
      search      : str = '',
      filter      : str = '',
      sort        : str = '',
      column      : str = '',
      lang        : str = '',
      sub_item    : str='',
      db          : Session = Depends(get_db)
    ):
      '''
      List data with pagination\n
      Data Format:\n
      filter: [{"field":"name","value":"an","operation":"=="},{"field":"name","value":"an","operation":"like"}]\n
      search: [{"field":"name","value":"an"},{"field":"name","value":"an"}]\n
      sort: field_name:asc,field_name:desc\n
      column: field1,field2,field3\n
      sub_item: sub_item_key,parent_id
      '''
      self.db = db
      try:
        mps = core_lib.check_role_permission(self.db, current_user, self.module, 'LL')
        self.mps = mps[1]
        lang = lang if lang else current_user.language 
        return self.query_list(page, size, current_user, record_type.value, column, lang, filter, sort, search, sub_item)

      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()


    if not 'export' in disable_route:
      self.router.add_api_route('/export', export, methods=['GET'])
    
    if not 'template' in disable_route:
      self.router.add_api_route('/template', template, methods=['GET'])
      
    if not 'import' in disable_route:
      self.router.add_api_route('/import', import_data, methods=['POST'])

    if not 'list_live' in disable_route:
      self.router.add_api_route('', list_live, methods=['GET'])
      
    if not 'query' in disable_route:
      self.router.add_api_route('/query', query, methods=['GET'])
    
    if not 'query_as_list' in disable_route:
      self.router.add_api_route('/query-list', query_as_list, methods=['GET'])

    
    async def view(
      id           : str,
      current_user : Annotated[User, Depends(get_current_active_user)],
      record_type  : RecordType = RecordType.AUTH,
      version      : str = '',
      re_created_at: str = '',
      view_type    : str = '',
      lang         : str = '',
      db           : Session = Depends(get_db)
    ):
      self.db = db
      try:
        lang  = lang if lang else current_user.language
        types = {'AUTH': 'VL', 'HISTORY': 'VH', 'UNAUTH': 'VU', 'DELETED': 'VD', 'REJECTED': 'VR'}
        mps = core_lib.check_role_permission(self.db, current_user, self.module, types.get(record_type))
        self.mps = mps[1]
        if not mps[0]:
          return self.permission_message(current_user)

        core_lib.set_user_activity_log(self.db, current_user, self.module, types.get(record_type), {'id': id})
        return self.view_item(id, '' if record_type.value == 'AUTH' else '_%s'% record_type.value, version=version, re_time=re_created_at, current_user=current_user, is_view_edit=True if view_type=='EDIT' else False , lang=lang)

      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()

    
    # async def add_new(
    #   current_user: Annotated[User, Depends(get_current_active_user)],
    #   lang        : str = '',
    #   db          : Session = Depends(get_db)
    # ):
    #   self.db = db
    #   try:
    #     lang = lang if lang else current_user.language
    #     # return self.success_message(message='', data = {
    #     #   "new_id": core_lib.get_module_id(self.db, self.module, current_user.token_working_company_id)
    #     # }, lang=lang) 
    #     obj = self.db.query(TBL_FORM_MODULE).\
    #     join(TBL_MODULE, TBL_FORM_MODULE.module_id==TBL_MODULE.id).\
    #     filter(TBL_FORM_MODULE.company_id==current_user.token_working_company_id).\
    #     filter(TBL_MODULE.name==self.module).first()
        
    #     return JSONResponse({
    #       "ok": True,
    #       "status": 200,
    #       "title": self.module,
    #       "message": core_lib.getLang('new_id', lang=lang),
    #       "error": {},
    #       "data": {
    #         "auto_id": True if obj else False,
    #         "new_id": core_lib.get_module_id(self.db, self.module, current_user.token_working_company_id),
    #         "meta_data": {}
    #       },
    #       "redirect_url": "",
    #       "request_id": app.state.request_id
    #     }, status_code=200)

    #   except Exception as e:
    #     self.db.rollback()
    #     logger.error(e)
    #     raise e
        
    #   finally:
    #     self.db.close()


    # if not 'add_new' in disable_route:
    #   self.router.add_api_route('/new', add_new, methods=['GET'])

    if not 'view' in disable_route:
      self.router.add_api_route('/view/{id}', view, methods=['GET'])


    async def post(
      item        : Annotated[self.schema, Body(embed=True)],
      sub_item    : self.sub_schema,
      current_user: Annotated[User, Depends(get_current_active_user)],
      bg_tasks    : BackgroundTasks,
      lang        : str = '',
      db          : Session = Depends(get_db)
    ):
      self.db = db
      try:
        lang = lang if lang else current_user.language
        mps = core_lib.check_role_permission(self.db, current_user, self.module, 'C')
        self.mps = mps[1]
       
        if not mps[0]:
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))

        return self.post(item.dict(), sub_item.dict(), current_user=current_user, bg_tasks=bg_tasks, schema=self.schema, lang=lang)
      
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()


    async def put(
      id          : str,
      item        : Annotated[self.schema_edit, Body(embed=True)],
      sub_item    : self.sub_schema_edit,
      current_user: Annotated[User, Depends(get_current_active_user)],
      bg_tasks    : BackgroundTasks,
      re_type     : RecordEditType = RecordEditType.AUTH,
      lang        : str = '',
      db          : Session = Depends(get_db)
    ): 
      self.db = db
      try:
        lang = lang if lang else current_user.language
        mps = core_lib.check_role_permission(self.db, current_user, self.module, 'U')
        self.mps = mps[1]
        if not mps[0]:
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))
        
        # core_lib.set_user_activity_log(self.db, current_user, self.module, 'U', {'id': id})

        return self.put(id, item.dict(), sub_item.dict(), current_user=current_user, bg_tasks=bg_tasks,
                      schema=self.schema, re_type=re_type.value, lang=lang)
    
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()


    async def delete(
      id          : str,
      current_user: Annotated[User, Depends(get_current_active_user)],
      bg_tasks    : BackgroundTasks,
      re_type     : str = 'AUTH',
      lang        : str = '',
      db          : Session = Depends(get_db)
    ):
      '''
      To delete multiple record, id should be separated by comma\n
      Example: url_path/1\n
      Example: url_path/1,2,3,4,5
      '''
      self.db = db
      try:
        lang = lang if lang else current_user.language
        if not core_lib.check_role_permission(self.db, current_user, self.module, 'D')[0]:
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))
        
        core_lib.set_user_activity_log(self.db, current_user, self.module, 'D', {'id': id})
        if len(id.split(',')) > 1:
          return self.delete_multiple(id, re_type, current_user, bg_tasks=bg_tasks, lang=lang)
        else:
          return self.delete(id, re_type, current_user, bg_tasks=bg_tasks, lang=lang)
        
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()


    async def approve(
      data        : Annotated[ApproveSchema, Body()],
      current_user: Annotated[User, Depends(get_current_active_user)],
      bg_tasks    : BackgroundTasks,
      lang        : str = '',
      db          : Session = Depends(get_db)
    ):
      '''
      To approve multiple record, id should be separated by comma\n
      Example: {"id":"1,2,3,4,5","comment":"Approved"}\n
      Example: {"id":"1","comment":"Approved"}
      '''
      self.db = db
      try:
        lang = lang if lang else current_user.language
        if not (
          core_lib.check_role_permission(self.db, current_user, self.module, 'A')[0] or \
          core_lib.check_role_permission(self.db, current_user, self.module, 'SA')[0]
        ):
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                              detail=core_lib.getLang('permission_denied', lang=lang))

        data = data.dict()
        core_lib.set_user_activity_log(self.db, current_user, self.module, 'A', {'id': data['id']}, direct_commit=False)
        if len(data['id'].split(',')) > 1:
          return self.approve_multiple(data['id'], data['comment'], current_user, bg_tasks=bg_tasks, lang=lang)
        else:
          return self.approve(data['id'], data['comment'], current_user, bg_tasks=bg_tasks, lang=lang)
        
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()


    async def reject(
      data        : Annotated[ApproveSchema, Body()],
      current_user: Annotated[User, Depends(get_current_active_user)],
      bg_tasks    : BackgroundTasks,
      lang        : str = '',
      db          : Session = Depends(get_db)
    ):
      '''
      To reject multiple record, id should be separated by comma\n
      Example: {"id":"1,2,3,4,5","comment":"Rejected"}\n
      Example: {"id":"1","comment":"Rejected"}\n
      '''
      self.db = db
      try:
        lang = lang if lang else current_user.language
        if not core_lib.check_role_permission(self.db, current_user, self.module, 'R')[0]:
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                              detail=core_lib.getLang('permission_denied', lang=lang))
        
        data = data.dict()
        core_lib.set_user_activity_log(self.db, current_user, self.module, 'R', {'id': data['id']})
        if len(data['id'].split(',')) > 1:
          return self.reject_multiple(data['id'], data['comment'], current_user, bg_tasks=bg_tasks, lang=lang)
        else:
          return self.reject(data['id'], data['comment'], current_user, bg_tasks=bg_tasks, lang=lang)
        
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()


    async def restore(
      data        : Annotated[RestoreSchema, Body()],
      current_user: Annotated[User, Depends(get_current_active_user)],
      bg_tasks    : BackgroundTasks,
      lang        : str = '',
      db          : Session = Depends(get_db)
    ):
      
      self.db = db
      try:
        lang = lang if lang else current_user.language
        if not core_lib.check_role_permission(self.db, current_user, self.module, 'RS')[0]:
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                              detail=core_lib.getLang('permission_denied', lang=lang))
        
        data = data.dict()
        core_lib.set_user_activity_log(self.db, current_user, self.module, 'RS', {'id': data['id']}, direct_commit=False)
        return self.revert(data['id'], data['record_type'], 
          current_user  = current_user,
          bg_tasks      = bg_tasks,
          lang          = lang,
          re_version    = data.get('re_version', None),
          re_deleted_at = data.get('re_created_at', None)
        )
        
      except Exception as e:
        self.db.rollback()
        logger.error(e)
        raise e
        
      finally:
        self.db.close()

    if not 'post' in disable_route:
      self.router.add_api_route('', post, methods=['POST'])

    if not 'put' in disable_route:
      self.router.add_api_route('/{id}', put, methods=['PUT'])

    if not 'delete' in disable_route:
      self.router.add_api_route('/{id}', delete, methods=['DELETE'])

    if not 'approve' in disable_route:
      self.router.add_api_route('/approve', approve, methods=['POST'])

    if not 'reject' in disable_route:
      self.router.add_api_route('/reject', reject, methods=['POST'])

    if not 'restore' in disable_route:
      self.router.add_api_route('/restore', restore, methods=['POST'])

    # def post_comment(id: str, comment: CommentSchema,
    #                  current_user: Annotated[User, Depends(get_current_active_user)]
    #                  ):
    #   if not core_lib.check_role_permission(self.db, current_user, self.module, 'CC')[0]:
    #     raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
    #                         detail=core_lib.getLang('permission_denied', lang=current_user.language))

    #   return self.post_comment(id, comment.dict()['comment'], current_user=current_user)

    # def update_comment(id: str, comment_id, comment: CommentSchema,
    #                    current_user: Annotated[User, Depends(get_current_active_user)]
    #                    ):
    #   if not core_lib.check_role_permission(self.db, current_user, self.module, 'UC')[0]:
    #     raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
    #                         detail=core_lib.getLang('permission_denied', lang=current_user.language))

    #   return self.update_comment(id, comment_id, comment.dict()['comment'], current_user=current_user)

    # if not 'get_all_comments' in disable_route:
    #   self.router.add_api_route('/{id}/comment', self.get_all_comments, methods=['GET'])

    # if not 'get_comment' in disable_route:
    #   self.router.add_api_route('/{id}/comment/{comment_id}', self.get_comment, methods=['GET'])

    # if not 'post_comment' in disable_route:
    #   self.router.add_api_route('/{id}/comment', post_comment, methods=['POST'])

    # if not 'update_comment' in disable_route:
    #   self.router.add_api_route('/{id}/comment/{comment_id}', update_comment, methods=['PUT'])

    # if not 'delete_comment' in disable_route:
    #   self.router.add_api_route('/{id}/comment/{comment_id}', self.delete_comment, methods=['DELETE'])

 