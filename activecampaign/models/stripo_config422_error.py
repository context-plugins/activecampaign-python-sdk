from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_stripo_config422_error import ErrorStripoConfig422Error, ErrorStripoConfig422ErrorDict


class StripoConfig422Error(SdkBaseModel):
    errors: Optional[list[ErrorStripoConfig422Error]] = UNSET


class StripoConfig422ErrorDict(TypedDict):
    errors: NotRequired[list[ErrorStripoConfig422ErrorDict]]
