from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Organization(SdkBaseModel):
    name: Optional[str] = UNSET
    created_timestamp: Optional[str] = UNSET
    updated_timestamp: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    id: Optional[str] = UNSET
    owner: Optional[str] = UNSET


class OrganizationDict(TypedDict):
    name: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    userid: NotRequired[str]
    id: NotRequired[str]
    owner: NotRequired[str]
