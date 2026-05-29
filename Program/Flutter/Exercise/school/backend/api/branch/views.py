from api.accounting.account.models import TBL_ACCOUNT
from api.commune.models import TBL_COMMUNE
from api.company.models import TBL_COMPANY
from api.country.models import TBL_COUNTRY
from api.district.models import TBL_DISTRICT
from api.province.models import TBL_PROVINCE
from api.store.models import TBL_STORE
from api.user.models import TBL_USER_LOCATION_ASSIGNMENT
from api.village.models import TBL_VILLAGE
from api.warehouse.models import TBL_WAREHOUSE
from core.lib import check_is_superuser
from lib.utils import customFilterWithCustomFields
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *


class CUSTOM_CRUDAPI(CRUDAPI):
    query_fields = ["name"]
    list_all = True
    
    def get_header(self):
        return [
            {"field" : "id", "text" : "ID"},
            {"field" : "name", "text" : "Name"},
            {"field" : "name_lc", "text" : "Name (Local)"},
            {"field" : "phone", "text" : "Phone"},
            {"field" : "email", "text" : "Email"},
            {"field" : "manager_name", "text" : "Manager Name"},
            {"field" : "opening_date", "text" : "Opening Date"},
            {"field" : "country_id", "text" : "Country"},
            {"field" : "name", "model" : TBL_COUNTRY, "label" : "country_name","text":"Country Name"},
            {"field" : "province_id", "text" : "Province"},
            {"field" : "name", "model" : TBL_PROVINCE, "label" : "province_name","text":"Province Name"},
            {"field" : "district_id", "text" : "District"},
            {"field" : "name", "model" : TBL_DISTRICT, "label" : "district_name","text":"District Name"},
            {"field" : "commune_id", "text" : "Commune"},
            {"field" : "name", "model" : TBL_COMMUNE, "label" : "commune_name","text":"Commune Name"},
            {"field" : "village_id", "text" : "Village"},
            {"field" : "name", "model" : TBL_VILLAGE, "label" : "village_name","text":"Village Name"},
            {"field" : "street_no", "text" : "Street NO"},
            {"field" : "house_no", "text" : "House NO"},
            {"field": "lat_long", "text": "Latitude/Longitude"},
            {"field" : "image", "text" : "Image"},
            {"label" : "image_link", "concat": [{'field': 'image', 'separator': f"{os.getenv('APP_URL','')}/static/images/Branch/" }], "text": "Image Link"},
            {"field" : "active", "text" : "Active"},
            {"field" : "open_hours", "text" : "Open Hours"},
            {"field" : "close_hours", "text" : "Close Hours"},
            {"field" : "account_id", "text" : "Account ID"},
            {"field" : "account_name", "model" : TBL_ACCOUNT, "label" : "account_name","text":"Account Name"},
            {"field" : "qr_image", "text" : "QR Image"},
            {"label" : "qr_image_link", "concat": [{'field': 'qr_image', 'separator': f"{os.getenv('APP_URL','')}/static/images/Branch/" }], "text": "QR Image Link"}, 
            {"field": "distance", "text": "Distance"}
        ]
        
    def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_PROVINCE, TBL_PROVINCE.id == model.province_id).\
            outerjoin(TBL_DISTRICT, TBL_DISTRICT.id == model.district_id).\
            outerjoin(TBL_COMMUNE, TBL_COMMUNE.id == model.commune_id).\
            outerjoin(TBL_VILLAGE, TBL_VILLAGE.id == model.village_id).\
            outerjoin(TBL_COUNTRY, TBL_COUNTRY.id == model.country_id). \
            outerjoin(TBL_ACCOUNT, TBL_ACCOUNT.id == model.account_id)
        
    def before_save(self):
        if not self.get_num_of_auth():
            warehouse_id = self.item.get('id')
            store_id     = self.item.get('id')
            # warehouse_id = core_lib.get_module_id('Warehouse')
            warehouse_obj = TBL_WAREHOUSE(
                id              = warehouse_id,
                name            = self.item.get('name'),
                name_lc         = self.item.get('name_lc'),
                phone           = self.item.get('phone'),
                email           = self.item.get('email'),
                contact_person  = self.item.get('manager_name'),
                opening_date    = self.item.get('opening_date'),
                country_id      = self.item.get('country_id'),
                province_id     = self.item.get('province_id'),
                district_id     = self.item.get('district_id'),
                commune_id      = self.item.get('commune_id'),
                village_id      = self.item.get('village_id'),
                street_no       = self.item.get('street_no'),
                house_no        = self.item.get('house_no'),
                lat_long        = self.item.get('lat_long'),
                image           = self.item.get('image'),
                status          = 'Open',
                branch_id       = self.item.get('id'),
                company_id      = self.current_user.token_working_company_id,
            )
            # store_id = core_lib.get_module_id('Store')
            store_obj = TBL_STORE(
                id              = store_id,
                name            = self.item.get('name'),
                name_lc         = self.item.get('name_lc'),
                phone           = self.item.get('phone'),
                email           = self.item.get('email'),
                contact_person  = self.item.get('manager_name'),
                opening_date    = self.item.get('opening_date'),
                country_id      = self.item.get('country_id'),
                province_id     = self.item.get('province_id'),
                district_id     = self.item.get('district_id'),
                commune_id      = self.item.get('commune_id'),
                village_id      = self.item.get('village_id'),
                street_no       = self.item.get('street_no'),
                house_no        = self.item.get('house_no'),
                lat_long        = self.item.get('lat_long'),
                image           = self.item.get('image'),
                status          = 'Open',
                warehouse_id    = warehouse_id,
                branch_id       = self.item.get('id'),
                company_id      = self.current_user.token_working_company_id,
            )
            
            db.add(warehouse_obj)
            db.add(store_obj)
            
        return True,''
            
    def after_approve(self):
        self.update_info()
        return True,''
    
    def after_update(self):
        # if not self.get_num_of_auth():
        #     self.update_info()
            
        return True,''

    def before_delete(self):
        if self.id == 'HQ':
            return False, {'id':'Record cannot be deleted.'}
        
        return True, ''
    
        
    def update_info(self):
        branch_obj      = db.query(TBL_BRANCH).filter(TBL_BRANCH.id == self.id).first()
        warehouse_obj   = db.query(TBL_WAREHOUSE).filter(TBL_WAREHOUSE.id == self.id).first()
        store_obj       = db.query(TBL_STORE).filter(TBL_STORE.id == self.id).first()
        
        if warehouse_obj:
            warehouse_obj.name = branch_obj.name
            warehouse_obj.name_lc = branch_obj.name_lc
            warehouse_obj.phone = branch_obj.phone
            warehouse_obj.email = branch_obj.email
            warehouse_obj.manager_name = branch_obj.manager_name
            warehouse_obj.opening_date = branch_obj.opening_date
            warehouse_obj.country_id = branch_obj.country_id
            warehouse_obj.province_id = branch_obj.province_id
            warehouse_obj.district_id = branch_obj.district_id
            warehouse_obj.commune_id = branch_obj.commune_id
            warehouse_obj.village_id = branch_obj.village_id
            warehouse_obj.street_no = branch_obj.street_no
            warehouse_obj.house_no = branch_obj.house_no
            warehouse_obj.lat_long = branch_obj.lat_long
            warehouse_obj.image = branch_obj.image
            warehouse_obj.status = 'Open'
            warehouse_obj.company_id = self.current_user.token_working_company_id
            db.add(warehouse_obj)
            
        else:
            warehouse_obj = TBL_WAREHOUSE(
                id              = branch_obj.id,
                name            = branch_obj.name,
                name_lc         = branch_obj.name_lc,
                phone           = branch_obj.phone,
                email           = branch_obj.email,
                manager_name    = branch_obj.manager_name,
                opening_date    = branch_obj.opening_date,
                country_id      = branch_obj.country_id,
                province_id     = branch_obj.province_id,
                district_id     = branch_obj.district_id,
                commune_id      = branch_obj.commune_id,
                village_id      = branch_obj.village_id,
                street_no       = branch_obj.street_no,
                house_no        = branch_obj.house_no,
                lat_long        = branch_obj.lat_long,
                image           = branch_obj.image,
                company_id      = self.current_user.token_working_company_id,
                status          = 'Open',
                branch_id       = branch_obj.id
            )
            db.add(warehouse_obj)
            
        if store_obj:
            store_obj.name = branch_obj.name
            store_obj.name_lc = branch_obj.name_lc
            store_obj.phone = branch_obj.phone
            store_obj.email = branch_obj.email
            store_obj.manager_name = branch_obj.manager_name
            store_obj.opening_date = branch_obj.opening_date
            store_obj.country_id = branch_obj.country_id
            store_obj.province_id = branch_obj.province_id
            store_obj.district_id = branch_obj.district_id
            store_obj.commune_id = branch_obj.commune_id
            store_obj.village_id = branch_obj.village_id
            store_obj.street_no = branch_obj.street_no
            store_obj.house_no = branch_obj.house_no
            store_obj.lat_long = branch_obj.lat_long
            store_obj.image = branch_obj.image
            store_obj.active = 'Open'
            store_obj.company_id = self.current_user.token_working_company_id
            db.add(store_obj)
            
        else:
            store_obj = TBL_STORE(
                id              = branch_obj.id,
                name            = branch_obj.name,
                name_lc         = branch_obj.name_lc,
                phone           = branch_obj.phone,
                email           = branch_obj.email,
                manager_name    = branch_obj.manager_name,
                opening_date    = branch_obj.opening_date,
                country_id      = branch_obj.country_id,
                province_id     = branch_obj.province_id,
                district_id     = branch_obj.district_id,
                commune_id      = branch_obj.commune_id,
                village_id      = branch_obj.village_id,
                street_no       = branch_obj.street_no,
                house_no        = branch_obj.house_no,
                lat_long        = branch_obj.lat_long,
                image         = branch_obj.image,
                # active          = branch_obj.active,
                # open_hours      = branch_obj.open_hours,
                # close_hours     = branch_obj.close_hours,
                warehouse_id    = branch_obj.id,
                branch_id       = branch_obj.id
            )
            db.add(store_obj)
            
        return True,''

crud = CUSTOM_CRUDAPI('Branch','branches', TBL_BRANCH,{},schema=BranchSchema)
#crud.set_base64_fields({
#    'image': {'resize': False, 'file_path':'Branch'}
#})
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Branch'])

@app.get("/api/v1/wb/get-access-branch-by-company", tags=["Branch"])
def get_access_branch_by_company(
    current_user: Annotated[User, Depends(get_current_active_user)],
    page        : int = Query(1, description="Page number"),
    size        : int = Query(10, description="Page size"),
    filter      : str = "",
    sort        : str = "",
    search      : str = "",
    company_id  : str = Query(None, description="Company ID"),
    db          : Session = Depends(get_db)
):
    try:
        if not company_id:
            raise HTTPException(status_code=400, detail="Company ID is required")
        
        header = [
            {"field": "id", "text": "ID"},
            {"field": "name", "text": "Name"},
        ]
        access_branch = []

        if not check_is_superuser(db, current_user):
            obj = db.query(
                    TBL_COMPANY.id,
                    TBL_COMPANY.name,
                ).join(
                    TBL_USER_LOCATION_ASSIGNMENT,
                    TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id == TBL_COMPANY.id
                ).filter(
                    TBL_USER_LOCATION_ASSIGNMENT.user_id == current_user.id,
                    TBL_COMPANY.id == company_id
                ).first()
            
            if not obj:
                raise HTTPException(status_code=403, detail="You do not have access to this company")
            
            access_branch = obj.accessible_branch_ids.split(',')
        
        query = db.query(TBL_BRANCH).filter(TBL_BRANCH.company_id == company_id)
        if access_branch:
            query = query.filter(TBL_BRANCH.id.in_(access_branch))

        return customFilterWithCustomFields(
            obj           = query,
            header        = header,
            model         = TBL_BRANCH,
            field_summary = [],
            module_name   = "Branch List",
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