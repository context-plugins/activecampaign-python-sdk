from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_detail import FailureDetail, FailureDetailDict


class FailureDetailsResponse(SdkBaseModel):
    failures: Optional[list[FailureDetail]] = UNSET


class FailureDetailsResponseDict(TypedDict):
    failures: NotRequired[list[FailureDetailDict]]
