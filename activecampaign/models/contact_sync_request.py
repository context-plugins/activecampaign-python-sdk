from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contact_sync_request import ContactContactSyncRequest, ContactContactSyncRequestDict


class ContactSyncRequest(SdkBaseModel):
    contact: Optional[ContactContactSyncRequest] = UNSET


class ContactSyncRequestDict(TypedDict):
    contact: NotRequired[ContactContactSyncRequestDict]
