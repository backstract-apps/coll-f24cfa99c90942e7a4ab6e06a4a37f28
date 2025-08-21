from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadNotes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

