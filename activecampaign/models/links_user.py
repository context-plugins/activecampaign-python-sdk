from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksUser(SdkBaseModel):
    lists: Optional[str] = UNSET
    user_group: Optional[str] = Field(default=UNSET, alias="userGroup")
    deal_group_totals: Optional[str] = Field(default=UNSET, alias="dealGroupTotals")
    deal_group_users: Optional[str] = Field(default=UNSET, alias="dealGroupUsers")
    configs: Optional[str] = UNSET


class LinksUserDict(TypedDict):
    lists: NotRequired[str]
    user_group: NotRequired[str]
    deal_group_totals: NotRequired[str]
    deal_group_users: NotRequired[str]
    configs: NotRequired[str]
