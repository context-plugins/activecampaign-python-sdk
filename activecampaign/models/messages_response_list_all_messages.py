from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_messages_response_list_all_messages import (
    MessageMessagesResponseListAllMessages,
    MessageMessagesResponseListAllMessagesDict,
)
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class MessagesResponseListAllMessages(SdkBaseModel):
    messages: Optional[list[MessageMessagesResponseListAllMessages]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class MessagesResponseListAllMessagesDict(TypedDict):
    messages: NotRequired[list[MessageMessagesResponseListAllMessagesDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]
