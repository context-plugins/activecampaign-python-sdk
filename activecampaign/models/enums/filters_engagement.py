from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FiltersEngagement(str, Enum):
    CLICKS = "clicks"
    REPLIES = "replies"
    OPT_OUTS = "optOuts"

    __str__ = str.__str__


FiltersEngagementOrStr: TypeAlias = Annotated[FiltersEngagement | str, open_enum_validator(FiltersEngagement)]
