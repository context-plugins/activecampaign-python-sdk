from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealCustomFieldDataBulkUpdateResponse(SdkBaseModel):
    message: Optional[str] = UNSET


class DealCustomFieldDataBulkUpdateResponseDict(TypedDict):
    message: NotRequired[str]
