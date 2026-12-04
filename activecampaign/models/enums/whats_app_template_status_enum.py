from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WhatsAppTemplateStatusEnum(str, Enum):
    """* ``draft`` - Draft
    * ``approved`` - Approved
    * ``in_appeal`` - In Appeal
    * ``pending`` - Pending
    * ``rejected`` - Rejected
    * ``pending_deletion`` - Pending Deletion
    * ``deleted`` - Deleted
    * ``disabled`` - Disabled
    * ``submitted`` - Submitted"""

    DRAFT = "draft"
    APPROVED = "approved"
    IN_APPEAL = "in_appeal"
    PENDING = "pending"
    REJECTED = "rejected"
    PENDING_DELETION = "pending_deletion"
    DELETED = "deleted"
    DISABLED = "disabled"
    SUBMITTED = "submitted"

    __str__ = str.__str__


WhatsAppTemplateStatusEnumOrStr: TypeAlias = Annotated[
    WhatsAppTemplateStatusEnum | str, open_enum_validator(WhatsAppTemplateStatusEnum)
]
