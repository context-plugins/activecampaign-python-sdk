from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_detail import ErrorWithDetail, ErrorWithDetailDict


class MissingDealIdsParameter(SdkBaseModel):
    errors: Optional[list[ErrorWithDetail]] = UNSET


class MissingDealIdsParameterDict(TypedDict):
    errors: NotRequired[list[ErrorWithDetailDict]]
