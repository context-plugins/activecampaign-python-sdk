from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.message_source_enum import MessageSourceEnumOrStr
from .enums.message_status_enum import MessageStatusEnumOrStr
from .enums.message_type_enum import MessageTypeEnumOrStr
from .simple_user import SimpleUser, SimpleUserDict


class WhatsAppMessageSimple(SdkBaseModel):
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
    whatsapp_template: UUID | None
    content_type: str | None
    content_url: OptionalNullable[str] = UNSET
    msg_type: Optional[MessageTypeEnumOrStr] = UNSET
    """* ``audio`` - Audio
    * ``voice`` - Voice
    * ``button`` - Button
    * ``document`` - Document
    * ``text`` - Text
    * ``image`` - Image
    * ``interactive`` - Interactive
    * ``order`` - Order
    * ``sticker`` - Sticker
    * ``system`` - System
    * ``unknown`` - Unknown
    * ``video`` - Video
    * ``unsupported`` - Unsupported
    * ``location`` - Location
    * ``contacts`` - Contacts
    * ``template`` - Template
    * ``reaction`` - Reaction
    * ``ephemeral`` - Ephemeral
    * ``request_welcome`` - Request Welcome"""

    failed_attempts: int
    source: MessageSourceEnumOrStr


class WhatsAppMessageSimpleDict(TypedDict):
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
    whatsapp_template: UUID | None
    content_type: str | None
    content_url: NotRequired[str | None]
    msg_type: NotRequired[MessageTypeEnumOrStr]
    failed_attempts: int
    source: MessageSourceEnumOrStr
