from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_role import LinksDealRole, LinksDealRoleDict


class DealRole(SdkBaseModel):
    title: Optional[str] = UNSET
    created_timestamp: Optional[str] = UNSET
    updated_timestamp: Optional[str] = UNSET
    links: Optional[LinksDealRole] = UNSET
    id: Optional[str] = UNSET


class DealRoleDict(TypedDict):
    title: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    links: NotRequired[LinksDealRoleDict]
    id: NotRequired[str]
