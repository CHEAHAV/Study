from api.attendance.models import TBL_ATTENDANCE
from api.user.models import TBL_USER, TBL_USER_LOCATION_ASSIGNMENT
from api.employee.models import TBL_EMPLOYEE
from api.position.models import TBL_POSITION
from api.role.models import TBL_ROLE
from api.attendance.models import TBL_WORK_SHIFT, TBL_EMPLOYEE_WORKSHIFT
from lib.helper import loadSystemDate
from core.db_session import SessionLocal
from core.lib import get_module_id
from datetime import datetime, timedelta, date, time
from sqlalchemy import func
from sqlalchemy import or_, and_
from api.request_leave.models import TBL_LEAVE
import threading
import logging as logger
from lib.firebase import FirebaseNotification
from api.mobile.talentedge.attendance.utils import get_user_workshift_ids
import api.mobile.talentedge.login.send_push as send_push
from lib.join_helper import JoinHelper
from api.system_setting.models import TBL_SYSTEM_SETTING
from api.mobile.talentedge.attendance.utils import check_overlap_leave
import config
from api.company_setting.models import TBL_COMPANY_SETTING
from lib.holiday_lib import get_company_holiday
import uuid

def add_attendances_for_new_day_updated(): 
    """
    Add attendances for new day.
    """
    db = SessionLocal()
    today = datetime.today()
    start = datetime.combine(today, datetime.min.time())
    end = datetime.combine(today, datetime.max.time())

    with SessionLocal() as db:
        # Get all approved leaves for today
        leaves = db.query(
            TBL_LEAVE.user_id,
            TBL_LEAVE.start_date,
            TBL_LEAVE.end_date
        ).filter(
            TBL_LEAVE.status == 'Approved',
            TBL_LEAVE.start_date <= today,
            TBL_LEAVE.end_date >= today
        ).all()

        workshifts = db.query(
            func.min(TBL_WORK_SHIFT.start_time).label('first_start_time'),
            func.max(TBL_WORK_SHIFT.end_time).label('last_end_time'),
            TBL_USER.id.label('user_id'),
        ).outerjoin(
            TBL_EMPLOYEE_WORKSHIFT,
            and_(
                TBL_WORK_SHIFT.id == TBL_EMPLOYEE_WORKSHIFT.work_shift_id, 
                TBL_EMPLOYEE_WORKSHIFT.company_id == TBL_WORK_SHIFT.company_id,
                TBL_EMPLOYEE_WORKSHIFT.branch_id == TBL_WORK_SHIFT.branch_id,
            )
        ).outerjoin(
            TBL_USER,
            and_(
                TBL_USER.employee_id == TBL_EMPLOYEE_WORKSHIFT.employee_id,
                TBL_USER.company_id == TBL_EMPLOYEE_WORKSHIFT.company_id,
                TBL_USER.branch_id == TBL_EMPLOYEE_WORKSHIFT.branch_id,
            )
        ).group_by(TBL_USER.id).all()

        workshifts_time = {ws.user_id: (ws.first_start_time, ws.last_end_time) for ws in workshifts}
        leave_users = {leave.user_id for leave in leaves}
        leave_times = {leave.user_id: (leave.start_date, leave.end_date) for leave in leaves}

        # Get all users who have workshifts for today
        stmt = db.query(
            TBL_USER.id.label('user_id'),
            TBL_EMPLOYEE_WORKSHIFT.branch_id,
            TBL_EMPLOYEE_WORKSHIFT.company_id,
            TBL_EMPLOYEE_WORKSHIFT.work_shift_id
        )\
            .outerjoin(TBL_EMPLOYEE, TBL_EMPLOYEE.id == TBL_EMPLOYEE_WORKSHIFT.employee_id)\
            .outerjoin(TBL_USER, TBL_USER.employee_id == TBL_EMPLOYEE.id)\
            .outerjoin(
                TBL_ATTENDANCE, 
                and_(
                    TBL_ATTENDANCE.employee_id == TBL_USER.id,
                    TBL_ATTENDANCE.branch_id == TBL_EMPLOYEE_WORKSHIFT.branch_id,
                    TBL_ATTENDANCE.company_id == TBL_EMPLOYEE_WORKSHIFT.company_id,
                    TBL_ATTENDANCE.work_shift_id == TBL_EMPLOYEE_WORKSHIFT.work_shift_id,
                    TBL_ATTENDANCE.re_created_at >= start,
                    TBL_ATTENDANCE.re_created_at <= end,
                )
            )\
            .filter(
                TBL_USER.is_active == True, 
                TBL_ATTENDANCE.id == None, 
            )\
            .all()

        now = datetime.now()
        attendance_rows = []

        print('Records Count : ', len(stmt))

        # Get company weekends
        cw_query = db.query(TBL_COMPANY_SETTING).all()
        company_weekends = {cw.company_id: (cw.saturday, cw.sunday) for cw in cw_query}
        holiday_cache = {}

        records_created = 0

        # Create attendance records for all users who have workshifts for today
        for row in stmt: 
            # Skip weekends
            saturday, sunday = company_weekends.get(row.company_id, (None, True))
            if is_company_weekend(today.date(), saturday, sunday):
                continue

            # Skip holidays
            if row.company_id not in holiday_cache: 
                holiday_cache[row.company_id] = get_company_holiday(db, row.company_id)

            if today.date() in holiday_cache[row.company_id]: 
                continue

            shift_times = workshifts_time.get(row.user_id)
            leave_time = leave_times.get(row.user_id)
            clock_out_status = None
            start_overlap = None
            end_overlap = None
            additional_data = {}
            
            if leave_time and shift_times: 
                start_overlap, end_overlap = check_overlap_leave(leave_time[0], leave_time[1], shift_times[0], shift_times[1])
                clock_out_status = 'On Leave' if  end_overlap else None

            status = 'On Leave' if (row.user_id in leave_users) and start_overlap else 'Draft'
            attendance_id = str(uuid.uuid4())
            print('========> Attendance ID : ', attendance_id)

            if clock_out_status:
                additional_data = {
                    'clock_out_status': clock_out_status,
                }

            attendance_rows.append({
                'id': attendance_id, 
                'employee_id': row.user_id,
                'company_id': row.company_id,
                'branch_id': row.branch_id,
                'work_shift_id': row.work_shift_id,
                'status': status,
                'active': False,
                'clock_in': None,
                'clock_out': None,
                're_created_at': now,
                're_updated_at': now,
                'system_date': now,
                **additional_data,
            })
            print('========> Attendance Row : ', attendance_rows)
            records_created += 1
            
        try:
            # Insert attendance records
            db.bulk_insert_mappings(TBL_ATTENDANCE, attendance_rows)
            print('========> Records Created : ', records_created)
            db.commit()
        except Exception as e:
            db.rollback()
            print('========> Error : ', e)
            raise
        finally:
            db.close()

def update_attendance_status_missed():
    """
    Update attendance status to missed for users who have not clocked out.
    """
    now = datetime.now()

    with SessionLocal() as db:
        try:
            # fetch all attendances that have clock_in and clock_out is null
            attendances = (
                db.query(TBL_ATTENDANCE, TBL_WORK_SHIFT, TBL_SYSTEM_SETTING)
                .outerjoin(TBL_WORK_SHIFT, and_(
                    TBL_WORK_SHIFT.id == TBL_ATTENDANCE.work_shift_id,
                    TBL_WORK_SHIFT.company_id == TBL_ATTENDANCE.company_id,
                    TBL_WORK_SHIFT.branch_id == TBL_ATTENDANCE.branch_id
                ))
                .outerjoin(TBL_SYSTEM_SETTING, and_(
                    TBL_SYSTEM_SETTING.company_id == TBL_ATTENDANCE.company_id,
                    TBL_SYSTEM_SETTING.branch_id == TBL_ATTENDANCE.branch_id,
                ))
                .filter(
                    TBL_ATTENDANCE.clock_in.isnot(None),
                    TBL_ATTENDANCE.clock_out.is_(None),
                    TBL_ATTENDANCE.status.in_(["On Time", "Late", "Draft", "On Leave"]),
                )
                .all()
            )

            for att, work_shift, system_setting in attendances:
                try:
                    if not work_shift or not work_shift.end_time:
                        continue

                    # Build shift end datetime (timezone-safe)
                    shift_end = datetime.combine(att.clock_in.date(), work_shift.end_time)
                    shift_start = datetime.combine(att.clock_in.date(), work_shift.start_time)

                    # If shift ends next day (night shift)
                    # if shift_end < att.clock_in:
                    #     shift_end += timedelta(days=1)

                    # if work_shift.is_cross_day: 
                    #     if shift_end < att.clock_in:
                    #         shift_end += timedelta(days=1)
                    #     else: 
                    #         shift_end += timedelta(days=1)
                    #         shift_start += timedelta(days=1)

                    if work_shift.is_cross_day:
                        shift_end += timedelta(days=1)
                    
                    hours = (
                        system_setting.missed_after
                        if system_setting and system_setting.missed_after
                        else config.settings.MISSED_AFTER
                    )

                    missed_time = shift_end + timedelta(hours=hours)

                    if now >= missed_time:
                        if not att.clock_out_status:
                            att.clock_out_status = "Missed"
                        att.active = False
                        print(f"{datetime.now()}[MISSED] Attendance {att.id} marked as Missed")

                except Exception as e:
                    print(f"Error updating attendance {att.id}: {e}")

            db.commit()

        except Exception as e:
            db.rollback()
            raise e

def update_attendance_status_absent():
    """
    Update attendance status to absent for users who have not clocked in.
    """

    now = datetime.now()

    with SessionLocal() as db:
        try:
            records = (
                db.query(TBL_ATTENDANCE, TBL_WORK_SHIFT, TBL_SYSTEM_SETTING)
                .outerjoin(TBL_WORK_SHIFT, and_(
                    TBL_WORK_SHIFT.id == TBL_ATTENDANCE.work_shift_id,
                    TBL_WORK_SHIFT.company_id == TBL_ATTENDANCE.company_id,
                    TBL_WORK_SHIFT.branch_id == TBL_ATTENDANCE.branch_id
                ))
                .outerjoin(TBL_SYSTEM_SETTING, and_(
                    TBL_SYSTEM_SETTING.company_id == TBL_ATTENDANCE.company_id,
                    TBL_SYSTEM_SETTING.branch_id == TBL_ATTENDANCE.branch_id,
                ))
                .filter(
                    TBL_ATTENDANCE.clock_in.is_(None), 
                    TBL_ATTENDANCE.clock_out.is_(None),
                    or_(
                        TBL_ATTENDANCE.status == 'Draft', 
                        TBL_ATTENDANCE.clock_out_status.is_(None), 
                    ),
                )
                .all()
            )

            print('=========> Attendance Absent Count : ', len(records))

            for att, work_shift, system_setting in records:
                print('WorkShift : ', work_shift.end_time if work_shift else None)
                if not work_shift or not work_shift.end_time:
                    continue

                shift_end = datetime.combine(
                    att.re_created_at.date(),
                    work_shift.end_time
                )

                # Apply absent after for cross day shift
                if work_shift.is_cross_day: 
                    shift_end += timedelta(days=1)

                # mark absent only after shift + 1 hour grace
                if now >= shift_end + timedelta(hours=1):
                    if att.status == "Draft":
                        att.status = "Absent"
                    if att.clock_out_status == None:
                        att.clock_out_status = "Absent"
                    att.active = False
                    print(f"[ABSENT] Attendance {att.id} marked as Absent")

            db.commit()

        except Exception as e:
            db.rollback()
            raise e

def alert_user_clock_in(): 
    """
    Alert users who have not clocked in.
    """
    now = datetime.now()
    today = now.date()
    updated = False  # Track if anything was changed

    with SessionLocal() as db:
        try:
            attendances_to_alert = db.query(TBL_ATTENDANCE).filter(
                TBL_ATTENDANCE.clock_in.is_(None),
                TBL_ATTENDANCE.clock_out.is_(None),
                TBL_ATTENDANCE.active == False,
                or_(
                    TBL_ATTENDANCE.is_alert_clock_in == False, 
                    TBL_ATTENDANCE.is_alert_clock_in.is_(None)
                ),
                func.date(TBL_ATTENDANCE.re_created_at) == now.date(),
            ).all()

            cw_query = db.query(TBL_COMPANY_SETTING).all()
            company_weekends = {cw.company_id: (cw.saturday, cw.sunday) for cw in cw_query}
            holiday_cache = {}

            for att in attendances_to_alert:
                user = db.query(TBL_USER).filter(TBL_USER.id == att.employee_id).first()
                if not user or not user.fcm_token:
                    continue

                # Get company weekend
                saturday, sunday = company_weekends.get(att.company_id, (None, True))
                if is_company_weekend(att.re_created_at.date(), saturday, sunday):
                    continue

                # Skip holidays
                if att.company_id not in holiday_cache: 
                    holiday_cache[att.company_id] = get_company_holiday(db, att.company_id)
                if att.re_created_at.date() in holiday_cache[att.company_id]:
                    continue
                
                workshift = db.query(TBL_WORK_SHIFT).filter(TBL_WORK_SHIFT.id == att.work_shift_id).first()
                if not workshift or not workshift.start_time:
                    continue

                shift_start_datetime = datetime.combine(att.re_created_at.date(), workshift.start_time)
                alert_time = shift_start_datetime - timedelta(minutes=15)

                # Skip very old shifts
                # if now > shift_start_datetime + timedelta(hours=12):
                #     continue   

                # Trigger alert once
                if alert_time <= now <= shift_start_datetime:
                    print('=========> Alert Attendance Clock In : ', att.id)
                    threading.Thread(
                        target=send_push.send_notification,
                        args=(
                            att.company_id,
                            att.branch_id,
                            user.fcm_token,
                            "Attendance",
                            "Alert",
                            "Don\'t forget to clock in!",
                            f"Don\'t forget to clock in! Your work start at {workshift.start_time.strftime('%I:%M %p')}",
                            f"Don\'t forget to clock in! Your work start at {workshift.start_time.strftime('%I:%M %p')}",
                            "ClockIn",
                            [user.id],
                        )
                    ).start()

                    att.is_alert_clock_in = True
                    updated = True

                    print(f"[ALERT] Sent alert to user {user.id} at {now}")

            # Commit once per run
            if updated:
                db.commit()
        except Exception as e: 
            db.rollback()
            raise e

def alert_user_clock_out(): 
    """
    Alert users who have not clocked out.
    """
    now = datetime.now()
    updated = False  # Track if anything was changed

    with SessionLocal() as db:
        try:
            attendances_to_alert = db.query(TBL_ATTENDANCE).filter(
                TBL_ATTENDANCE.clock_in != None,
                TBL_ATTENDANCE.clock_out == None,
                TBL_ATTENDANCE.active == True,
                or_(
                    TBL_ATTENDANCE.is_alert == False, 
                    TBL_ATTENDANCE.is_alert == None
                ),
            ).all()

            for att in attendances_to_alert:
                user = db.query(TBL_USER).filter(TBL_USER.id == att.employee_id).first()
                if not user or not user.fcm_token:
                    continue
                
                workshift = db.query(TBL_WORK_SHIFT).filter(TBL_WORK_SHIFT.id == att.work_shift_id).first()
                if not workshift or not workshift.end_time:
                    continue

                shift_end_datetime = datetime.combine(att.clock_in.date(), workshift.end_time)

                if workshift.is_cross_day:
                    shift_end_datetime += timedelta(days=1)

                alert_time = shift_end_datetime + timedelta(minutes=15)

                # Skip very old shifts
                if now > shift_end_datetime + timedelta(hours=12):
                    continue   

                # Trigger alert once
                if now >= alert_time:
                    threading.Thread(
                        target=send_push.send_notification,
                        args=(
                            att.company_id,
                            att.branch_id,
                            user.fcm_token,
                            "Attendance",
                            "Alert",
                            "You forgot to clock out!",
                            f"You clocked in at {att.clock_in.strftime('%I:%M %p')} but didn't clock out yet.",
                            f"You clocked in at {att.clock_in.strftime('%I:%M %p')} but didn't clock out yet.",
                            "ClockOut",
                            [user.id],
                        )
                    ).start()

                    print(f"[ALERT] Sent alert to user {user.id} at {now}")

                    att.is_alert = True
                    updated = True

            # Commit once per run
            if updated:
                db.commit()

        finally:
            db.close()

def get_user_access_companies_branches(user, db):
    rows = db.query(
        TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id,
        TBL_USER_LOCATION_ASSIGNMENT.accessible_branch_ids
    ).filter(
        TBL_USER_LOCATION_ASSIGNMENT.user_id == user.id
    ).all()

    data = {}

    for company_id, branch_ids in rows:
        if not branch_ids:
            continue

        branches = [b.strip() for b in branch_ids.split(",") if b.strip()]

        data.setdefault(company_id, []).extend(branches)

    # remove duplicates per company
    for company_id in data:
        data[company_id] = list(set(data[company_id]))

    return data


def get_user_workshift_ids(employee_id, company_id, branch_id, db):
    query = db.query(TBL_EMPLOYEE_WORKSHIFT.work_shift_id)\
        .outerjoin(TBL_WORK_SHIFT, TBL_EMPLOYEE_WORKSHIFT.work_shift_id == TBL_WORK_SHIFT.id)\
        .filter(
            TBL_EMPLOYEE_WORKSHIFT.employee_id == employee_id, 
            TBL_EMPLOYEE_WORKSHIFT.company_id == company_id, 
            TBL_EMPLOYEE_WORKSHIFT.branch_id == branch_id,
        ).order_by(TBL_WORK_SHIFT.start_time)
    
    workshift_ids = [row.work_shift_id for row in query.all()]
    return workshift_ids or []

def get_company_weekend(db, company_id):
    company_settings = (
        db.query(TBL_COMPANY_SETTING)
        .filter(TBL_COMPANY_SETTING.company_id == company_id)
        .first()
    )

    if not company_settings:
        return False, False

    return bool(company_settings.saturday), bool(company_settings.sunday)
    

def is_company_weekend(date, saturday, sunday):
    weekday = date.weekday()

    # Saturday
    if weekday == 5 and saturday:
        return True

    # Sunday
    if weekday == 6 and sunday:
        return True

    return False