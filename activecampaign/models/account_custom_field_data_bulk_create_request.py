from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .array import Array, ArrayDict


class AccountCustomFieldDataBulkCreateRequest(SdkBaseModel):
    array: Optional[Array] = UNSET


class AccountCustomFieldDataBulkCreateRequestDict(TypedDict):
    array: NotRequired[ArrayDict]
