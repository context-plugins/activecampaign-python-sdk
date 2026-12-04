from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryEnum(str, Enum):
    """* ``ACCOUNT_UPDATE`` - Account Update
    * ``PAYMENT_UPDATE`` - Payment Update
    * ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update
    * ``SHIPPING_UPDATE`` - Shipping Update
    * ``RESERVATION_UPDATE`` - Reservation Update
    * ``ISSUE_RESOLUTION`` - Issue Resolution
    * ``APPOINTMENT_UPDATE`` - Appointment Update
    * ``TRANSPORTATION_UPDATE`` - Transportation Update
    * ``TICKET_UPDATE`` - Ticket Update
    * ``ALERT_UPDATE`` - Alert Update
    * ``AUTO_REPLY`` - Auto Reply
    * ``TRANSACTIONAL`` - Transactional
    * ``MARKETING`` - Marketing
    * ``OTP`` - Otp
    * ``AUTHENTICATION`` - Authentication
    * ``UTILITY`` - Utility"""

    ACCOUNT_UPDATE = "ACCOUNT_UPDATE"
    PAYMENT_UPDATE = "PAYMENT_UPDATE"
    PERSONAL_FINANCE_UPDATE = "PERSONAL_FINANCE_UPDATE"
    SHIPPING_UPDATE = "SHIPPING_UPDATE"
    RESERVATION_UPDATE = "RESERVATION_UPDATE"
    ISSUE_RESOLUTION = "ISSUE_RESOLUTION"
    APPOINTMENT_UPDATE = "APPOINTMENT_UPDATE"
    TRANSPORTATION_UPDATE = "TRANSPORTATION_UPDATE"
    TICKET_UPDATE = "TICKET_UPDATE"
    ALERT_UPDATE = "ALERT_UPDATE"
    AUTO_REPLY = "AUTO_REPLY"
    TRANSACTIONAL = "TRANSACTIONAL"
    MARKETING = "MARKETING"
    OTP = "OTP"
    AUTHENTICATION = "AUTHENTICATION"
    UTILITY = "UTILITY"

    __str__ = str.__str__


CategoryEnumOrStr: TypeAlias = Annotated[CategoryEnum | str, open_enum_validator(CategoryEnum)]
