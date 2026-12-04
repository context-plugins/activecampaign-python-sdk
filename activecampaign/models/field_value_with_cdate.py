from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_field_value import LinksFieldValue, LinksFieldValueDict


class FieldValueWithCdate(SdkBaseModel):
    contact: int = 0
    field: int = 0
    value: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksFieldValue] = UNSET
    owner: int = 0
    id: Optional[str] = UNSET


class FieldValueWithCdateDict(TypedDict):
    contact: NotRequired[int]
    field: NotRequired[int]
    value: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksFieldValueDict]
    owner: NotRequired[int]
    id: NotRequired[str]
