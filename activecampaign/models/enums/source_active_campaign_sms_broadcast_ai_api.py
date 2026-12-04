from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceActiveCampaignSmsBroadcastAiApi(str, Enum):
    AI_INDEX = "ai_index"
    SMS_INDEX = "sms_index"
    AI_BUILDER = "ai_builder"

    __str__ = str.__str__


SourceActiveCampaignSmsBroadcastAiApiOrStr: TypeAlias = Annotated[
    SourceActiveCampaignSmsBroadcastAiApi | str, open_enum_validator(SourceActiveCampaignSmsBroadcastAiApi)
]
