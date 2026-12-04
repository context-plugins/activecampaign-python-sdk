from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3TagsApi(SdkBaseModel):
    contact_goal_tags: Optional[str] = Field(default=UNSET, alias="contactGoalTags")


class LinksActiveCampaignApiV3TagsApiDict(TypedDict):
    contact_goal_tags: NotRequired[str]
