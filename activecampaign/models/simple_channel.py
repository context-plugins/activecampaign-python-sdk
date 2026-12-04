from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.channel_provider_enum import ChannelProviderEnumOrStr
from .enums.channel_status_enum import ChannelStatusEnumOrStr
from .enums.channel_type_enum import ChannelTypeEnumOrStr


class SimpleChannel(SdkBaseModel):
    id: int
    channel_type: Optional[ChannelTypeEnumOrStr] = UNSET
    """* ``WHATSAPP`` - Whatsapp
    * ``EMAIL`` - Email
    * ``INSTAGRAM`` - Instagram
    * ``FB_MESSENGER`` - Fb Messenger
    * ``TELEGRAM`` - Telegram
    * ``SMS`` - Sms
    * ``VOICE`` - Voice"""

    name: Optional[str] = UNSET
    channel_id: str
    status: Optional[ChannelStatusEnumOrStr] = UNSET
    """* ``NEW`` - New
    * ``ACTIVE`` - Active
    * ``INACTIVE`` - Inactive"""

    created_on: Optional[RFC3339DateTime] = UNSET
    channel_provider: Optional[ChannelProviderEnumOrStr] = UNSET
    """* ``META_CLOUD_API`` - Meta Cloud Api
    * ``TECH_PROVIDER_CLOUD_API`` - Tech Provider Cloud Api
    * ``D360_CLOUD_API`` - D360 Cloud Api
    * ``360DIALOG`` - Dialog360"""

    is_sandbox: Optional[bool] = UNSET


class SimpleChannelDict(TypedDict):
    id: int
    channel_type: NotRequired[ChannelTypeEnumOrStr]
    name: NotRequired[str]
    channel_id: str
    status: NotRequired[ChannelStatusEnumOrStr]
    created_on: NotRequired[RFC3339DateTime]
    channel_provider: NotRequired[ChannelProviderEnumOrStr]
    is_sandbox: NotRequired[bool]
