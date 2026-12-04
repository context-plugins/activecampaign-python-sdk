from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_stripo_config422_error import ErrorStripoConfig422Error, ErrorStripoConfig422ErrorDict


class StripoConfig422ErrorStripoConfig(SdkBaseModel):
    errors: Optional[list[ErrorStripoConfig422Error]] = UNSET


class StripoConfig422ErrorStripoConfigDict(TypedDict):
    errors: NotRequired[list[ErrorStripoConfig422ErrorDict]]
