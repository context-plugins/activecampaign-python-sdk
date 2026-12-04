from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .note_active_campaign_api_v3_deals_api import NoteActiveCampaignApiV3DealsApi, NoteActiveCampaignApiV3DealsApiDict


class DealsNotesRequest(SdkBaseModel):
    note: Optional[NoteActiveCampaignApiV3DealsApi] = UNSET


class DealsNotesRequestDict(TypedDict):
    note: NotRequired[NoteActiveCampaignApiV3DealsApiDict]
