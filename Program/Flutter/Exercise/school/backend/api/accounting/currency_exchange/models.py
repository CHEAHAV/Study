from core.model import *

class CURRENCY_EXCHANGE_PARENT():
    from_currency_id = Column(String(64))
    to_currency_id   = Column(String(64))
    from_account_id  = Column(String(64))
    to_account_id    = Column(String(64))
    buy_rate         = Column(Numeric(28,16))
    sell_rate        = Column(Numeric(28,16))
    exchange_rate    = Column(Numeric(28,16))
    from_amount      = Column(Numeric(28,9))
    to_amount        = Column(Numeric(28,9))
    lcy_amount       = Column(Numeric(28,9))
    gain_loss_amount = Column(Numeric(28,9))
    transaction_date = Column(String(10))
    reference        = Column(String(50))
    note             = Column(String(250))
    purpose_id       = Column(String(64))


class TBL_CURRENCY_EXCHANGE(CURRENCY_EXCHANGE_PARENT,CoreModel):
    pass

class TBL_CURRENCY_EXCHANGE_UNAUTH(CURRENCY_EXCHANGE_PARENT,CoreModel):
    pass

class TBL_CURRENCY_EXCHANGE_HISTORY(CURRENCY_EXCHANGE_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_CURRENCY_EXCHANGE_DELETED(CURRENCY_EXCHANGE_PARENT,CoreModel):
    pass

class TBL_CURRENCY_EXCHANGE_REJECTED(CURRENCY_EXCHANGE_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
