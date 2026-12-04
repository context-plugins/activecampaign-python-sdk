from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_datum import ContactDatum, ContactDatumDict


class ContactsContactDataResponse(SdkBaseModel):
    contact_datum: Optional[ContactDatum] = Field(default=UNSET, alias="contactDatum")


class ContactsContactDataResponseDict(TypedDict):
    contact_datum: NotRequired[ContactDatumDict]
