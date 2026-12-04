from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_status import ErrorWithStatus, ErrorWithStatusDict


class AccountCustomFieldData404ErrorModel(SdkBaseModel):
    errors: Optional[list[ErrorWithStatus]] = UNSET


class AccountCustomFieldData404ErrorModelDict(TypedDict):
    errors: NotRequired[list[ErrorWithStatusDict]]
