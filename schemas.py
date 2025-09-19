from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Contacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None


class ReadContacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    address: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    date: Optional[datetime.date]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    user_id: Optional[int]=None


class ReadInteractions(BaseModel):
    date: Optional[datetime.date]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    estimated_value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date: Optional[datetime.date]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None


class ReadOpportunities(BaseModel):
    estimated_value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date: Optional[datetime.date]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PutContactsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    estimated_value: Optional[Any]=None
    stage: Optional[str]=None
    expected_close_date: Optional[Any]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    date: Optional[Any]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutInteractionsId(BaseModel):
    id: Optional[int]=None
    date: Optional[Any]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutOpportunitiesId(BaseModel):
    id: Optional[int]=None
    estimated_value: Optional[Any]=None
    stage: Optional[str]=None
    expected_close_date: Optional[Any]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True

