from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_field_option import LinksFieldOption, LinksFieldOptionDict


class FieldOption(SdkBaseModel):
    orderid: int = 0
    value: Optional[str] = UNSET
    label: Optional[str] = UNSET
    isdefault: int = 0
    field: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksFieldOption] = UNSET
    id: Optional[str] = UNSET


class FieldOptionDict(TypedDict):
    orderid: NotRequired[int]
    value: NotRequired[str]
    label: NotRequired[str]
    isdefault: NotRequired[int]
    field: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksFieldOptionDict]
    id: NotRequired[str]
