from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .callback import Callback, CallbackDict
from .contact import Contact, ContactDict


class ImportBulkImportRequest(SdkBaseModel):
    contacts: list[Contact]
    """An array of objects containing information about a single contact. Up to 250 contacts may be included in a single
    request. The suggested minimum number of contacts is 10. If less than that, then contact/sync api request should be
    used."""

    callback: Optional[Callback] = UNSET
    """Callback function to notify users when an import is complete."""


class ImportBulkImportRequestDict(TypedDict):
    contacts: list[ContactDict]
    callback: NotRequired[CallbackDict]
