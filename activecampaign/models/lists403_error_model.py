from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_contact_tags404_error import ErrorContactTags404Error, ErrorContactTags404ErrorDict


class Lists403ErrorModel(SdkBaseModel):
    errors: Optional[list[ErrorContactTags404Error]] = UNSET


class Lists403ErrorModelDict(TypedDict):
    errors: NotRequired[list[ErrorContactTags404ErrorDict]]
