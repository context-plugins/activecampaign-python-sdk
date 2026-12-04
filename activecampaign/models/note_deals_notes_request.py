from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NoteDealsNotesRequest(SdkBaseModel):
    note: str
    """Deal note's content"""


class NoteDealsNotesRequestDict(TypedDict):
    note: str
