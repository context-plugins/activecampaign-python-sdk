from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error import Error, ErrorDict


class Accounts422Error(SdkBaseModel):
    errors: Optional[list[Error]] = UNSET


class Accounts422ErrorDict(TypedDict):
    errors: NotRequired[list[ErrorDict]]
