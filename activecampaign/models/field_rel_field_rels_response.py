from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldRelFieldRelsResponse(SdkBaseModel):
    relid: int = 0
    field: int = 0
    cdate: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class FieldRelFieldRelsResponseDict(TypedDict):
    relid: NotRequired[int]
    field: NotRequired[int]
    cdate: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]
