from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActiveCampaignSmsBroadcastBroadcastsApi(str, Enum):
    """Status of the broadcast. pending_review starts kicks off the broadcast to be sent"""

    DRAFT = "draft"
    PENDING_REVIEW = "pending_review"

    __str__ = str.__str__


StatusActiveCampaignSmsBroadcastBroadcastsApiOrStr: TypeAlias = Annotated[
    StatusActiveCampaignSmsBroadcastBroadcastsApi | str,
    open_enum_validator(StatusActiveCampaignSmsBroadcastBroadcastsApi),
]
