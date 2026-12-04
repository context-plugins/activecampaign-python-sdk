from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .conversation_read_simple import ConversationReadSimple, ConversationReadSimpleDict


class PaginatedConversationReadSimpleList(SdkBaseModel):
    count: int
    next: OptionalNullable[str] = UNSET
    previous: OptionalNullable[str] = UNSET
    results: list[ConversationReadSimple]


class PaginatedConversationReadSimpleListDict(TypedDict):
    count: int
    next: NotRequired[str | None]
    previous: NotRequired[str | None]
    results: list[ConversationReadSimpleDict]
