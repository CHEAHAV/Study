from api.accounting.acc_setting.models import TBL_ACC_SETTING
from api.system_date.models import TBL_SYSTEM_DATE
# from app.SetupHoliday.models 	import *
# from app.global_load_select 	import loadBaseCurrency, loadSystemSettingObj
from datetime 					import datetime, timedelta, date
from dateutil 					import relativedelta
import math
import calendar
# from core.db import db
from sqlalchemy.orm import Session

from lib.helper import loadSystemSettingObj


# import datetime
# nextmonth = datetime.date.today() + relativedelta.relativedelta(months=1)

class DATE_TOOL():
    def __init__(self, db: Session, **kwargs):
        self.db = db
        self.kwargs = kwargs

    def getSystemDateObj(self):
        try:
            return self.db.query(TBL_SYSTEM_DATE).first()
            
        except Exception as e:
            raise

    def getDateObj(self, Date):
        try:

            return datetime.strptime(str(Date), "%Y-%m-%d").date()
            
        except Exception as e:
            raise

    def getNextDate(self, Date='',next=1):
        try:
            return self.getDateObj(Date) + timedelta(next)
            
        except Exception as e:
            raise

    def getPreviousDate(self, Date='', prev=1):
        try:
            return self.getDateObj(Date) - timedelta(prev)
            
        except Exception as e:
            raise

    def getMaturityDate(self, Date='', Installment=1, BackwardForward='', RepaymentFrequency=1, FirstCollectionDate='', Frequency=1):
        try:
            NextTransactionDate = Date
            NextCollectionDate  =  FirstCollectionDate
   
            for no in range(0,Installment):
                No = no + 1
                IsEnd   = False
                if str(BackwardForward)   == '1' and str(RepaymentFrequency) == '1':
                    BackwardForward     =  '2'
                if str(RepaymentFrequency) == '1':
                    NextDate = self.getNextDate(Date=NextCollectionDate,next=Frequency)
                    CheckHolidayCollectionDate     =   self.getBackwardOrForwardOfWorkingDay(Date=NextDate,bwfw=BackwardForward)
                elif str(RepaymentFrequency) == '2':
                    NextDate = self.getNextWeek(Date=NextCollectionDate, next=Frequency)
                    CheckHolidayCollectionDate     =   self.getBackwardOrForwardOfWorkingDay(Date=NextDate,bwfw=BackwardForward)
                elif str(RepaymentFrequency) == '3':
                    NextDate = self.getNextMonth(Date=NextCollectionDate, next=Frequency)
                    CheckHolidayCollectionDate     =   self.getBackwardOrForwardOfWorkingDay(Date=NextDate,bwfw=BackwardForward)
                    
                NextCollectionDate         =  CheckHolidayCollectionDate
            
            return NextCollectionDate
        except Exception as e:
            raise
 
    def getNextWeekEnd(self, Date):
        try:
            Date = self.getDateObj(Date)
            while Date.weekday() != 4: 
                Date += timedelta(1)
            return Date
            
        except Exception as e:
            raise
        
    def getNextMonthEnd(self, Date):
        try:
            Date = self.getDateObj(Date)
            Date = '%s-%s-%s'%(Date.year, Date.month,calendar.monthrange(Date.year, Date.month)[1])
            return self.getDateObj(Date)
            
        except Exception as e:
            raise
        
    def getNextYearEnd(self, Date):
        try:
            Date = self.getDateObj(Date)
            SystemSettingObj =	self.db.query(TBL_ACC_SETTING).first()
            MonthOfYearEnd	 =	int(SystemSettingObj.month_of_year_end)
            Year 			 =	Date.year
            if MonthOfYearEnd < Date.month: 
                Year +=	1
            Date = '%s-%s-%s'%(Year, MonthOfYearEnd,calendar.monthrange(Year, MonthOfYearEnd)[1])
            return self.getDateObj(Date)
            
        except Exception as e:
            raise
        
    def getPreviousMonthEnd(self, Date):
        try:
            Date = self.getDateObj(Date)
            return date(Date.year, Date.month, 1) - timedelta(1)
            
        except Exception as e:
            raise
        
    def getPreviousYearEnd(self, Date):
    
        Date = self.getDateObj(Date)
        AccSettingObj	=	self.db.query(TBL_ACC_SETTING).first()
        MonthOfYearEnd		=	int(AccSettingObj.month_of_year_end)
        Year 				=	Date.year
        if MonthOfYearEnd >= Date.month: Year 	=	Date.year-1
        return date(Year, MonthOfYearEnd, calendar.monthrange(Year, MonthOfYearEnd)[1])
        
        
            
    def getNameOfMonth(self,rangeOfMonth='01',language='EN'):
        Month = {'EN':{
                 '01':'January','02':'February','03':'March','04':'April',
                 '05':'May','06':'June','07':'July','08':'August','09':'September',
                 '10':'October','11':'November','12':'December'
                },
                'KH':{
                 '01':'មករា','02':'កុម្ភះ','03':'មីនា','04':'មេសា',
                 '05':'ឧសភា','06':'មិថុនា','07':'កក្កដា','08':'សីហា','09':'កញ្ញា',
                 '10':'តុលា','11':'វិច្ឆិការ','12':'ធ្នូ'
                }
                }

        return Month.get(language).get(rangeOfMonth)

    def convertDateToKhmerFormat(self,Date=''):
        GetDateObj 	= 	self.getDateObj(Date=Date)
        MonthInKH 		=	{
                 '1':'ខែមករា','2':'ខែកុម្ភះ','3':'ខែមីនា','4':'ខែមេសា',
                 '5':'ខែឧសភា','6':'ខែមិថុនា','7':'ខែកក្កដា','8':'ខែសីហា','9':'ខែកញ្ញា',
                 '10':'ខែតុលា','11':'ខែវិច្ឆិការ','12':'ខែធ្នូ'
                }
        DayInKH 	=	{'1':'ទី០១','2':'ទី០២','3':'ទី០៣','4':'ទី០៤','5':'ទី០៥','6':'ទី០៦','7':'ទី០៧','8':'ទី០៨','9':'ទី០៩',
                        '10':'ទី១០','11':'ទី១១','12':'ទី១២','13':'ទី១៣','14':'ទី១៤','15':'ទី១៥','16':'ទី១៦','17':'ទី១៧','18':'ទី១៨',
                        '19':'ទី១៩','20':'ទី២០','21':'ទី២១','22':'ទី២២','23':'ទី២៣','24':'ទី២៤','25':'ទី២៥','26':'ទី២៦','27':'ទី២៧',
                        '28':'ទី២៨','29':'ទី២៩','30':'ទី៣០','31':'ទី៣១'
        }
        DateInKH 	=	{'0':'ថ្ងៃច័ន្ទ','1':'ថ្ងៃអង្គារ','2':'ថ្ងៃពុធ','3':'ថ្ងៃព្រហស្បតិ៍','4':'ថ្ងៃសុក្រ','5':'ថ្ងៃសៅរ៍','6':'ថ្ងៃអាទិត្យ'}
        YearInKH 	=	{'2010':'','2011':'','2012':'','2013':'','2014':'','2015':'','2016':'',
                         '2017':'','2018':'','2019':'','2020':'','2021':'','2022':'','2023':'',
                         '2024':'','2025':'','2026':'','2027':'','2028':'','2029':'','2030':'',
                         '2031':'','2032':'','2033':'','2034':'','2035':'','2036':'','2037':'',
                         '2038':'','2039':'','2040':'','2041':'','2042':'','2043':''
                         }
        Year 		=	str(GetDateObj.year).replace('0','០').replace('1','១').replace('2','២').\
                                             replace('3','៣').replace('4','៤').replace('5','៥').\
                                             replace('6','៦').replace('7','៧').replace('8','៨').replace('9','៩')
        Day 		=	DayInKH.get(str(GetDateObj.day))
        Month 		=	MonthInKH.get(str(GetDateObj.month))
        Date 		=	DateInKH.get(str(GetDateObj.weekday()))
        MergeDate 	=	'%s %s %s ឆ្នាំ%s'%(Date,Day,Month,Year)
        return MergeDate

    def convertYearToLanguage(self, Year, Language='KH'):
        try:
            
            if Language == 'KH':
                return str(Year).replace('0','០').replace('1','១').replace('2','២').\
                                                 replace('3','៣').replace('4','៤').replace('5','៥').\
                                                 replace('6','៦').replace('7','៧').replace('8','៨').replace('9','៩')
            elif Language == 'EN':
                return str(Year).replace('០','0').replace('១''1').replace('២','2').\
                                                 replace('៣','3').replace('៤''4').replace('៥''5').\
                                                 replace('៦','6').replace('៧','7').replace('៨','8').replace('៩','9')

        except Exception as e:
            raise
            
    # format yyyy-mm-dd
    def checkHoliday(self,Date=''):
        try:
            
            Status = False
            if Date:
                CheckNoneWorkingDay =	self.checkNoneWorkingDay(Date=Date)
                DataDateHoliday 	= 	self.db.query(TBL_SETUP_HOLIDAY_SUB).filter(TBL_SETUP_HOLIDAY_SUB.DateOfHoliday==str(Date)).first()
                if DataDateHoliday or CheckNoneWorkingDay:
                    Status = True
            return Status 
        except Exception as e:
            raise e

    def checkNoneWorkingDay(self,Date=''):
        Status 	=	False
        if Date:
            SystemSettingObj	=	loadSystemSettingObj(db=self.db)
            Saturday 			=	SystemSettingObj.Saturday
            Sunday 				=	SystemSettingObj.Sunday
            DayOfTheWeek 		=	self.getDateObj(Date=Date).weekday()
            if (Saturday=='Y' and str(DayOfTheWeek)=='5') or (Sunday=='Y' and str(DayOfTheWeek)=='6'):
                Status = True

        return Status


    def getBackwardOrForwardOfWorkingDay(self,Date='',bwfw=''):
        NextDay = Date
        Date 	= Date
        OldMonth = self.getDateObj(Date)
        InMonth  = False
        operation = ''
        if bwfw=='1':
            operation = '-'
        elif bwfw=='2':
            operation = '+'
        elif bwfw == '3':
            operation = '-'
            InMonth   = True
        elif bwfw == '4':
            operation = '+'
            InMonth   = True

        if Date and (operation=='+' or operation=='-'):
            IsTrue = True
            # print(Date)
            while IsTrue:
                if self.checkHoliday(Date=Date):
                    Date = eval('self.getDateObj(Date) %s timedelta(1)'%operation)
                    if InMonth:
                        if OldMonth.month != Date.month:
                            operation = '-' if operation == '+' else '+'
                            Date = NextDay
                    # print('Old month+++',OldMonth.month)
                    # print('NewMonth',Date.month)
                else:
                    IsTrue = False
                    NextDay = Date
        return NextDay

    def getNumberOfDayBetweenTwoDate(self,fromDate='',toDate=''):
        Days = 0
        if fromDate and toDate:
            FromDate 	= datetime.strptime(str(fromDate), "%Y-%m-%d")
            ToDate 		= datetime.strptime(str(toDate), "%Y-%m-%d")
            Delta 		= ToDate - FromDate
            Days 		=  Delta.days
        return Days # that's it

    def getNextMonth(self,Date='',next=1,dayFirstCollection=''):
        try:
            Date 		= self.getDateObj(Date=Date)
            NextMonth 	=	Date+relativedelta.relativedelta(months=next)
            if dayFirstCollection:
                calendar.monthrange(2012,2)[1]
                # if int(dayFirstCollection)!=int(str(NextMonth)[8:]) and NextMonth.month != 2 :
                if int(dayFirstCollection)!=int(str(NextMonth)[8:]) and calendar.monthrange(NextMonth.year,NextMonth.month)[1] > int(dayFirstCollection):

                    NextMonth 	=	str(NextMonth)[:8]+dayFirstCollection
            return NextMonth
        except Exception as e:
            return str(e)

    def getNextMonth30(self,Date='',next=1):
        try:
            Date 		= self.getDateObj(Date=Date)
            Days 		= next*30
            NextMonth 	=	Date+timedelta(days=Days)
            return NextMonth
        except Exception as e:
            return str(e)

    def getNextWeek(self,Date='',next=1):
        try:
            Days 		= next*7
            Date 		= self.getDateObj(Date=Date)
            NextWeek 	= Date + timedelta(days=Days)
            return NextWeek
        except Exception as e:
            return str(e)


    def someMethod():

        currentSecond= datetime.now().second
        currentMinute = datetime.now().minute
        currentHour = datetime.now().hour

        currentDay = datetime.now().day
        currentMonth = datetime.now().month
        currentYear = datetime.now().year

    def updateSystemDate(self, NextSystemDate=''):
        try:
            SDateObj = self.getSystemDateObj()
            
            if not NextSystemDate:
                NextSystemDate = SDateObj.NextSystemDate

            SDateObj.current_system_date 	=	NextSystemDate
            # SDateObj.NextSystemDate 	=	self.getNextDate(NextSystemDate)
            # SDateObj.NextWeekEnd 		=	self.getNextWeekEnd(NextSystemDate)
            # SDateObj.NextMonthEnd 		=	self.getNextMonthEnd(NextSystemDate)
            # SDateObj.NextYearEnd 		=	self.getNextYearEnd(NextSystemDate)
            # SDateObj.PreviousYearEnd 	=	self.getPreviousYearEnd(NextSystemDate)
            # SDateObj.PreviousMonthEnd 	=	self.getPreviousMonthEnd(NextSystemDate)
            self.db.session.add(SDateObj)

        except Exception as e:
            raise

    def isMonthEnd(self):
        SystemDateObj = self.getSystemDateObj()
        if SystemDateObj.current_system_date == self.getNextMonthEnd(SystemDateObj.current_system_date):
            return True

        return False

    def isYearEnd(self):
        SystemDateObj = self.getSystemDateObj()
        if SystemDateObj.current_system_date == self.getNextYearEnd(SystemDateObj.current_system_date):
            return True

        return False

def convertFormatDate(Date):
    NewDate = datetime.strptime(str(Date), '%Y-%m-%d').strftime('%a, %d-%m-%Y')
    return NewDate

def getDuration(startDate = '' , endDate = ''):
    StartDate 		= datetime.strptime(str(startDate).split('.')[0],'%Y-%m-%d %H:%M:%S')
    EndDate 		= datetime.strptime(str(endDate).split('.')[0],'%Y-%m-%d %H:%M:%S')
    StartDateHour 	= StartDate.hour
    EndDateHour 	= EndDate.hour
    Hour 			= str(StartDateHour) + ":" + str(StartDate.minute) +" AM"
    if StartDateHour>12:
        Hour = 	str(StartDateHour/12)+":" + str(StartDate.minute) +" PM"
    Date 			= EndDate - StartDate
    days, seconds 	= Date.days, Date.seconds
    hours 			= days * 24 + seconds // 3600
    minutes 		= (seconds % 3600) // 60 
    Result 			= 'just now'
    Color 			= '#007bff'

    if minutes>0:
        Result 	= str(minutes)+' minutes ago'
        Color 	= '#ffc107'
    if hours>0:
        Result  = str(hours)+' hours ago'
        Color 	= '#ffc107'

    if days>0 and days < 365 :
        Result 	= str(days)+' days ago'
        if days>30:
            Result = Date
        Color 	=	'#dc3545'

    DataDic 	=	{'date':str(Date),'day':days,'hour':hours,'minute':minutes,'second':seconds,'label':str(Result),'color':Color}

    return DataDic




def getAge(starteDate='',EndDate=''):
    # Input Start Date Format: YYYY-MM-DD
    starteDate = datetime.strptime(starteDate, "%Y-%m-%d")

    if not EndDate:
        EndDate = date.today()
    else:
        EndDate = datetime.strptime(EndDate, "%Y-%m-%d")
        
    Age = EndDate.year - starteDate.year - ((EndDate.month, EndDate.day) < (starteDate.month, starteDate.day))
    
    if Age < 0:
        raise ValueError('Age must greater then or equal to zero.')
    return int(Age)

def getDateDiff(From, To):
    try:
        DateFrom 	= 	datetime.strptime(str(From),'%Y-%m-%d')
        DateTo 		= 	datetime.strptime(str(To),'%Y-%m-%d')

        NumOfDay 	=	DateTo - DateFrom

        return NumOfDay.days

    except:
        raise

def getDatediff360(From,To):
    DateFrom 	= 	datetime.strptime(str(From),'%Y-%m-%d')
    DateTo 		= 	datetime.strptime(str(To),'%Y-%m-%d')
    YearFrom	= int(DateFrom.year)
    MonthFrom	= int(DateFrom.month)
    DayFrom		= int(DateFrom.day)

    YearTo		= int(DateTo.year)
    MonthTo		= int(DateTo.month)
    DayTo		= int(DateTo.day)

    if DateTo >= DateFrom:

        DayResult	=	DayTo - DayFrom
    else:
        DayResult 	= 	(DayTo + 30) - DayFrom 
        MonthTo-=1


    if MonthTo >= MonthFrom:

        MonthResult	=	MonthTo - MonthFrom
    else:
        MonthResult 	= 	(MonthTo + 12) - MonthFrom 
        YearTo-=1


    if YearTo >= YearFrom:

        YearResult	=	YearTo - YearFrom
        
    if DateFrom > DateTo:

        print("DateTo %s must be greater then DateFrom %s." % (DateTo,DateFrom))
        flash("DateTo %s must be greater then DateFrom %s." % (DateTo,DateFrom))
        NumberOfDays 	= 0
    else:
        NumberOfDays=(YearResult*12*30)+(MonthResult*30)+DayResult

    return NumberOfDays

def getDateInFormat(D, Format='DD/MM/YYYY', Language='EN', ENN='N'):
    '''
    # DD day, MM month, YYYY year, LDN long day, SDN short day name, LMN long month name, SMN short month name
    
    Ex. 
    May 13, 2014  => LMN DD, YYYY
    Monday, March 22, 1999  => LDN, LMN DD, YYYY

    >>> from datetime import datetime as date
    >>> date.today().strftime("%A")
    >>> 'Monday'

    '''
    try:

        YYYY,MM,DD	=	D.split('-')
        DObj				=	datetime.strptime(str(D),'%Y-%m-%d')

        if Language == 'KH':

            DateInKH	=	{'0':'ច័ន្ទ','1':'អង្គារ','2':'ពុធ','3':'ព្រហស្បតិ៍','4':'សុក្រ','5':'សៅរ៍','6':'អាទិត្យ'}
            MonthInKH	=	{
                                     '01':'មករា','02':'កុម្ភះ','03':'មីនា','04':'មេសា',
                                     '05':'ឧសភា','06':'មិថុនា','07':'កក្កដា','08':'សីហា','09':'កញ្ញា',
                                     '10':'តុលា','11':'វិច្ឆិការ','12':'ធ្នូ'
                                    }
            LMN		=	MonthInKH.get(MM,'')
            LDN		=	DateInKH.get(str(DObj.weekday()),'')
            DR		=	Format.replace('YYYY',YYYY).replace('MM',MM).replace('DD',DD).replace('LDN',LDN).replace('LMN',LMN)
            if ENN=='N':
                DR	=	str(DR).replace('0','០').replace('1','១').replace('2','២').\
                                replace('3','៣').replace('4','៤').replace('5','៥').\
                                replace('6','៦').replace('7','៧').replace('8','៨').replace('9','៩')

        else:
            LDN		=	DObj.strftime("%A")
            LMN		=	DObj.strftime("%B")
            DR		=	Format.replace('YYYY',YYYY).replace('MM',MM).replace('DD',DD).replace('LDN',LDN).replace('LMN',LMN)

        return DR

    except Exception as e:
        return D
