import os

from lib.utils import customFilter, customFilterWithCustomFields
from main import app
from core.crud_api import * 
from api.company.models import TBL_COMPANY
from .models import *
from .schemas import *
from api.country.models import TBL_COUNTRY
from api.province.models import TBL_PROVINCE
from api.district.models import TBL_DISTRICT
from api.commune.models import TBL_COMMUNE
from api.village.models import TBL_VILLAGE
from api.branch.models import *
import lib.helper as helper
from core.lib import check_is_superuser, getLang
from api.system_setting.models import *
from api.role.models import TBL_ROLE
from api.user.models import TBL_USER_LOCATION_ASSIGNMENT
import core.lib as core_lib
import shutil
from fastapi import Request, HTTPException
from fastapi.responses import StreamingResponse
from lib.join_helper import JoinHelper
from core.lib import check_is_superuser

class CUSTOM_CRUDAPI(CRUDAPI):
    query_fields = ['name']
    
    
    def get_header(self):
        return [
			{"field": "id", "text": "ID"},
			{"field": "name", "text": "Company Name"},
			{"field": "name_lc", "text": "Company Name (Local)"},
			{"field": "description", "text": "Description"},
			{"field": "description_lc", "text": "Description (Local)"},
			{"field": "logo", "text": "Logo"},
      		{"label": "logo_link", "concat": [{'field': 'logo', 'separator': f"{os.getenv('APP_URL','')}/static/images/Company/" }], "text": "Logo Link"},
			{"field": "banner", "text": "Banner"},
      		{"label": "banner_link", "concat": [{'field': 'banner', 'separator': f"{os.getenv('APP_URL','')}/static/images/Company/" }], "text": "Banner Link"},
			{"field": "phone", "text": "Phone"},
			{"field": "phone_2", "text": "Secondary Phone"},
			{"field": "telegram", "text": "Telegram"},
			{"field": "email", "text": "Email"},
			{"field": "website", "text": "Website"},
			{"field": "facebook", "text": "Facebook"},
			{"field": "youtube", "text": "YouTube"},
			{"field": "country_id", "text": "Country"},
   			{"field": "name", "text": "Country", "model": TBL_COUNTRY, "label": "country_name"},
			{"field": "province_id", "text": "Province"},
			{"field": "name", "text": "Province",  "model": TBL_PROVINCE, "label": "province_name"},
			{"field": "district_id", "text": "District"},
			{"field": "name", "text": "District", "model": TBL_DISTRICT, "label": "district_name"},
			{"field": "commune_id", "text": "Commune"},
			{"field": "name", "text": "Commune", "model": TBL_COMMUNE, "label": "commune_name"},
			{"field": "village_id", "text": "Village"},
			{"field": "name", "text": "Village", "model": TBL_VILLAGE, "label": "village_name"},
			{"field": "street_no", "text": "Street No."},
			{"field": "house_no", "text": "House No."},
			{'field': 'lat_long', 'text': 'Latitude/Longitude'},
			{"field": "registration_number", "text": "Registration No."},
			{"field": "parent_company_id", "text": "Parent Company ID"},
			{"field": "vat_tin", "text": "VAT TIN"},
		]
    
    def get_list_query(self, model):
        # return (
        #     db.query(model)
        #     .outerjoin(TBL_COUNTRY, TBL_COUNTRY.id == model.country_id)
        #     .outerjoin(TBL_PROVINCE, TBL_PROVINCE.id == model.province_id)
        #     .outerjoin(TBL_DISTRICT, TBL_DISTRICT.id == model.district_id)
        #     .outerjoin(TBL_COMMUNE, TBL_COMMUNE.id == model.commune_id)
        #     .outerjoin(TBL_VILLAGE, TBL_VILLAGE.id == model.village_id)
        # )
        return (
            JoinHelper(db, model)
            .outerjoin(TBL_COUNTRY, TBL_COUNTRY.id == model.country_id)
            .outerjoin(TBL_PROVINCE, TBL_PROVINCE.id == model.province_id)
            .outerjoin(TBL_DISTRICT, TBL_DISTRICT.id == model.district_id)
            .outerjoin(TBL_COMMUNE, TBL_COMMUNE.id == model.commune_id)
            .outerjoin(TBL_VILLAGE, TBL_VILLAGE.id == model.village_id)
            .get_query()
        )
        
    def create_integration_data(self): 
        # branch_id = core_lib.get_module_id(db, "Branch", self.current_user.token_working_company_id)
        branch_id = 'HQ'
        ula_id = core_lib.get_module_id(db, "User Location Assignment", self.current_user.token_working_company_id)

        super_user = check_is_superuser(db, self.current_user)

        try:
            audit = {
                "re_created_at"    : datetime.now(),
                "re_created_by"    : self.current_user.id,
                "re_updated_at"    : datetime.now(),
                "re_updated_by"    : self.current_user.id,
                "system_date"       : datetime.now(),
                "authorization": [
                    {
                        "id": self.current_user.id,
                        "status": "APPROVED",
                        "datetime": str(datetime.now())
                    }
                ],
                "branch_id"        : branch_id,
                "company_id"       : self.item.get("id", ""),
            }

            # Branch Creation
            branch_data = {
                "id"                : branch_id,
                "name"              : "HQ",
                "name_lc"           : "ស្នាក់ការកណ្តាល",
                "phone"             : self.item.get("phone", ""),
                "email"             : self.item.get("email", ""),
                "manager_name"      : "Default Manager",
                "opening_date"      : date.today(),
                "country_id"        : self.item.get("country_id", ""),
                "province_id"       : self.item.get("province_id", ""),
                "district_id"       : self.item.get("district_id", ""),
                "commune_id"        : self.item.get("commune_id", ""),
                "village_id"        : self.item.get("village_id", ""),
                "street_no"         : self.item.get("street_no", ""),
                "house_no"          : self.item.get("house_no", ""),
                "lat_long"          : self.item.get("lat_long", ""),
                "image"             : self.item.get("logo", ""),
                "active"            : True,
                "open_hours"        : "08:00:00",
                "close_hours"       : "17:00:00",
                "account_id"        : None,
                "qr_image"          : None,
                **audit,
            }

            if not super_user: 
                ula_data = {
                    "id"                    : ula_id,
                    "user_id"               : self.current_user.id,
                    "accessible_company_id" : self.item.get("id", ""),
                    "accessible_branch_ids" : branch_id,
                    "default_branch_id"     : branch_id,
                    "role_id"               : 'ADMIN',
                    **audit,
                }

                ula = TBL_USER_LOCATION_ASSIGNMENT(**ula_data)
                db.add(ula)

            branch  = TBL_BRANCH(**branch_data)
            db.add(branch)
            db.commit()
            
        except Exception as e:
            db.rollback()
            return False, str(e)
        finally: 
            return True, ''
        
    def before_save(self):
        return self.create_integration_data()

    def get_header_sub(self):
        return {
            'emp_docu_items': [
                {"field": "id", "text": "ID"},
                {"field": "doc_type", "text": "DOC Type"},
                {"field": "attachment", "text": "Attachment"},
                {
                    "label": "attachment_link",
                    "concat": [
                        {
                            "field": "attachment",
                            "separator": f"{os.getenv('APP_URL', '')}/static/images/Banner/"
                        }
                    ],
                    "text": "Attachment Link"
                },
                {"field": "note", "text": "Note"},
            ]
        }
    
    def get_list_query_obj(self, model):
        return db.query(model).\
			outerjoin(TBL_COMPANY_DOCUMENT, TBL_COMPANY_DOCUMENT.parent_id==model.id)

    def before_delete(self):
        if not self.get_num_of_auth():
            return False, {'id':'Cannot delete company.'}
        
        return True, ''
    

crud = CUSTOM_CRUDAPI('Company','companies', TBL_COMPANY,{}, schema=CompanySchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Company'])

@app.get('/api/v1/wb/list-current-user-access-companies', tags=['Company'])
def list_current_user_access_companies(
    current_user: Annotated[User, Depends(get_current_active_user)],
    filter      : str = '',
    sort        : str = '',
    search      : str = '',
    page        : int = 1,
    size        : int = 10,
    db          : Session = Depends(get_db),
):  
    try:
        is_superuser = check_is_superuser(db, current_user)
        if is_superuser:
            obj = db.query(TBL_COMPANY.id, TBL_COMPANY.name)

        else:
            obj = db.query(TBL_COMPANY.id,TBL_COMPANY.name).\
            join(TBL_USER_LOCATION_ASSIGNMENT, TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id==TBL_COMPANY.id).\
            filter(TBL_USER_LOCATION_ASSIGNMENT.user_id==current_user.id)
        
        module_name = 'Company'
        field_summary = {
            'sum'  : [],
            'count': []
        }
        header = [
            {"field": "id", "text": "ID"},
            {"field": "name", "text": "Company Name"},
        ]
        model = TBL_COMPANY
        return customFilter(
            obj,
            header,
            model,
            field_summary,
            module_name,
            filter,
            sort,
            search,
            page,
            size
        )

    except Exception as e:
        db.rollback()
        raise e

    finally:
        db.close()


@app.put('/api/v1/set-video-tour', tags=['Company'])
def set_video_tour(
    current_user: Annotated[User, Depends(get_current_active_user)],
    video: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    if not check_is_superuser(db, current_user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=getLang('permission_denied', lang=current_user.language)
        )

    allowedExtension = ['mp4']

    try:
        if not validate_file(video, allowedExtension):
            raise HTTPException(status_code=400, detail=f"Invalid file type, must be one of {allowedExtension}")

        file_name = f"{uuid.uuid4()}.{video.filename.split('.')[-1]}"
        save_dir = f"{root_path}/static/videos"
        os.makedirs(save_dir, exist_ok=True)
        file_path = f"{save_dir}/{file_name}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(video.file, buffer)

        query = db.query(TBL_SYSTEM_SETTING).filter(
            TBL_SYSTEM_SETTING.company_id == current_user.token_working_company_id
        )

        if existing := query.first():
            old_video_name = getattr(existing, "video_tour", "")
            if old_video_name:
                old_video_path = f"{save_dir}/{old_video_name}"
                if os.path.isfile(old_video_path):
                    os.remove(old_video_path)

            query.update({'video_tour': file_name})

        else:
            db.add(TBL_SYSTEM_SETTING(
                id=core_lib.get_module_id(db, 'SystemSetting', current_user.token_working_company_id),
                company_id=current_user.token_working_company_id,
                video_tour=file_name,
                branch_id=current_user.token_working_branch_id
            ))

        db.commit()

        return {
            "status": True,
            "message": "Video tour set successfully",
            "data": {
                "video_tour": f"{os.getenv('APP_URL', '').rstrip('/')}/static/videos/{file_name}"
            }
        }

    except Exception as e:
        db.rollback()
        raise e

    finally:
        video.file.close()
        db.close()



@app.get('/api/v1/video-tour', tags=['Company'])
async def get_video_tour():
    try: 
        query = db.query(TBL_SYSTEM_SETTING).filter(TBL_SYSTEM_SETTING.video_tour != None).first()

        if query: 
            return {
                "status": True,
                "message": "Video tour is set successfully",
                "data": {
                    "video_tour": f'{os.getenv("APP_URL")}/video/{query.video_tour}'
                }
            }

        raise HTTPException(status_code=400, detail="Video tour is not set")
    
    except Exception as e: 
        db.rollback()
        raise e
    
    finally: 
        db.close()

def validate_file(file, allowed_extensions):
    if not file:
        return False
    return '.' in file.filename and file.filename.rsplit('.', 1)[1].lower() in allowed_extensions

@app.get("/video/{filename}")
async def stream_video(filename: str, request: Request):
    file_path = os.path.join(root_path, "static/videos", filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Video not found")

    file_size = os.path.getsize(file_path)
    range_header = request.headers.get("range")

    if range_header:
        # Example: "bytes=0-"
        bytes_range = range_header.replace("bytes=", "").split("-")
        start = int(bytes_range[0])
        end = int(bytes_range[1]) if bytes_range[1] else file_size - 1
    else:
        start = 0
        end = file_size - 1

    # MUST BE CORRECT EXACT LENGTH
    chunk_size = (end - start) + 1

    def file_iterator(start_pos, length):
        with open(file_path, "rb") as f:
            f.seek(start_pos)
            remaining = length
            chunk = 64 * 1024  # 1 MB chunks
            while remaining > 0:
                read_size = min(chunk, remaining)
                data = f.read(read_size)
                if not data:
                    break
                remaining -= len(data)
                yield data

    headers = {
        "Content-Range": f"bytes {start}-{end}/{file_size}",
        "Accept-Ranges": "bytes",
        "Content-Length": str(chunk_size),
        "Content-Type": "video/mp4",
    }

    return StreamingResponse(
        file_iterator(start, chunk_size),
        status_code=206,
        headers=headers,
        media_type="video/mp4"
    )


@app.get("/api/v1/wb/get-accessible-company", tags=["Company"])
def get_accessible_company(
    current_user: Annotated[User, Depends(get_current_active_user)],
    page        : int = Query(1, description="Page number"),
    size        : int = Query(10, description="Page size"),
    filter      : str = "",
    sort        : str = "",
    search      : str = "",
    db          : Session = Depends(get_db)
):
    try:
        header = [
            {"field": "id", "text": "ID"},
            {"field": "name", "text": "Company Name"},
        ]
        if check_is_superuser(db, current_user):
            query = db.query(TBL_COMPANY)

        else:
            query = (
                db.query(
                    TBL_COMPANY.id,
                    TBL_COMPANY.name,
                )
                .join(
                    TBL_USER_LOCATION_ASSIGNMENT,
                    TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id
                    == TBL_COMPANY.id,
                )
                .filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == current_user.id)
            )

        return customFilterWithCustomFields(
            obj           = query,
            header        = header,
            model         = TBL_COMPANY,
            field_summary = [],
            module_name   = "Company List",
            filter        = filter,
            sort          = sort,
            search        = search,
            page          = page,
            size          = size
        )

    except Exception as e:
        db.rollback()
        raise e
    
    finally:
        db.close()