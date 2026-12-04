from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorActiveCampaignApiV3FieldsApi(SdkBaseModel):
    title: Optional[str] = UNSET
    detail: Optional[str] = UNSET
    code: Optional[str] = UNSET


class ErrorActiveCampaignApiV3FieldsApiDict(TypedDict):
    title: NotRequired[str]
    detail: NotRequired[str]
    code: NotRequired[str]
