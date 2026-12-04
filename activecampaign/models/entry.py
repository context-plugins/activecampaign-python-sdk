from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Entry(SdkBaseModel):
    value: Optional[str] = UNSET
    label: Optional[str] = UNSET


class EntryDict(TypedDict):
    value: NotRequired[str]
    label: NotRequired[str]
