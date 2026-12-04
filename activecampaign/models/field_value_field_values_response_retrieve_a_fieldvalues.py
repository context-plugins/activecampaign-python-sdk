from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_field_value import LinksFieldValue, LinksFieldValueDict


class FieldValueFieldValuesResponseRetrieveAFieldvalues(SdkBaseModel):
    contact: Optional[str] = UNSET
    field: Optional[Any] = UNSET
    value: Optional[Any] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksFieldValue] = UNSET
    id: Optional[str] = UNSET
    owner: Optional[Any] = UNSET


class FieldValueFieldValuesResponseRetrieveAFieldvaluesDict(TypedDict):
    contact: NotRequired[str]
    field: NotRequired[Any]
    value: NotRequired[Any]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksFieldValueDict]
    id: NotRequired[str]
    owner: NotRequired[Any]
