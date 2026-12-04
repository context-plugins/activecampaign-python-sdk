from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelTypeEnum(str, Enum):
    """* ``WHATSAPP`` - Whatsapp
    * ``EMAIL`` - Email
    * ``INSTAGRAM`` - Instagram
    * ``FB_MESSENGER`` - Fb Messenger
    * ``TELEGRAM`` - Telegram
    * ``SMS`` - Sms
    * ``VOICE`` - Voice"""

    WHATSAPP = "WHATSAPP"
    EMAIL = "EMAIL"
    INSTAGRAM = "INSTAGRAM"
    FB_MESSENGER = "FB_MESSENGER"
    TELEGRAM = "TELEGRAM"
    SMS = "SMS"
    VOICE = "VOICE"

    __str__ = str.__str__


ChannelTypeEnumOrStr: TypeAlias = Annotated[ChannelTypeEnum | str, open_enum_validator(ChannelTypeEnum)]
