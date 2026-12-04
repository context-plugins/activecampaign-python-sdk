from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowExecutionStepReadDetailStatusEnum(str, Enum):
    """* ``WAITING_TO_START`` - Waiting To Start
    * ``NOT_EXECUTED`` - Not Executed
    * ``RUNNING`` - Running
    * ``COMPLETED`` - Completed
    * ``CANCELED`` - Canceled
    * ``FAILED`` - Failed
    * ``EXPIRED`` - Expired"""

    WAITING_TO_START = "WAITING_TO_START"
    NOT_EXECUTED = "NOT_EXECUTED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    CANCELED = "CANCELED"
    FAILED = "FAILED"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


FlowExecutionStepReadDetailStatusEnumOrStr: TypeAlias = Annotated[
    FlowExecutionStepReadDetailStatusEnum | str, open_enum_validator(FlowExecutionStepReadDetailStatusEnum)
]
