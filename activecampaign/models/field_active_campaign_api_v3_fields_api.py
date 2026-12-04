from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldActiveCampaignApiV3FieldsApi(SdkBaseModel):
    title: str
    """Title of the field being created"""

    type_: str = Field(alias="type")
    """Possible Values: dropdown, hidden, checkbox, date, text, datetime, textarea, NULL, listbox, radio"""

    descript: Optional[str] = UNSET
    """Description of field being created"""

    perstag: Optional[str] = UNSET
    """The perstag that represents the field being created"""

    defval: Optional[str] = UNSET
    """Default value of the field being created"""

    show_in_list: Optional[bool] = UNSET
    """Show this field in the contact list view (Deprecated - no longer used)"""

    rows: Optional[int] = UNSET
    """Num of rows for a textarea (Deprecated - no longer used)"""

    cols: Optional[int] = UNSET
    """Num of columns for a textarea (Deprecated - no longer used)"""

    visible: Optional[bool] = UNSET
    """Show or hide this field when using the Form Builder"""

    service: Optional[str] = UNSET
    """Possible Vales: nimble, contactually, mindbody, salesforce, highrise, google_spreadsheets, pipedrive, onepage,
    google_contacts, freshbooks, shopify, zendesk, etsy, NULL, bigcommerce, capsule, bigcommerce_oauth, sugarcrm,
    zohocrm, batchbook"""

    ordernum: Optional[int] = UNSET
    """Order of appearance in ‘My Fields’ tab."""


class FieldActiveCampaignApiV3FieldsApiDict(TypedDict):
    title: str
    type_: str
    descript: NotRequired[str]
    perstag: NotRequired[str]
    defval: NotRequired[str]
    show_in_list: NotRequired[bool]
    rows: NotRequired[int]
    cols: NotRequired[int]
    visible: NotRequired[bool]
    service: NotRequired[str]
    ordernum: NotRequired[int]
