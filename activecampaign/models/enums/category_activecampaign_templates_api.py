from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryActivecampaignTemplatesApi(str, Enum):
    ACCOUNT_UPDATE = "ACCOUNT_UPDATE"
    ALERT_UPDATE = "ALERT_UPDATE"
    APPOINTMENT_UPDATE = "APPOINTMENT_UPDATE"
    AUTHENTICATION = "AUTHENTICATION"
    AUTO_REPLY = "AUTO_REPLY"
    ISSUE_RESOLUTION = "ISSUE_RESOLUTION"
    MARKETING = "MARKETING"
    OTP = "OTP"
    PAYMENT_UPDATE = "PAYMENT_UPDATE"
    PERSONAL_FINANCE_UPDATE = "PERSONAL_FINANCE_UPDATE"
    RESERVATION_UPDATE = "RESERVATION_UPDATE"
    SHIPPING_UPDATE = "SHIPPING_UPDATE"
    TICKET_UPDATE = "TICKET_UPDATE"
    TRANSACTIONAL = "TRANSACTIONAL"
    TRANSPORTATION_UPDATE = "TRANSPORTATION_UPDATE"
    UTILITY = "UTILITY"

    __str__ = str.__str__


CategoryActivecampaignTemplatesApiOrStr: TypeAlias = Annotated[
    CategoryActivecampaignTemplatesApi | str, open_enum_validator(CategoryActivecampaignTemplatesApi)
]
