from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_contact_tags422_error import ErrorContactTags422Error, ErrorContactTags422ErrorDict


class ContactTags422Error(SdkBaseModel):
    errors: Optional[list[ErrorContactTags422Error]] = UNSET


class ContactTags422ErrorDict(TypedDict):
    errors: NotRequired[list[ErrorContactTags422ErrorDict]]
