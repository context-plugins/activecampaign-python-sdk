from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealCustomFieldDataResponseDeleteACustomDealFieldData(SdkBaseModel):
    message: Optional[str] = UNSET


class DealCustomFieldDataResponseDeleteACustomDealFieldDataDict(TypedDict):
    message: NotRequired[str]
