from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_tags_request import TagTagsRequest, TagTagsRequestDict


class TagsRequestUpdateATag(SdkBaseModel):
    tag: Optional[TagTagsRequest] = UNSET


class TagsRequestUpdateATagDict(TypedDict):
    tag: NotRequired[TagTagsRequestDict]
