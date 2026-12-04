from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsScoreValues404ErrorRetrieveAContactsScoreValue(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsScoreValues404ErrorRetrieveAContactsScoreValueDict(TypedDict):
    message: NotRequired[str]
