from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowExecutionStatusEnum(str, Enum):
    """* ``PROCESSING`` - Processing
    * ``READY`` - Ready
    * ``AWAITING_CONFIRMATION`` - Awaiting Confirmation
    * ``CONFIRMED`` - Confirmed
    * ``STARTING`` - Starting
    * ``RUNNING`` - Running
    * ``COMPLETED`` - Completed
    * ``CANCELED`` - Canceled"""

    PROCESSING = "PROCESSING"
    READY = "READY"
    AWAITING_CONFIRMATION = "AWAITING_CONFIRMATION"
    CONFIRMED = "CONFIRMED"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


FlowExecutionStatusEnumOrStr: TypeAlias = Annotated[
    FlowExecutionStatusEnum | str, open_enum_validator(FlowExecutionStatusEnum)
]
