from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavedResponseSavedResponsesRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Title of the saved response being updated"""

    subject: Optional[str] = UNSET
    """Subject of the saved response being updated"""

    body: Optional[str] = UNSET
    """Body of the saved response being updated"""


class SavedResponseSavedResponsesRequestDict(TypedDict):
    title: NotRequired[str]
    subject: NotRequired[str]
    body: NotRequired[str]
