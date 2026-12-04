from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contacts_response import ContactContactsResponse, ContactContactsResponseDict
from .field_value import FieldValue, FieldValueDict


class ContactsResponse(SdkBaseModel):
    field_values: Optional[list[FieldValue]] = Field(default=UNSET, alias="fieldValues")
    contact: Optional[ContactContactsResponse] = UNSET


class ContactsResponseDict(TypedDict):
    field_values: NotRequired[list[FieldValueDict]]
    contact: NotRequired[ContactContactsResponseDict]
