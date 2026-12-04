from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UserSimple(SdkBaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    account: int | None
    profile_image: str | None
    date_joined: RFC3339DateTime


class UserSimpleDict(TypedDict):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    account: int | None
    profile_image: str | None
    date_joined: RFC3339DateTime
