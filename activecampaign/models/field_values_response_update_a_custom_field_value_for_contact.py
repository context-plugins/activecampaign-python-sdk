from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_field_values_response import ContactFieldValuesResponse, ContactFieldValuesResponseDict
from .field_value_with_cdate import FieldValueWithCdate, FieldValueWithCdateDict


class FieldValuesResponseUpdateACustomFieldValueForContact(SdkBaseModel):
    contacts: Optional[list[ContactFieldValuesResponse]] = UNSET
    field_value: Optional[FieldValueWithCdate] = Field(default=UNSET, alias="fieldValue")


class FieldValuesResponseUpdateACustomFieldValueForContactDict(TypedDict):
    contacts: NotRequired[list[ContactFieldValuesResponseDict]]
    field_value: NotRequired[FieldValueWithCdateDict]
