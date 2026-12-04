from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .page_input import PageInput, PageInputDict


class MetaActiveCampaignApiV3ContactsApi(SdkBaseModel):
    total: Optional[str] = UNSET
    page_input: Optional[PageInput] = UNSET


class MetaActiveCampaignApiV3ContactsApiDict(TypedDict):
    total: NotRequired[str]
    page_input: NotRequired[PageInputDict]
