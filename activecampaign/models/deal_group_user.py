from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_group_user import LinksDealGroupUser, LinksDealGroupUserDict


class DealGroupUser(SdkBaseModel):
    cdate: Optional[Any] = UNSET
    deal_group: Optional[str] = Field(default=UNSET, alias="dealGroup")
    id: Optional[str] = UNSET
    links: Optional[LinksDealGroupUser] = UNSET
    user: Optional[str] = UNSET


class DealGroupUserDict(TypedDict):
    cdate: NotRequired[Any]
    deal_group: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[LinksDealGroupUserDict]
    user: NotRequired[str]
