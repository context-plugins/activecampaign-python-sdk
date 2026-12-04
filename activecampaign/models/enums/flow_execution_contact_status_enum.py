from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowExecutionContactStatusEnum(str, Enum):
    """* ``READY`` - Ready
    * ``RUNNING`` - Running
    * ``COMPLETED`` - Completed
    * ``CANCELED`` - Canceled
    * ``EXPIRED`` - Expired
    * ``FAILED`` - Failed"""

    READY = "READY"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    CANCELED = "CANCELED"
    EXPIRED = "EXPIRED"
    FAILED = "FAILED"

    __str__ = str.__str__


FlowExecutionContactStatusEnumOrStr: TypeAlias = Annotated[
    FlowExecutionContactStatusEnum | str, open_enum_validator(FlowExecutionContactStatusEnum)
]
