from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_active_campaign_api_v3_bulk_import_api import (
    FieldActiveCampaignApiV3BulkImportApi,
    FieldActiveCampaignApiV3BulkImportApiDict,
)
from .subscribe import Subscribe, SubscribeDict
from .unsubscribe import Unsubscribe, UnsubscribeDict


class Contact(SdkBaseModel):
    email: str
    """The contact's email."""

    first_name: Optional[str] = UNSET
    """The contact's first name"""

    last_name: Optional[str] = UNSET
    """The contact's last name."""

    phone: Optional[str] = UNSET
    """The contact’s phone number."""

    customer_acct_name: Optional[str] = UNSET
    """The name of the contact’s account."""

    tags: Optional[list[str]] = UNSET
    """Each string in the array will be added as a single tag to the contact. New tags will be created if they do not
    already exist."""

    fields: Optional[list[FieldActiveCampaignApiV3BulkImportApi]] = UNSET
    """A list of custom fields to apply to the contact. Each field must contain two fields: Each contact may have up to
    N custom fields."""

    subscribe: Optional[list[Subscribe]] = UNSET
    """An array of lists to subscribe the contact to. Contacts may not be subscribed to lists which they have previously
    unsubscribed from. Each list object contains a single field."""

    unsubscribe: Optional[list[Unsubscribe]] = UNSET
    """An array of lists to unsubscribe the contact to. Each list object contains a single field."""


class ContactDict(TypedDict):
    email: str
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    phone: NotRequired[str]
    customer_acct_name: NotRequired[str]
    tags: NotRequired[list[str]]
    fields: NotRequired[list[FieldActiveCampaignApiV3BulkImportApiDict]]
    subscribe: NotRequired[list[SubscribeDict]]
    unsubscribe: NotRequired[list[UnsubscribeDict]]
