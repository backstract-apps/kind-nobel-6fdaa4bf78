from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdminUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadAdminUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ReferralEvents(BaseModel):
    waitlist_entry_id: Optional[Union[int, float]]=None
    event_type: str
    ip_address: Optional[str]=None
    occurred_at_dt: Optional[Any]=None


class ReadReferralEvents(BaseModel):
    waitlist_entry_id: Optional[Union[int, float]]=None
    event_type: str
    ip_address: Optional[str]=None
    occurred_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WaitlistEntries(BaseModel):
    user_id: int
    referral_code: str
    referrer_entry_id: Optional[Union[int, float]]=None
    referral_count: int
    queue_position: int
    email_confirmed: int
    signed_up_at_dt: Any
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadWaitlistEntries(BaseModel):
    user_id: int
    referral_code: str
    referrer_entry_id: Optional[Union[int, float]]=None
    referral_count: int
    queue_position: int
    email_confirmed: int
    signed_up_at_dt: Any
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostReferralEvents(BaseModel):
    waitlist_entry_id: Optional[int]=None
    event_type: str = Field(..., max_length=20)
    ip_address: Optional[str]=None
    occurred_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReferralEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    waitlist_entry_id: Optional[int]=None
    event_type: str = Field(..., max_length=20)
    ip_address: Optional[str]=None
    occurred_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAdminUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWaitlistEntries(BaseModel):
    user_id: Union[int, float] = Field(...)
    referral_code: str = Field(..., max_length=50)
    referrer_entry_id: Optional[Union[int, float]]=None
    referral_count: Union[int, float] = Field(...)
    queue_position: Union[int, float] = Field(...)
    email_confirmed: Union[int, float] = Field(...)
    signed_up_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWaitlistEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    referral_code: str = Field(..., max_length=50)
    referrer_entry_id: Optional[Union[int, float]]=None
    referral_count: Union[int, float] = Field(...)
    queue_position: Union[int, float] = Field(...)
    email_confirmed: Union[int, float] = Field(...)
    signed_up_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetReferralEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_referral_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReferralEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_referral_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWaitlistEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_waitlist_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWaitlistEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_waitlist_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
