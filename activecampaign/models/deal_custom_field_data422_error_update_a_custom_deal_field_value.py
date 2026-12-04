from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_detail_without_status import ErrorWithDetailWithoutStatus, ErrorWithDetailWithoutStatusDict


class DealCustomFieldData422ErrorUpdateACustomDealFieldValue(SdkBaseModel):
    errors: Optional[list[ErrorWithDetailWithoutStatus]] = UNSET


class DealCustomFieldData422ErrorUpdateACustomDealFieldValueDict(TypedDict):
    errors: NotRequired[list[ErrorWithDetailWithoutStatusDict]]
