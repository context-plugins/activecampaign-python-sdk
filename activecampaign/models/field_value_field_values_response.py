from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_field_value import LinksFieldValue, LinksFieldValueDict


class FieldValueFieldValuesResponse(SdkBaseModel):
    contact: Optional[str] = UNSET
    field: Optional[str] = UNSET
    value: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksFieldValue] = UNSET
    id: Optional[str] = UNSET
    owner: Optional[str] = UNSET


class FieldValueFieldValuesResponseDict(TypedDict):
    contact: NotRequired[str]
    field: NotRequired[str]
    value: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksFieldValueDict]
    id: NotRequired[str]
    owner: NotRequired[str]
