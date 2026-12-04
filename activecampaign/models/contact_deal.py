from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_contact_deal import LinksContactDeal, LinksContactDealDict


class ContactDeal(SdkBaseModel):
    deal: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    role: Optional[Any] = UNSET
    cdate: Optional[str] = UNSET
    created_timestamp: Optional[str] = UNSET
    updated_timestamp: Optional[str] = UNSET
    created_by: Optional[Any] = UNSET
    updated_by: Optional[Any] = UNSET
    links: Optional[LinksContactDeal] = UNSET
    id: Optional[str] = UNSET


class ContactDealDict(TypedDict):
    deal: NotRequired[str]
    contact: NotRequired[str]
    role: NotRequired[Any]
    cdate: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    created_by: NotRequired[Any]
    updated_by: NotRequired[Any]
    links: NotRequired[LinksContactDealDict]
    id: NotRequired[str]
