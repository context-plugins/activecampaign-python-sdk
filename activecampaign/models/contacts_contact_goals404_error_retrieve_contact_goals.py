from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsContactGoals404ErrorRetrieveContactGoals(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsContactGoals404ErrorRetrieveContactGoalsDict(TypedDict):
    message: NotRequired[str]
