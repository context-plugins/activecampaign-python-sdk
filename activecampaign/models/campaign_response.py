from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CampaignResponse(SdkBaseModel):
    id: int = 0
    name: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    can_split_content: bool = Field(default=True, alias="canSplitContent")


class CampaignResponseDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    type_: NotRequired[str]
    can_split_content: NotRequired[bool]
