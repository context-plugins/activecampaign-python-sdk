from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error import Error, ErrorDict


class AccountContactsResponseCreateAnAccount1(SdkBaseModel):
    errors: Optional[list[Error]] = UNSET


class AccountContactsResponseCreateAnAccount1Dict(TypedDict):
    errors: NotRequired[list[ErrorDict]]
