from main import app
import math
from typing             import Generic, List, Optional, TypeVar
from pydantic           import BaseModel, ValidationError, Field
from fastapi.responses  import JSONResponse
# import pandas               as pd
from core.lib import getLang as ___
from fastapi.encoders import jsonable_encoder
from uuid import uuid4

# Define the generic type
DataT = TypeVar('DataT')

class ResponseModel(BaseModel, Generic[DataT]):
    ok: bool = Field(default=True)
    status: int = Field(default=200)
    title: Optional[str] = Field(default='My Data', title='title')
    message: Optional[str] = Field(default='List Data.', alias='message')
    data: Optional[DataT] = Field([])
    error: Optional[DataT] = Field(dict())
    redirct_url: str = Field(default='', title="redirct_url")
    request_id: str = Field(default='', title="request_id")

def render_fail_validation(**params):
    message = params.get('message','')
    errors = params.get('errors',{})
    lang = params.get('lang','en')
    return JSONResponse({
        'ok': False,
        'status': 400,
        'title': ___('notice', {}, lang=lang),
        "message": message,
        "error": errors,
        'data': {},
        "request_id": app.state.request_id
    }, status_code = 400)
    
def render_detail(**param_data:dict) -> dict:
    '''
        This func used to makeup and paginate data following a standard response
    '''
    status = param_data.get('status')
    post = param_data.get('post', False)
    module = param_data.get('module','post')
    offset = param_data.get('offset',1)
    total_record = param_data.get('total_record',0)
    if int(offset) <= 0 :
        offset = 1

    limit  = param_data.get('limit',10)
    show_all = param_data.get('show_all',False)
    # process Response Model filtering
    response_data = ResponseModel(**param_data).dict()
    response_data['request_id'] = app.state.request_id
    if status:
        # prepare data
        data = response_data.get('data')
        total_record = 1 if not isinstance(data, list) and data else total_record

        if not post:
            # prepare pagination
            request_dict = dict(data=data,
                                offset=offset,
                                limit=limit,
                                show_all=show_all,
                                total_record=total_record)
            return_dict = _pagination_data(**request_dict)
            data = return_dict.get('final_data')
            offset = return_dict.get('offset')
            total_record = return_dict.get('total_record')
            total_page = return_dict.get('total_page')

            # initial meta_data
            meta_data = dict(
                    total=total_record,
                    total_page=total_page,
                    current_page=offset,
                    size=limit
                )

        else:
            meta_data = dict()

        # update data
        data_form = {module:data} if module else dict(post=[])
        data_form.update(dict(meta_data=meta_data))
        status_code = 200
        # Initial data in success response
        final_data = dict(
                        ok=True,
                        status=200,
                        error={},
                        data=data_form,
                        )
        response_data.update(final_data)

    else:
        # Initial data in success response
        status_code = 400
        final_data = dict(
                        ok=False,
                        status=400,
                        # data={module:[],'meta_data':{}},
                        )
        response_data.update(final_data)

    return JSONResponse(response_data , status_code = status_code)

def _pagination_data(**param_data:dict)-> dict:
    # get all param
    show_all = param_data.get('show_all')
    limit = param_data.get('limit')
    offset = param_data.get('offset')
    base_record = param_data.get('total_record')
    data = param_data.get('data')
    
    try:
        # prepare pagination
        total_record = len(data) if not int(base_record) else base_record
        total_page = math.ceil(total_record/limit)
        if offset > total_page:
            offset = total_page

        # check if already paginated
        if int(base_record):
            final_data = data
        else:
            # check if not list
            data = data if isinstance(data, list) else [data]
            # convert to dataframe
            data_df = pd.DataFrame(data)
            # check to split data or show all
            page_num = limit*(offset-1)
            data_df = data_df[page_num : page_num+limit] if not show_all else data_df
            # data_df = data_df.loc[(offset-1) : (offset-1)*limit] if not show_all else data_df
            final_data = data_df.to_dict('records')
        
    except Exception as e:
        final_data = []
        total_record = 0
        total_page = 0

    return dict(final_data=final_data,
                offset=offset,
                total_record=total_record,
                total_page=total_page
                )

def response_data(title, obj, lang, total_page=1, current_page=1, size=10):
    return {
        'ok'     : True,
        'status' : 200,
        'title'  : title,
        "message": ___('data_retrieved_successful', lang=lang),
        "error"  : {},
        'data'   : {
            title.lower().replace(' ','_'): jsonable_encoder(obj.all()),
            "meta_data"       : {
            'header'      : [],
            'total'       : obj.count(),
            'total_page'  : total_page,
            'current_page': current_page,
            'size'        : size
          },
        },
        "redirect_url": "",
        "request_id"  : app.state.request_id
    }

def response_msg(title, msg, code, status, error={}, data={}):
    return JSONResponse({
        'ok': status,
        'status': code,
        'title': title,
        "message": msg,
        "error": error,
        'data': data,
        # "redirect_url": "",
        "request_id": app.state.request_id if hasattr(app.state, 'request_id') else str(uuid4())
    }, status_code = code)

def get_action_button(is_view_edit, lang, id, url):
    if not id:
        return [
            {
                "color": "#FFFFFF",
                "icon": "save",
                "text": ___("save_record", {}, lang),
                "method": "post",
                "url": f"{url}"
            },
            {
                "color": "#FF0000",
                "icon": "cancel",
                "text": ___("cancel", {}, lang),
                "method": "get",
                "url": f"{url}"
            }
        ]

    if is_view_edit:
        return [
            {
                "color": "#FFFFFF",
                "icon": "save",
                "text": ___("save_record", {}, lang),
                "method": "put",
                "url": f"{url}"
            },
            {
                "color": "#FF0000",
                "icon": "cancel",
                "text": ___("cancel", {}, lang),
                "method": "get",
                "url": f"{url}"
            }
        ]
    else:
        return [
            {
                "color": "#00FF00",
                "icon": "undo",
                "text": ___("delete", {}, lang),
                "method": "delete",
                "url": f"{url}/{id}"
            },
            {
                "color": "#FFFFFF",
                "icon": "edit",
                "text": ___("edit", {}, lang),
                "method": "get",
                "url": f"{url}/edit/{id}"
            },
            {
                "color": "#FF0000",
                "icon": "cancel",
                "text": ___("cancel", {}, lang),
                "method": "get",
                "url": f"{url}"
            }
        ]