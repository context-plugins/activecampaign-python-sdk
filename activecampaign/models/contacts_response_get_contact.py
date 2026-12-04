from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_automation import ContactAutomation, ContactAutomationDict
from .contact_contacts_response_get_contact import (
    ContactContactsResponseGetContact,
    ContactContactsResponseGetContactDict,
)
from .contact_list import ContactList, ContactListDict
from .deal import Deal, DealDict
from .field_value_contacts_response import FieldValueContactsResponse, FieldValueContactsResponseDict
from .geo_address import GeoAddress, GeoAddressDict
from .geo_ip import GeoIp, GeoIpDict


class ContactsResponseGetContact(SdkBaseModel):
    contact_automations: Optional[list[ContactAutomation]] = Field(default=UNSET, alias="contactAutomations")
    contact_lists: Optional[list[ContactList]] = Field(default=UNSET, alias="contactLists")
    deals: Optional[list[Deal]] = UNSET
    field_values: Optional[list[FieldValueContactsResponse]] = Field(default=UNSET, alias="fieldValues")
    geo_addresses: Optional[list[GeoAddress]] = Field(default=UNSET, alias="geoAddresses")
    geo_ips: Optional[list[GeoIp]] = Field(default=UNSET, alias="geoIps")
    contact: Optional[ContactContactsResponseGetContact] = UNSET


class ContactsResponseGetContactDict(TypedDict):
    contact_automations: NotRequired[list[ContactAutomationDict]]
    contact_lists: NotRequired[list[ContactListDict]]
    deals: NotRequired[list[DealDict]]
    field_values: NotRequired[list[FieldValueContactsResponseDict]]
    geo_addresses: NotRequired[list[GeoAddressDict]]
    geo_ips: NotRequired[list[GeoIpDict]]
    contact: NotRequired[ContactContactsResponseGetContactDict]
