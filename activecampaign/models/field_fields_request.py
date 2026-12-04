from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldFieldsRequest(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Possible Values: dropdown, hidden, checkbox, date, datetime, text, textarea, NULL, listbox, radio"""

    title: Optional[str] = UNSET
    """Title of the field being updated"""

    descript: Optional[str] = UNSET
    """Description of field being updated"""

    perstag: Optional[str] = UNSET
    """The perstag that represents the field being created"""

    defval: Optional[str] = UNSET
    """Default value of the field being created"""

    show_in_list: Optional[bool] = UNSET
    """Show this field in the contact list view (No longer Used)"""

    visible: Optional[bool] = UNSET
    """Setting to show/hide field"""

    service: Optional[str] = UNSET
    """Possible Vales: nimble, contactually, mindbody, salesforce, highrise, google_spreadsheets, pipedrive, onepage,
    google_contacts, freshbooks, shopify, zendesk, etsy, NULL, bigcommerce, capsule, bigcommerce_oauth, sugarcrm,
    zohocrm, batchbook"""

    ordernum: Optional[str] = UNSET
    """Order of appearance in ‘My Fields’ tab."""


class FieldFieldsRequestDict(TypedDict):
    type_: NotRequired[str]
    title: NotRequired[str]
    descript: NotRequired[str]
    perstag: NotRequired[str]
    defval: NotRequired[str]
    show_in_list: NotRequired[bool]
    visible: NotRequired[bool]
    service: NotRequired[str]
    ordernum: NotRequired[str]
