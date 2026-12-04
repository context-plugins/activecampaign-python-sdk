from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .form_forms_response import FormFormsResponse, FormFormsResponseDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class FormsResponseForms1(SdkBaseModel):
    forms: Optional[list[FormFormsResponse]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class FormsResponseForms1Dict(TypedDict):
    forms: NotRequired[list[FormFormsResponseDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]
