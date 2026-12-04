from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict


class AccountsBulkDeleteResponse(SdkBaseModel):
    meta: Optional[Meta] = UNSET


class AccountsBulkDeleteResponseDict(TypedDict):
    meta: NotRequired[MetaDict]
