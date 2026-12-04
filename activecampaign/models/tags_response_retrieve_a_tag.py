from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_tags_response_retrieve_a_tag import TagTagsResponseRetrieveATag, TagTagsResponseRetrieveATagDict


class TagsResponseRetrieveATag(SdkBaseModel):
    tag: Optional[TagTagsResponseRetrieveATag] = UNSET


class TagsResponseRetrieveATagDict(TypedDict):
    tag: NotRequired[TagTagsResponseRetrieveATagDict]
