from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageStatusEnum(str, Enum):
    """* ``new`` - New
    * ``retry`` - Retry
    * ``accepted`` - Accepted
    * ``sending`` - Sending
    * ``sent`` - Sent
    * ``receiving`` - Receiving
    * ``received`` - Received
    * ``delivered`` - Delivered
    * ``undelivered`` - Undelivered
    * ``failed`` - Failed
    * ``read`` - Read
    * ``deleted`` - Deleted"""

    NEW = "new"
    RETRY = "retry"
    ACCEPTED = "accepted"
    SENDING = "sending"
    SENT = "sent"
    RECEIVING = "receiving"
    RECEIVED = "received"
    DELIVERED = "delivered"
    UNDELIVERED = "undelivered"
    FAILED = "failed"
    READ = "read"
    DELETED = "deleted"

    __str__ = str.__str__


MessageStatusEnumOrStr: TypeAlias = Annotated[MessageStatusEnum | str, open_enum_validator(MessageStatusEnum)]
