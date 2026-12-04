from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.data_active_campaign_api_v3_accounts_api import (
    DataActiveCampaignApiV3AccountsApi,
    DataActiveCampaignApiV3AccountsApiDict,
)


class CustomInstructionListResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    data: DataActiveCampaignApiV3AccountsApi


class CustomInstructionListResponseDict(TypedDict):
    data: DataActiveCampaignApiV3AccountsApiDict
