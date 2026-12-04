from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactTags404ErrorRemoveAContactsTag(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactTags404ErrorRemoveAContactsTagDict(TypedDict):
    message: NotRequired[str]
