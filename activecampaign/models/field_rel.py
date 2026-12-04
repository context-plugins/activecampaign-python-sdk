from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldRel(SdkBaseModel):
    field: Optional[str] = UNSET
    relid: Optional[str] = UNSET
    dorder: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class FieldRelDict(TypedDict):
    field: NotRequired[str]
    relid: NotRequired[str]
    dorder: NotRequired[str]
    cdate: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]
