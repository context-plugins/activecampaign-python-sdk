from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_tags_response import TagTagsResponse, TagTagsResponseDict


class TagsResponse(SdkBaseModel):
    tag: Optional[TagTagsResponse] = UNSET


class TagsResponseDict(TypedDict):
    tag: NotRequired[TagTagsResponseDict]
