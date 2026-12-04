from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3FieldsApi(SdkBaseModel):
    options: Optional[str] = UNSET
    relations: Optional[str] = UNSET


class LinksActiveCampaignApiV3FieldsApiDict(TypedDict):
    options: NotRequired[str]
    relations: NotRequired[str]
