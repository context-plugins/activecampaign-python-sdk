from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_user import LinksUser, LinksUserDict


class UserUsersResponseUpdateUser(SdkBaseModel):
    username: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    email: Optional[str] = UNSET
    phone: Optional[str] = UNSET
    signature: Optional[str] = UNSET
    user_group: Optional[str] = Field(default=UNSET, alias="userGroup")
    links: Optional[LinksUser] = UNSET
    id: Optional[str] = UNSET


class UserUsersResponseUpdateUserDict(TypedDict):
    username: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: NotRequired[str]
    phone: NotRequired[str]
    signature: NotRequired[str]
    user_group: NotRequired[str]
    links: NotRequired[LinksUserDict]
    id: NotRequired[str]
