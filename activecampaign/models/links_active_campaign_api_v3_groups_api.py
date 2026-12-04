from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3GroupsApi(SdkBaseModel):
    group_definition: Optional[str] = Field(default=UNSET, alias="groupDefinition")


class LinksActiveCampaignApiV3GroupsApiDict(TypedDict):
    group_definition: NotRequired[str]
