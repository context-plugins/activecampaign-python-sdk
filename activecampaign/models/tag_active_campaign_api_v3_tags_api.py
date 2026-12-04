from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagActiveCampaignApiV3TagsApi(SdkBaseModel):
    tag: Optional[str] = UNSET
    """Name of the new tag"""

    tag_type: Optional[str] = Field(default=UNSET, alias="tagType")
    """Tag-type of the new tag. Possible Values: template, contact"""

    description: Optional[str] = UNSET
    """Description of the new tag"""


class TagActiveCampaignApiV3TagsApiDict(TypedDict):
    tag: NotRequired[str]
    tag_type: NotRequired[str]
    description: NotRequired[str]
