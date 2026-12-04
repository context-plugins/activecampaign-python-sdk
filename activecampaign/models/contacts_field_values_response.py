from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_value_contacts_field_values_response import (
    FieldValueContactsFieldValuesResponse,
    FieldValueContactsFieldValuesResponseDict,
)


class ContactsFieldValuesResponse(SdkBaseModel):
    field_values: Optional[list[FieldValueContactsFieldValuesResponse]] = Field(default=UNSET, alias="fieldValues")


class ContactsFieldValuesResponseDict(TypedDict):
    field_values: NotRequired[list[FieldValueContactsFieldValuesResponseDict]]
