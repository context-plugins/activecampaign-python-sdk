from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountCustomFieldDataBulkCreateResponse(SdkBaseModel):
    message: Optional[str] = UNSET


class AccountCustomFieldDataBulkCreateResponseDict(TypedDict):
    message: NotRequired[str]
