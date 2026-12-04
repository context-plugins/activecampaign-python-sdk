from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FiltersStatus(str, Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    SENT = "sent"
    PENDING_REVIEW = "pending_review"
    SENDING = "sending"

    __str__ = str.__str__


FiltersStatusOrStr: TypeAlias = Annotated[FiltersStatus | str, open_enum_validator(FiltersStatus)]
