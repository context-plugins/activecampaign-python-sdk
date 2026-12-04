from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3SavedResponsesApi(SdkBaseModel):
    user: Optional[str] = UNSET
    saved_response_category_saved_response: Optional[str] = Field(
        default=UNSET, alias="savedResponseCategorySavedResponse"
    )


class LinksActiveCampaignApiV3SavedResponsesApiDict(TypedDict):
    user: NotRequired[str]
    saved_response_category_saved_response: NotRequired[str]
