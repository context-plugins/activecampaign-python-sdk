from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .page_input_meta import PageInputMeta, PageInputMetaDict


class MetaContactsResponse(SdkBaseModel):
    total: Optional[str] = UNSET
    page_input: Optional[PageInputMeta] = UNSET


class MetaContactsResponseDict(TypedDict):
    total: NotRequired[str]
    page_input: NotRequired[PageInputMetaDict]
