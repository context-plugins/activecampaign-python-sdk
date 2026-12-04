from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowExecutionEditSourceEnum(str, Enum):
    """* ``HUBSPOT`` - Hubspot
    * ``API`` - Api
    * ``FRONTEND`` - Frontend"""

    HUBSPOT = "HUBSPOT"
    API = "API"
    FRONTEND = "FRONTEND"

    __str__ = str.__str__


FlowExecutionEditSourceEnumOrStr: TypeAlias = Annotated[
    FlowExecutionEditSourceEnum | str, open_enum_validator(FlowExecutionEditSourceEnum)
]
