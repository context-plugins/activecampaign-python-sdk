from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)
from .saved_response_with_ldate import SavedResponseWithLdate, SavedResponseWithLdateDict


class SavedResponsesResponseListAllSavedResponses(SdkBaseModel):
    saved_responses: Optional[list[SavedResponseWithLdate]] = Field(default=UNSET, alias="savedResponses")
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class SavedResponsesResponseListAllSavedResponsesDict(TypedDict):
    saved_responses: NotRequired[list[SavedResponseWithLdateDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]
