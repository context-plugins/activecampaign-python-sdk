from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NoteNotesRequestUpdateANote(SdkBaseModel):
    note: str
    reltype: str
    """Possible Values: Activity, Deal, DealTask, Subscriber, CustomerAccount"""

    relid: str


class NoteNotesRequestUpdateANoteDict(TypedDict):
    note: str
    reltype: str
    relid: str
