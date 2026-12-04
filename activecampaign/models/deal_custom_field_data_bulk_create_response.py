from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealCustomFieldDataBulkCreateResponse(SdkBaseModel):
    message: Optional[str] = UNSET


class DealCustomFieldDataBulkCreateResponseDict(TypedDict):
    message: NotRequired[str]
