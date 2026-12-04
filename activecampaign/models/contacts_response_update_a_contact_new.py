from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contacts_response_update_a_contact_new import (
    ContactContactsResponseUpdateAContactNew,
    ContactContactsResponseUpdateAContactNewDict,
)
from .field_value import FieldValue, FieldValueDict


class ContactsResponseUpdateAContactNew(SdkBaseModel):
    field_values: Optional[list[FieldValue]] = Field(default=UNSET, alias="fieldValues")
    contact: Optional[ContactContactsResponseUpdateAContactNew] = UNSET


class ContactsResponseUpdateAContactNewDict(TypedDict):
    field_values: NotRequired[list[FieldValueDict]]
    contact: NotRequired[ContactContactsResponseUpdateAContactNewDict]
