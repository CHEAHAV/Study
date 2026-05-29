from api.currency.models import *
from decimal import ROUND_HALF_UP,Decimal
from re import sub
from core.db import db
import math

def formatCurrency(amount=0,currency=''):
    try:
        CurrencyObj  = db.query(TBL_CURRENCY).get(currency)
        NewAmount 	 = 0
        DecimalPlace = CurrencyObj.decimal_place

        if CurrencyObj:
            if not amount:
                amount = '0'
                
            amount 	= str(amount)
            Value 	= str(amount).replace('T','').replace('t','').replace('M','').replace('m','').replace('k','').replace('K','').replace(',','')
            Value 	= Decimal(Value)	


            if 't' in amount or 'T' in amount:
                Value = Value*10000
            elif 'k' in amount or 'K' in amount:
                Value = Value*1000
            elif 'm' in amount or 'M' in amount:
                        Value = Value*1000000

            MinimumUnit = CurrencyObj.minimum_unit
            if int(DecimalPlace)>0 or float(MinimumUnit)<= 0:
                FormatPlace 	= '0'
                for dc in range(int(CurrencyObj.decimal_place)-1):
                    FormatPlace += '0'
                FormatPlace = '.%s'%FormatPlace
                NewAmount = Decimal(Value).quantize(Decimal(FormatPlace), rounding=ROUND_HALF_UP)
            else:
                if float(MinimumUnit)>0.0:
                    FormatPlace = len(MinimumUnit)-1
                    NewAmount = float(Decimal(str(Value/int(MinimumUnit))).quantize(Decimal(FormatPlace), rounding=ROUND_HALF_UP)*int(MinimumUnit))
        FormatString 	=	'{:,.%sf}'%(DecimalPlace)
        NewAmount = FormatString.format(NewAmount)
        return NewAmount
        
    except Exception as e:
        raise e
        return 'Incorrect value'


def formatMoney(amount=0,currency=''):
    CurrencyObj  = db.query(TBL_CURRENCY).get(currency)
    CurrencySign =	CurrencyObj.currency_sign if CurrencyObj else ''
    NewAmount 	 =	formatCurrency(amount=amount,currency=currency)

    return CurrencySign + ' ' + NewAmount

def formatMoneyDecimal(amount=0,currency=''):
    NewAmount 	=	formatCurrency(amount=amount,currency=currency).replace(',','')

    return NewAmount

def formatNumber(number='0',DecimalPlace='.01'):
    return Decimal(number).quantize(Decimal(DecimalPlace), rounding=ROUND_HALF_UP)


def formatNumberRound(number='0',DecimalPlace='.01'):
    FormatString =	'{:,.%sf}'%(len(DecimalPlace)-1)
    NewAmount = FormatString.format(Decimal(number).quantize(Decimal(DecimalPlace), rounding=ROUND_HALF_UP))
    return NewAmount

def getWordUnder100(Number, Language='EN'):
    try:
        Number = str(int(Number))
        if Language == 'EN':
            Dict	=	{
                            '0' : 'zero', '1' : 'one', '2' : 'two', '3' : 'three', '4' : 'four', '5' : 'five', 
                            '6' : 'six', '7' : 'seven', '8' : 'eight', '9' : 'nine', '10' : 'ten',
                            '11' : 'eleven', '12' : 'twelve', '13' : 'thirteen', '14' : 'fourteen', '15' : 'fifteen',
                            '16' : 'sixteen', '17' : 'seventeen', '18' : 'eighteen', '19' : 'nineteen', '20' : 'twenty',
                            '30' : 'thirty', '40' : 'forty', '50' : 'fifty',
                            '60' : 'sixty', '70' : 'seventy', '80' : 'eighty', '90' : 'ninety'
                        }
        else:
            Dict	=	{
                            '0' : 'សូន្យ', '1' : 'មួយ', '2' : 'ពីរ', '3' : 'បី', '4' : 'បួន', '5' : 'ប្រាំ', 
                            '6' : 'ប្រាំមួយ', '7' : 'ប្រាំពីរ', '8' : 'ប្រាំបី', '9' : 'ប្រាំបួន', '10' : 'ដប់',
                            '11' : 'ដប់មួយ', '12' : 'ដប់ពីរ', '13' : 'ដប់បី', '14' : 'ដប់បួន', '15' : 'ដប់ប្រាំ',
                            '16' : 'ដប់ប្រាំមួយ', '17' : 'ដប់ប្រាំពីរ', '18' : 'ដប់ប្រាំបី', '19' : 'ដប់ប្រាំបួន', '20' : 'ម្ភៃ',
                            '30' : 'សាមសិប', '40' : 'សែសិប', '50' : 'ហាសិប',
                            '60' : 'ហុកសិប', '70' : 'ចិតសិប', '80' : 'ប៉ែតសិប', '90' : 'កៅសិប'
                        }

        return Dict[Number]

    except Exception as e:
        raise

def getNumberSubfix(Index, Language='EN'):
    try:
        if Language == 'EN':
            List = ['', 'thousand', 'million', 'billion', 'trillion', 'quadrillion']
        elif Language == 'KH':
            List = ['', 'ពាន់', 'លាន', 'ពាន់​លាន', 'សែនកោដិ', 'ពាន់លាន']
        return List[Index]

    except Exception as e:
        raise

def getWordNumber(Number, Language='EN'):
    try:
        StrC100			=	{'EN':' hundred', 'KH':' រយ'}
        StrWord			=	''

        if len(Number) == 3:
            if int(Number[0]):
                StrWord = getWordUnder100(Number[0], Language=Language) + StrC100[Language]

            if int(Number[1:]) <= 20 and int(Number[1:]) > 0:
                StrWord = '%s %s'%(StrWord, getWordUnder100(Number[1:], Language=Language))
            elif int(Number[1:]) > 0:
                LastValue = getWordUnder100(Number[2], Language=Language) if int(Number[2]) else ''
                StrWord = '%s %s %s'%(StrWord, getWordUnder100(str(int(Number[1])*10), Language=Language), LastValue)

        elif len(Number) == 2:
            if int(Number) <= 20 and int(Number) > 0:
                StrWord = '%s %s'%(StrWord, getWordUnder100(Number, Language=Language))
            else:
                LastValue = getWordUnder100(Number[1], Language=Language) if int(Number[1]) != 0 else ''
                StrWord = '%s %s %s'%(StrWord, getWordUnder100(str(int(Number[0])*10), Language=Language), LastValue)
        else:
            StrWord = getWordUnder100(Number[0], Language=Language)

        return StrWord

    except Exception as e:
        raise

def numberToWord(Number, Currency='', Language='EN'):
    try:
        StrNum			= str(Number).replace(',','')
        ListNum			= StrNum.split('.')
        Number, Deci	= ListNum if len(ListNum) == 2 else [ListNum[0], 0]

        Section			= len(Number)//3
        SS				= len(Number)-((len(Number)//3)*3)
        Index 			= abs(len(Number)-1)//3
        StrWord 		= ''

        if SS:
            StrWord		= '%s %s'%(getWordNumber(Number[:SS], Language=Language),getNumberSubfix(Index, Language=Language))

        for x in range(0,Section):
            StrWord 	=	'%s %s %s'%(StrWord, getWordNumber(Number[SS+x*3:((x+1)*3)+SS], Language=Language),getNumberSubfix(Section-(x+1), Language=Language))
        
        if Currency == 'USD':
            if Language == 'EN':
                StrWord = '%s%s'%(StrWord, 'dollar(s)')
            elif Language == 'KH':
                StrWord = '%s%s'%(StrWord, 'ដុល្លារ')

        elif Currency == 'KHR':
            if Language == 'EN':
                StrWord = '%s%s'%(StrWord, 'riel')
            elif Language == 'KH':
                StrWord = '%s%s'%(StrWord, 'រៀល')

        if float(Deci) :
            Deci = str(float('0.%s'%Deci)).split('.')[1]
            if Language == 'EN':
                StrWord	=	'%s point %s'%(StrWord, getWordNumber(Deci, Language=Language))
                
            elif Language == 'KH':
                # StrWord	=	'%s ក្បៀស %s'%(StrWord, getWordNumber(Deci, Language=Language))
                StrWord	=	'%s និង %s'%(StrWord, getWordNumber(Deci, Language=Language))
                
            if Currency == 'USD':
                if Language == 'EN':
                    StrWord = '%s %s'%(StrWord, 'cent(s)')
                elif Language == 'KH':
                    StrWord = '%s %s'%(StrWord, 'សេន')

        StrWord	=	StrWord.strip()
        StrWord	=	StrWord.replace('  ',' ')

        if Language == 'KH':
            StrWord	=	StrWord.replace(' ','')

        return StrWord

    except Exception as e:
        raise

def formatKhmer(NewNember="0"):

    NewNemberList = NewNember.split(".")
    if len(NewNemberList) == 2:
        NewNember1 =  NewNemberList[0].replace(",",".")
        NewNember2 =  NewNemberList[1]
        NewNember = f"{NewNember1},{NewNember2}"
    else:
        NewNember = NewNember.replace(",",".")

    return NewNember

def formatLangNumber(number, lang='kh', format_kh=False):
    """Convert numbers in a given text to Khmer or another specified language."""
    try:
        # Dictionary to map English digits to Khmer digits
        NumberKh = {
            '1': '១',
            '2': '២',
            '3': '៣',
            '4': '៤',
            '5': '៥',
            '6': '៦',
            '7': '៧',
            '8': '៨',
            '9': '៩',
            '0': '០'
        }
        # Ensure the input is a string
        if not number:
            return ''
        text = str(number)

        # Convert numbers to Khmer if the language is Khmer
        if lang == 'kh':
            converted_text = ''.join(NumberKh.get(char, char) for char in text)
        else:
            converted_text = text

        # Apply additional formatting if needed
        if format_kh:
            converted_text = formatKhmer(converted_text)  # Assuming `formatKhmer` is a valid function

        return converted_text

    except Exception as e:
        # Log the exception and return the original text
        print(f'Log: {e}')
        return number
    

def round_khr(value):
    """Rounds KHR currency to the nearest 100."""
    return math.ceil(value / 100) * 100
