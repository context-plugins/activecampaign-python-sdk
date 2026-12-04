from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .simple_user import SimpleUser, SimpleUserDict


class ContactNote(SdkBaseModel):
    id: int
    notes: str
    contact: UUID
    created_on: RFC3339DateTime
    created_by: Optional[SimpleUser] = UNSET


class ContactNoteDict(TypedDict):
    id: int
    notes: str
    contact: UUID
    created_on: RFC3339DateTime
    created_by: NotRequired[SimpleUserDict]
