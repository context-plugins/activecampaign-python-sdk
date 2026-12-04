from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageTypeEnum(str, Enum):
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

    AUDIO = "audio"
    VOICE = "voice"
    BUTTON = "button"
    DOCUMENT = "document"
    TEXT = "text"
    IMAGE = "image"
    INTERACTIVE = "interactive"
    ORDER = "order"
    STICKER = "sticker"
    SYSTEM = "system"
    UNKNOWN = "unknown"
    VIDEO = "video"
    UNSUPPORTED = "unsupported"
    LOCATION = "location"
    CONTACTS = "contacts"
    TEMPLATE = "template"
    REACTION = "reaction"
    EPHEMERAL = "ephemeral"
    REQUEST_WELCOME = "request_welcome"

    __str__ = str.__str__


MessageTypeEnumOrStr: TypeAlias = Annotated[MessageTypeEnum | str, open_enum_validator(MessageTypeEnum)]
