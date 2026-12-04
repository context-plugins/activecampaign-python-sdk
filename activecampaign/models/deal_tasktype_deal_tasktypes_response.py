from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealTasktypeDealTasktypesResponse(SdkBaseModel):
    cdate: Optional[str] = UNSET
    defduration: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    status: Optional[str] = UNSET
    title: Optional[str] = UNSET
    udate: Optional[str] = UNSET


class DealTasktypeDealTasktypesResponseDict(TypedDict):
    cdate: NotRequired[str]
    defduration: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[list[Any]]
    status: NotRequired[str]
    title: NotRequired[str]
    udate: NotRequired[str]
