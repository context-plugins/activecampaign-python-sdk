from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3ListsApi(SdkBaseModel):
    contact_goal_lists: Optional[str] = Field(default=UNSET, alias="contactGoalLists")
    user: Optional[str] = UNSET
    address_lists: Optional[str] = Field(default=UNSET, alias="addressLists")


class LinksActiveCampaignApiV3ListsApiDict(TypedDict):
    contact_goal_lists: NotRequired[str]
    user: NotRequired[str]
    address_lists: NotRequired[str]
