from datetime 					import datetime, timedelta, date
import math, calendar

from lib.helper import loadSystemSettingObj



def getDateObj(Date):
    try:

        return datetime.strptime(str(Date), "%Y-%m-%d").date()
        
    except Exception as e:
        raise

def getNextDate(Date='',next=1):
    try:
        return getDateObj(Date) + timedelta(next)
        
    except Exception as e:
        raise



def getNextWeekEnd(Date):
    try:
        Date = getDateObj(Date)
        while Date.weekday() != 4: 
            Date += timedelta(1)
        return Date
        
    except Exception as e:
        raise
    

    

        
def getNameOfMonth(rangeOfMonth='01',language='EN'):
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

def convertDateToKhmerFormat(Date='', Opt='1'):
    GetDateObj 	= 	getDateObj(Date=Date)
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
    if Opt=='1':
        MergeDate =	'%s %s %s ឆ្នាំ%s'%(Date,Day,Month,Year)
    
    elif Opt=='2':
        MergeDate =	('%s %s, %s'%(Month, Day, Year)).replace('ទី','').replace('ខែ','')
    
    elif Opt=='3':
        MergeDate =	'%s %s, %s'%(Month, Day, Year)
    
    if Opt=='4':
        MergeDate =	'%s, %s %s %s'%(Date,Day,Month,Year)
         
    return MergeDate


def convertDateToKhmer(Date=''):
    GetDateObj = getDateObj(Date=Date)
    MonthInKH =	{
             '1':'មករា','2':'កុម្ភះ','3':'មីនា','4':'មេសា',
             '5':'ឧសភា','6':'មិថុនា','7':'កក្កដា','8':'សីហា','9':'កញ្ញា',
             '10':'តុលា','11':'វិច្ឆិការ','12':'ធ្នូ'
            }
    DayInKH = {'1':'០១','2':'០២','3':'០៣','4':'០៤','5':'០៥','6':'០៦','7':'០៧','8':'០៨','9':'០៩',
                    '10':'១០','11':'១១','12':'១២','13':'១៣','14':'១៤','15':'១៥','16':'១៦','17':'១៧','18':'១៨',
                    '19':'១៩','20':'២០','21':'២១','22':'២២','23':'២៣','24':'២៤','25':'២៥','26':'២៦','27':'២៧',
                    '28':'២៨','29':'២៩','30':'៣០','31':'៣១'
    }
    DateInKH = {'0':'ថ្ងៃច័ន្ទ','1':'ថ្ងៃអង្គារ','2':'ថ្ងៃពុធ','3':'ថ្ងៃព្រហស្បតិ៍','4':'ថ្ងៃសុក្រ','5':'ថ្ងៃសៅរ៍','6':'ថ្ងៃអាទិត្យ'}
    Year = str(GetDateObj.year).replace('0','០').replace('1','១').replace('2','២').\
                                         replace('3','៣').replace('4','៤').replace('5','៥').\
                                         replace('6','៦').replace('7','៧').replace('8','៨').replace('9','៩')
                                         
    Day 		= DayInKH.get(str(GetDateObj.day))
    Month 		= MonthInKH.get(str(GetDateObj.month))
    Date 		= DateInKH.get(str(GetDateObj.weekday()))
    MergeDate =	'%s %s %s'%(Day, Month, Year)
         
    return MergeDate

def convertToKhmerNumber(num):
    return str(num).replace('0','០').replace('1','១').replace('2','២').replace('3','៣').replace('4','៤').replace('5','៥').\
                    replace('6','៦').replace('7','៧').replace('8','៨').replace('9','៩')

def convertTimeToKhmer(TimeStr, Opt='1'):
    t = TimeStr.split(':')
    M = int(t[1])
    
    if int(t[0])> 12:
        H = int(t[0])-12 
        if H <= 4:
            MA = 'រសៀល'
        elif H < 7:
            MA = 'ល្ងាច'
        else:
            MA = 'យប់'

    else:
        H = int(t[0])
        MA = 'ព្រឹក'
    if Opt == '1':
        return convertToKhmerNumber("ម៉ោង %s:%s នាទី %s"%(H,M,MA))
    
    elif Opt == '2':
        return convertToKhmerNumber("%s:%s នាទី"%(t[0],M))

    elif Opt == '3':
        return convertToKhmerNumber("ម៉ោង %s:%s នាទី"%(t[0],M))
    
    
      
def convertYearToLanguage(Year, Language='KH'):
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
        


def checkNoneWorkingDay(Date=''):
    Status 	=	False
    if Date:
        SystemSettingObj	=	loadSystemSettingObj(db)
        Saturday 			=	SystemSettingObj.Saturday
        Sunday 				=	SystemSettingObj.Sunday
        DayOfTheWeek 		=	getDateObj(Date=Date).weekday()
        if (Saturday=='Y' and str(DayOfTheWeek)=='5') or (Sunday=='Y' and str(DayOfTheWeek)=='6'):
            Status = True

    return Status




def getNumberOfDayBetweenTwoDate(fromDate='',toDate=''):
    Days = 0
    if fromDate and toDate:
        FromDate 	= datetime.strptime(str(fromDate), "%Y-%m-%d")
        ToDate 		= datetime.strptime(str(toDate), "%Y-%m-%d")
        Delta 		= ToDate - FromDate
        Days 		=  Delta.days
    return Days # that's it


def getNextMonth30(Date='',next=1):
    try:
        Date 		= getDateObj(Date=Date)
        Days 		= next*30
        NextMonth 	=	Date+timedelta(days=Days)
        return NextMonth
    except Exception as e:
        return str(e)

def getNextWeek(Date='',next=1):
    try:
        Days 		= next*7
        Date 		= getDateObj(Date=Date)
        NextWeek 	= Date + timedelta(days=Days)
        return NextWeek
    except Exception as e:
        return str(e)


def convertFormatDate(Date):
    NewDate = datetime.strptime(str(Date), '%Y-%m-%d').strftime('%a, %d-%m-%Y')
    return NewDate

def getDuration(startDate = '' , endDate = ''):
    StartDate 		= datetime.strptime(str(startDate).split('.')[0],'%Y-%m-%d %H:%M:%S')
    EndDate 			= datetime.strptime(str(endDate).split('.')[0],'%Y-%m-%d %H:%M:%S')
    StartDateHour = StartDate.hour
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
            SMN		=	DObj.strftime("%b")
            DR		=	Format.replace('YYYY',YYYY).replace('MM',MM).replace('DD',DD).replace('LDN',LDN).replace('LMN',LMN).replace('SMN',SMN)
            if ENN=='N':
                DR	=	str(DR).replace('0','០').replace('1','១').replace('2','២').\
                                replace('3','៣').replace('4','៤').replace('5','៥').\
                                replace('6','៦').replace('7','៧').replace('8','៨').replace('9','៩')

        else:
            LDN		=	DObj.strftime("%A")
            LMN		=	DObj.strftime("%B")
            SMN		=	DObj.strftime("%b")
            DR		=	Format.replace('YYYY',YYYY).replace('MM',MM).replace('DD',DD).replace('LDN',LDN).replace('LMN',LMN).replace('SMN',SMN)

        return DR

    except Exception as e:
        return D

def find_diff_date_in_dhms(dt1, dt2):
    """Finds the difference between two datetimes in days, hours, minutes, and seconds."""
    delta = dt1 - dt2

    days = delta.days
    hours = delta.seconds // 3600
    minutes = (delta.seconds % 3600) // 60
    seconds = delta.seconds % 60

    return days, hours, minutes, seconds

def getDurationAgo(start_date:str, end_date=datetime.now(), lang:str='en')-> str:
    """
    Get a datetime object or a int() Epoch timestamp and return a
    pretty string like 'an hour ago', 'Yesterday', '3 months ago',
    'just now', etc
    """
    time_dict = dict(kh=dict(yesterday='ម្សិលមិញ',
                                days='ថ្ងៃមុន',
                                weeks='សប្តាហ៍មុន',
                                months='ខែមុន',
                                years='ឆ្នាំមុន'))
    try:
        if not isinstance(start_date, datetime):
            start_date = str(start_date).split('-')
            start_date = datetime(int(start_date[0]), int(start_date[1]), int(start_date[2]), 0, 0)

        if not isinstance(start_date, datetime):
            end_date = str(end_date).split('-')
            end_date = datetime(int(end_date[0]), int(end_date[1]), int(end_date[2]), 0, 0)

        diff = end_date - start_date
        second_diff = diff.seconds
        day_diff = diff.days
        
        if day_diff < 0:
            res = ''

        if day_diff == 0:
            if second_diff < 10:
                res = "just now"
            elif second_diff < 60:
                res = str(second_diff) + " seconds ago"
            elif second_diff < 120:
                res = "a minute ago"
            elif second_diff < 3600:
                res = str(second_diff // 60) + " minutes ago"
            elif second_diff < 7200:
                res = "an hour ago"
            elif second_diff < 86400:
                res = str(second_diff // 3600) + " hours ago"
        elif day_diff == 1:
            res = time_dict.get(lang,{}).get('yesterday', 'yesterday')
        elif day_diff < 7:
            res = f"{day_diff} {time_dict.get(lang,{}).get('days', 'days ago')}"
        elif day_diff < 31:
            res = f"{day_diff // 7} {time_dict.get(lang,{}).get('weeks', 'weeks ago')}"
        elif day_diff < 365:
            res = f"{day_diff // 30} {time_dict.get(lang,{}).get('months', 'months ago')}"
        else:
            res = f"{day_diff // 365} {time_dict.get(lang,{}).get('years', 'years ago')}"

        return convertToKhmerNumber(res) if lang == 'kh' else res
        
    except Exception as e:
        raise e
    
def convert_to_khmer_date(date_str, option: int = 1):
    
    """
    # Example usage
    date_str = "1990-10-18 00:00:00"
    khmer_date_of_birth = convert_to_khmer_date(date_str)
    print(khmer_date_of_birth)
    """
    
    result = ""
    # Define Khmer numbers and month names
    khmer_numbers = "០១២៣៤៥៦៧៨៩"
    khmer_months = [
        "មករា", "កុម្ភៈ", "មីនា", "មេសា", "ឧសភា", "មិថុនា",
        "កក្កដា", "សីហា", "កញ្ញា", "តុលា", "វិច្ឆិកា", "ធ្នូ"
    ]

    # Parse the input date string
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")

    # Convert the date parts to Khmer
    day = ''.join(khmer_numbers[int(d)] for d in f"{date_obj.day:02}")
    month = khmer_months[date_obj.month - 1]
    year = ''.join(khmer_numbers[int(d)] for d in str(date_obj.year))
    
    if option == 1:
        result = f"ថ្ងៃទី {day} ខែ {month} ឆ្នាំ {year}"
    elif option == 2:
        result = f"{day} {month} {year}"

    # # Combine into Khmer date of birth format
    return result


def convert_to_khmer_number(number):
    """
    # Example usage
    number = "FLB0032989"
    khmer_number = convert_to_khmer_number(number)
    print(khmer_number)
    """
    
    # Define Khmer numbers
    khmer_numbers = "០១២៣៤៥៦៧៨៩"
    
    # Convert each digit to Khmer equivalent, keep non-digit characters unchanged
    return ''.join(khmer_numbers[int(digit)] if digit.isdigit() else digit for digit in str(number))
