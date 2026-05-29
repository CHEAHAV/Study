from .models import *
from pydantic import BaseModel, validator
from core.db import db


class AppSettingSchema(BaseModel):
    id: str | None = None
    telegram_url: str | None = None
    youtube_url: str  | None = None
    facebook_url: str  | None = None
    instagram_url: str  | None = None
    twitter_url: str  | None = None
    tiktok_url: str  | None = None
    whatsapp_url: str  | None = None
    linkedin_url: str  | None = None
    threads_url: str  | None = None
    support_phone_1: str  | None = None
    support_phone_2: str  | None = None
    term_n_condition_url: str  | None = None
    term_n_condition: str  | None = None
    order: int  | None = None
    active: bool  | None = None
    about_us_url: str  | None = None
    faq_url: str  | None = None
    privacy_policy_url: str  | None = None
