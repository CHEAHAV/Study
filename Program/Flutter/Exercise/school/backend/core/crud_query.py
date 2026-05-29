import json
from fastapi.encoders import jsonable_encoder
from config import root_path, BASE_DIR, image_path
from .db import db
import core.lib as core_lib
from datetime import datetime
from sqlalchemy import cast, String, or_, func, and_
import time, uuid, os, math
from api.module.models import TBL_MODULE
from lib.render_api import render_detail
from core.logger import logger
from main import app
___ = core_lib.getLang

class CRUD_QUERY:
  
  query_fields    = ['id']    
  query_fields_2  = ['id']
  query_fields_3  = ['id']
  addons_fields   = None
  addons_fields_2 = None
  addons_fields_3 = None
    
  def query_data(self, obj=None, page=1, size=2, model=None, filter=None, sort=None, search=None, sub_item='', relation_field='', relation_model='', parent_id=''):
    try:
      self.header   = self.get_header()
      self.footer   = self.get_footer() 
      query_fields  = self.query_fields
      addons_fields = self.addons_fields
      
      if parent_id:
        query_fields  = self.query_fields_3
        addons_fields = self.addons_fields_3
        
      elif sub_item:
        query_fields  = self.query_fields_2
        addons_fields = self.addons_fields_2
      
      obj = obj.filter(or_(model.company_id == self.current_user.token_working_company_id, and_(model.company_id == 'SYSTEM', model.re_is_public == True)))

      if filter:
        filter = json.loads(filter)
        arr = core_lib.get_list_filter(model, filter, self.header)
        if arr:
          obj = obj.filter(*arr)
      
      if self.filters:
        arr = core_lib.get_list_filter(model, self.filters, self.header)
        if arr:
          obj = obj.filter(*arr)
          
      if sort:
        arr = core_lib.get_list_sort(model, sort, self.header)
        if arr:
          obj = obj.order_by(*arr)
          
      if search:
        arr = []
        
        if query_fields:
          for f in query_fields:
            field = getattr(model,f)
            arr.append(cast(field, String).ilike("%{}%".format(search)))
                
        if arr:
          obj = obj.filter(or_(*arr))
      
      page = page - 1
      data = obj.limit(size).offset(page * size)
      
      qd = []
      fields = [model.id]
      
      if query_fields:
        
        for f in query_fields:
            fields.append(eval(f'model.{f}'))
        
        if addons_fields:
          for f in addons_fields:
            fields.append(eval(f'model.{f}'))
               
        data = data.with_entities(*fields).all()
        
        for d in data:
          title = ''
          for f in query_fields:
            v = getattr(d, f)
            if v:
              title = '%s%s'%(title, ' %s'% v if title else v)
          
          q_data = { 'value': d.id, 'title': title }
          
          if addons_fields:
            for f in addons_fields:
              q_data.update({f: getattr(d, f)})
               
          qd.append(q_data)   

      total = obj.count()
      t_page = math.ceil(total / size)

      result = {
        "ok"     : True,
        "status" : 200,
        "title"  : self.module,
        "message": core_lib.getLang("data_retrieved_successful", lang=self.lang),
        "error"  : {},
        "data"   : {
          "lists"    : jsonable_encoder(qd),
          "meta_data": {
            "total"       : total,
            "total_page"  : t_page,
            "current_page": page + 1,
            "size"        : size,
          },
        },
        "request_id": app.state.request_id
      }
      
      return result

    except Exception as e:
      logger.error(e)
      raise e

    finally:
      self.db.close()    
