from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagTagsRequest(SdkBaseModel):
    tag: Optional[str] = UNSET
    """Name of the tag being updated"""

    tag_type: Optional[str] = Field(default=UNSET, alias="tagType")
    """Tag-type of the tag being updated. Possible Values: template, contact"""

    description: Optional[str] = UNSET
    """Description of the tag being updated"""


class TagTagsRequestDict(TypedDict):
    tag: NotRequired[str]
    tag_type: NotRequired[str]
    description: NotRequired[str]
