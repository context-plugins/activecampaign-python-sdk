from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealTasktypeDealTasktypesResponseListAllDealTaskTypes(SdkBaseModel):
    cdate: Optional[Any] = UNSET
    defduration: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    status: Optional[str] = UNSET
    title: Optional[str] = UNSET
    udate: Optional[Any] = UNSET


class DealTasktypeDealTasktypesResponseListAllDealTaskTypesDict(TypedDict):
    cdate: NotRequired[Any]
    defduration: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[list[Any]]
    status: NotRequired[str]
    title: NotRequired[str]
    udate: NotRequired[Any]
