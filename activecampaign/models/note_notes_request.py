from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NoteNotesRequest(SdkBaseModel):
    note: str
    reltype: str
    """Possible Values: Activity, Deal, DealTask, Subscriber, CustomerAccount"""

    relid: int


class NoteNotesRequestDict(TypedDict):
    note: str
    reltype: str
    relid: int
