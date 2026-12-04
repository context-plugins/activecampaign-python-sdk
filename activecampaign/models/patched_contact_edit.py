from __future__ import annotations

from typing import Any
from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .contact_note import ContactNote, ContactNoteDict
from .contact_tag_whats_app_flows_api import ContactTagWhatsAppFlowsApi, ContactTagWhatsAppFlowsApiDict


class PatchedContactEdit(SdkBaseModel):
    phone: Optional[str] = UNSET
    first_name: OptionalNullable[str] = UNSET
    last_name: OptionalNullable[str] = UNSET
    email: OptionalNullable[EmailStr] = UNSET
    meta: Optional[Any] = UNSET
    external_url: OptionalNullable[str] = UNSET
    is_deleted: Optional[bool] = UNSET
    id: Optional[UUID] = UNSET
    source: str = "website"
    notes: Optional[list[ContactNote]] = UNSET
    created_on: Optional[RFC3339DateTime] = UNSET
    tags: Optional[list[ContactTagWhatsAppFlowsApi]] = UNSET
    external_id: OptionalNullable[str] = UNSET
    native_id: OptionalNullable[str] = UNSET
    default_assignees: Optional[list[int]] = UNSET
    contact_import: OptionalNullable[UUID] = UNSET
    default_channel: OptionalNullable[int] = UNSET
    wa_id: OptionalNullable[str] = UNSET
    overwrite_tags: bool = False
    """If true, the ``tags`` will be overwritten with the new value. If false, the new value will be merged with the
    existing value. Default is false."""

    overwrite_default_assignees: bool = False
    """If true, the ``default_assignees`` will be overwritten with the new value. If false, the new value will be merged
    with the existing value. Default is false."""

    overwrite_meta: bool = False
    """If true, the ``meta`` field will be overwritten with the new value. If false, the new value will be merged with
    the existing value. Default is false."""


class PatchedContactEditDict(TypedDict):
    phone: NotRequired[str]
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    email: NotRequired[EmailStr | None]
    meta: NotRequired[Any]
    external_url: NotRequired[str | None]
    is_deleted: NotRequired[bool]
    id: NotRequired[UUID]
    source: NotRequired[str]
    notes: NotRequired[list[ContactNoteDict]]
    created_on: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[ContactTagWhatsAppFlowsApiDict]]
    external_id: NotRequired[str | None]
    native_id: NotRequired[str | None]
    default_assignees: NotRequired[list[int]]
    contact_import: NotRequired[UUID | None]
    default_channel: NotRequired[int | None]
    wa_id: NotRequired[str | None]
    overwrite_tags: NotRequired[bool]
    overwrite_default_assignees: NotRequired[bool]
    overwrite_meta: NotRequired[bool]
