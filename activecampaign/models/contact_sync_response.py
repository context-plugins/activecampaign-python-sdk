from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contact_sync_response import ContactContactSyncResponse, ContactContactSyncResponseDict
from .field_value_contact_sync_response import FieldValueContactSyncResponse, FieldValueContactSyncResponseDict


class ContactSyncResponse(SdkBaseModel):
    field_values: Optional[list[FieldValueContactSyncResponse]] = Field(default=UNSET, alias="fieldValues")
    contact: Optional[ContactContactSyncResponse] = UNSET


class ContactSyncResponseDict(TypedDict):
    field_values: NotRequired[list[FieldValueContactSyncResponseDict]]
    contact: NotRequired[ContactContactSyncResponseDict]
