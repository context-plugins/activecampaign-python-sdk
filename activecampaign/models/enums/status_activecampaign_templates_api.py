from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActivecampaignTemplatesApi(str, Enum):
    APPROVED = "approved"
    DELETED = "deleted"
    DISABLED = "disabled"
    DRAFT = "draft"
    IN_APPEAL = "in_appeal"
    PENDING = "pending"
    PENDING_DELETION = "pending_deletion"
    REJECTED = "rejected"
    SUBMITTED = "submitted"

    __str__ = str.__str__


StatusActivecampaignTemplatesApiOrStr: TypeAlias = Annotated[
    StatusActivecampaignTemplatesApi | str, open_enum_validator(StatusActivecampaignTemplatesApi)
]
