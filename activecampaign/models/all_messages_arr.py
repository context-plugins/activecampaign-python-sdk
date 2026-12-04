from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AllMessagesArr(SdkBaseModel):
    percentage: Optional[str] = UNSET
    percentage300: Optional[str] = UNSET
    ed_version: Optional[str] = UNSET
    subject: Optional[str] = UNSET
    fromname: Optional[str] = UNSET
    fromemail: Optional[str] = UNSET
    reply2: Optional[str] = UNSET
    preheader_text: Optional[str] = UNSET
    id: Optional[str] = UNSET


class AllMessagesArrDict(TypedDict):
    percentage: NotRequired[str]
    percentage300: NotRequired[str]
    ed_version: NotRequired[str]
    subject: NotRequired[str]
    fromname: NotRequired[str]
    fromemail: NotRequired[str]
    reply2: NotRequired[str]
    preheader_text: NotRequired[str]
    id: NotRequired[str]
