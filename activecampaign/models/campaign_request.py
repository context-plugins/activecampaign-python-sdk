from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class CampaignRequest(SdkBaseModel):
    name: str
    type_: str = Field(alias="type")
    can_split_content: bool = Field(default=False, alias="canSplitContent")


class CampaignRequestDict(TypedDict):
    name: str
    type_: str
    can_split_content: NotRequired[bool]
