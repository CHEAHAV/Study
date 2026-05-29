from api.holiday.models import TBL_HOLIDAY, TBL_HOLIDAY_ITEM

def get_company_holiday(db, company_id):
    holidays = (
        db.query(TBL_HOLIDAY_ITEM.date_of_holiday)
        .join(TBL_HOLIDAY, TBL_HOLIDAY_ITEM.parent_id == TBL_HOLIDAY.id)
        .filter(TBL_HOLIDAY.company_id == company_id)
        .all()
    )

    return [holiday.date_of_holiday for holiday in holidays]
