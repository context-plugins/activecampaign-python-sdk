from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Note(SdkBaseModel):
    note: str
    """Account note's content"""


class NoteDict(TypedDict):
    note: str
