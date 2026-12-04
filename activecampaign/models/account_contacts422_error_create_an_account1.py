from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error import Error, ErrorDict


class AccountContacts422ErrorCreateAnAccount1(SdkBaseModel):
    errors: Optional[list[Error]] = UNSET


class AccountContacts422ErrorCreateAnAccount1Dict(TypedDict):
    errors: NotRequired[list[ErrorDict]]
