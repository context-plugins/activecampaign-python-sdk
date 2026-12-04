from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .contact_message import ContactMessage, ContactMessageDict
from .enums.message_source_enum import MessageSourceEnumOrStr
from .enums.message_status_enum import MessageStatusEnumOrStr
from .enums.message_type_enum import MessageTypeEnumOrStr
from .location_message import LocationMessage, LocationMessageDict
from .simple_user import SimpleUser, SimpleUserDict
from .whats_app_message_without_context import WhatsAppMessageWithoutContext, WhatsAppMessageWithoutContextDict
from .whats_app_template_simple_read import WhatsAppTemplateSimpleRead, WhatsAppTemplateSimpleReadDict


class WhatsAppMessage(SdkBaseModel):
    id: str
    to_number: str
    from_number: str
    body: OptionalNullable[str] = UNSET
    direction: str
    timestamp: RFC3339DateTime
    contact: str
    status: MessageStatusEnumOrStr
    queued_on: RFC3339DateTime | None
    accepted_on: RFC3339DateTime | None
    sent_on: RFC3339DateTime | None
    delivered_on: RFC3339DateTime | None
    read_on: RFC3339DateTime | None
    failed_on: RFC3339DateTime | None
    provider_id: str | None
    provider_error_code: str | None
    provider_error_message: str | None
    sent_by: SimpleUser
    is_deleted: bool
    content: Any
    whatsapp_template: WhatsAppTemplateSimpleRead
    content_type: str | None
    content_url: str | None
    msg_type: MessageTypeEnumOrStr
    location: LocationMessage
    failed_attempts: int
    contacts: list[ContactMessage]
    source: MessageSourceEnumOrStr
    context_message: WhatsAppMessageWithoutContext


class WhatsAppMessageDict(TypedDict):
    id: str
    to_number: str
    from_number: str
    body: NotRequired[str | None]
    direction: str
    timestamp: RFC3339DateTime
    contact: str
    status: MessageStatusEnumOrStr
    queued_on: RFC3339DateTime | None
    accepted_on: RFC3339DateTime | None
    sent_on: RFC3339DateTime | None
    delivered_on: RFC3339DateTime | None
    read_on: RFC3339DateTime | None
    failed_on: RFC3339DateTime | None
    provider_id: str | None
    provider_error_code: str | None
    provider_error_message: str | None
    sent_by: SimpleUserDict
    is_deleted: bool
    content: Any
    whatsapp_template: WhatsAppTemplateSimpleReadDict
    content_type: str | None
    content_url: str | None
    msg_type: MessageTypeEnumOrStr
    location: LocationMessageDict
    failed_attempts: int
    contacts: list[ContactMessageDict]
    source: MessageSourceEnumOrStr
    context_message: WhatsAppMessageWithoutContextDict
