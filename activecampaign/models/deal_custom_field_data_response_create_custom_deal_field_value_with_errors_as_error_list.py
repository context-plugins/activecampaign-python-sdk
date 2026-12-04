from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_detail_without_status import ErrorWithDetailWithoutStatus, ErrorWithDetailWithoutStatusDict


class DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorList(SdkBaseModel):
    errors: Optional[list[ErrorWithDetailWithoutStatus]] = UNSET


class DealCustomFieldDataResponseCreateCustomDealFieldValueWithErrorsAsErrorListDict(TypedDict):
    errors: NotRequired[list[ErrorWithDetailWithoutStatusDict]]
