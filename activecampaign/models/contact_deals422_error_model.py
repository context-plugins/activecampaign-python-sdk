from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error import Error, ErrorDict


class ContactDeals422ErrorModel(SdkBaseModel):
    errors: Optional[list[Error]] = UNSET


class ContactDeals422ErrorModelDict(TypedDict):
    errors: NotRequired[list[ErrorDict]]
