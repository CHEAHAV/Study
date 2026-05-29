from main import app, Body
from pydantic import BaseModel
from core.crud_api import *
from .models import *
from typing import Annotated
from datetime import date
from core.db import db
from fastapi.encoders import jsonable_encoder
from .schemas import *
from .forms import get_new_form, get_view_form
from api.country.models import TBL_COUNTRY

from core.lib import get_url_image, getLang as __ , get_module_id

class CUSTOM_CRUDAPI(CRUDAPI):
    list_all = True
    query_fields = ['name']
    def get_header(self): 
        return [
            {"field": "id", "text": "ID", },
            {"field": "name", "text": "Name", },
            {"field": "name_lc", "text": "Name (Local)"},
            {"field": "image", "text": "Image"},
            {"label" : "image_link", "concat": [{'field': 'image', 'separator': f"{os.getenv('APP_URL','')}/static/images/Province/" }], "text": "Province Link"},
            {"field": "country_id", "text": "Country ID"},
            {"field": "name", "text": "Country Name", "model": TBL_COUNTRY, "label": "country_name"},
            {"field": "name_lc", "text": "Country Name", "model": TBL_COUNTRY, "label": "country_name_lc"},
        ]
    
    def get_list_query(self, model): 
        return db.query(model).\
            outerjoin(TBL_COUNTRY, TBL_COUNTRY.id==model.country_id)

    # def get_form(self, lang, url='', data=None, is_view_edit=False):
    #     if data:
    #         return get_view_form(lang, "/v1%s" % url, data, is_view_edit)

    #     return get_new_form(lang, "/v1%s" % url)

crud = CUSTOM_CRUDAPI('Province','provinces', TBL_PROVINCE,{},schema=ProvinceSchema)
#crud.set_base64_fields({
#    'image': {'resize': False, 'file_path':'province'}
#})
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Province'])

# crud = CRUDAPI('Province','provinces', TBL_PROVINCE,{})

# def post_province(item:Annotated[ProvinceSchema, Body(embed=True)],
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.post(item.dict(), current_user=current_user)

# def put_province(id,item:Annotated[ProvinceSchema, Body(embed=True)],
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.put(id, item.dict(), current_user=current_user)

# def authorize_province(id: str, comment:CommentProvinceSchema,
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.approve(id, comment, current_user=current_user)

# def reject_province(id: str, comment:CommentProvinceSchema,
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.reject(id, comment, current_user=current_user)

# def list_province(page: int, size:int,
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   obj = db.query(TBL_PROVINCE).with_entities(
#       TBL_PROVINCE.id, 
#       TBL_PROVINCE.name, 
#       TBL_PROVINCE.name_lc, 
#       TBL_PROVINCE.re_created_at,
#       TBL_PROVINCE.re_created_by,
#   )
#   header = [
#       {'key':'id', 'label':'ID'},
#       {'key':'name', 'label':'Name'},
#       {'key':'name_lc', 'label':'Local Name'},
#       {'key':'re_created_at', 'label':'Created At'},
#       {'key':'re_created_by', 'label':'Created By'}
#   ]
#   return crud.list(obj, page, size, header, current_user=current_user)

# def list_history_province(page: int, size:int,
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.list_history(None, page, size, header, current_user=current_user)

# def list_unauth_province(page: int, size:int,
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.list_unauth(None, page, size, header, current_user=current_user)

# def list_deleted_province(page: int, size:int,
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.list_deleted(None, page, size, header, current_user=current_user)

# def post_comment_province(id: str, comment:CommentProvinceSchema,
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.post_comment(id, comment.dict()['comment'], current_user=current_user)

# def update_comment_province(id: str, comment_id, comment:CommentProvinceSchema,
#   current_user: Annotated[User, Depends(get_current_active_user)]
# ):
#   return crud.update_comment(id, comment_id, comment.dict()['comment'], current_user=current_user)


# crud.router.add_api_route('/{id}/comment/{comment_id}', update_comment_province, methods=['PUT'])
# crud.router.add_api_route('/{id}/comment', post_comment_province, methods=['POST'])
# crud.router.add_api_route('/approve/{id}', authorize_province, methods=['POST'])
# crud.router.add_api_route('/reject/{id}', reject_province, methods=['POST'])
# crud.router.add_api_route('', list_province, methods=['GET'])
# crud.router.add_api_route('/list-history', list_history_province, methods=['GET'])
# crud.router.add_api_route('/list-unauth', list_unauth_province, methods=['GET'])
# crud.router.add_api_route('/list-deleted', list_deleted_province, methods=['GET'])
# crud.router.add_api_route('', post_province, methods=['POST'])
# crud.router.add_api_route('', put_province, methods=['PUT'])
# app.include_router(crud.router, prefix="/api/v1", tags=['Province'])

