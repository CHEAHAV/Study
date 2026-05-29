from lib.render_api import response_msg
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.reclose_month as rm

class CUSTOM_CRUDAPI(CRUDAPI):
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "current_month", "text": "current_month"},
        {"field": "previous_month", "text": "previous_month"},
        {"field": "previous_year", "text": "previous_year"},
        {"field": "adjusted_prev_month", "text": "adjusted_prev_month"},
        {"field": "adjusted_prev_year", "text": "adjusted_prev_year"},
    ]

crud = CUSTOM_CRUDAPI('AccountingPeriod','accounting-period', TBL_ACCOUNTING_PERIOD,{},schema=AccountingPeriodSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Accounting Period'])

@app.get("/api/v1/wb/re-close-month", tags=['Accounting Period'])
async def view_re_close_month(
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    try:
      CloseMonth	=	'No'
      CloseYear	  =	'No'
      APObj		    =	db.query(TBL_ACCOUNTING_PERIOD).all()

      for ap in APObj:
        if ap.adjusted_prev_month == 'Y': CloseMonth = 'Yes'
        if ap.adjusted_prev_year == 'Y': CloseYear = 'Yes'
      
      
      return response_msg(
            title='Re-Close Month', 
            msg='Re-close month process successfully', 
            code=200, 
            status=True, 
            error={}, 
            data={
              'CloseMonth': CloseMonth,
              'CloseYear': CloseYear
            }
        )
      
    except Exception as e:
      db.rollback()
      logger.error(e)
      raise HTTPException(
          status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
          detail="An error occurred during load data: " + str(e)
      )
    finally:
        db.close()

@app.post("/api/v1/wb/re-close-month", tags=['Accounting Period'])
async def post_re_close_month(
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    try:
      CloseMonth	=	'No'
      CloseYear	  =	'No'
      APObj		    =	db.query(TBL_ACCOUNTING_PERIOD).all()

      for ap in APObj:
        if ap.adjusted_prev_month == 'Y': CloseMonth = 'Yes'
        if ap.adjusted_prev_year == 'Y': CloseYear = 'Yes'
      
      rm.reCloseMonthAndYear(CloseMonth=CloseMonth, CloseYear=CloseYear)
      CloseMonth 	=	'No' 
      CloseYear 	=	'No'
      db.commit()
      
      return response_msg(
            title='Re-Close Month', 
            msg='Re-close month process successfully', 
            code=200, 
            status=True, 
            error={}, 
            data={}
        )
   
    except Exception as e:
      db.rollback()
      logger.error(e)
      # raise HTTPException(
      #     status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
      #     detail="An error occurred during load data: " + str(e)
      # )
      raise e
    finally:
        db.close()