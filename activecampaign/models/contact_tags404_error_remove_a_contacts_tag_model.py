from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactTags404ErrorRemoveAContactsTagModel(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactTags404ErrorRemoveAContactsTagModelDict(TypedDict):
    message: NotRequired[str]
