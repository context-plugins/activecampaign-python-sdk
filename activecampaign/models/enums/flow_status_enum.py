from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowStatusEnum(str, Enum):
    """* ``DRAFT`` - Draft
    * ``PUBLISHED`` - Published"""

    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"

    __str__ = str.__str__


FlowStatusEnumOrStr: TypeAlias = Annotated[FlowStatusEnum | str, open_enum_validator(FlowStatusEnum)]
