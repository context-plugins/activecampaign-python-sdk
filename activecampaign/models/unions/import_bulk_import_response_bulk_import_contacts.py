from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..contact_create_fail import ContactCreateFail, ContactCreateFailDict
from ..other_error import OtherError, OtherErrorDict

ImportBulkImportResponseBulkImportContacts: TypeAlias = Annotated[
    ContactCreateFail | OtherError | Unknown, Field(union_mode="left_to_right")
]

ImportBulkImportResponseBulkImportContactsDict: TypeAlias = ContactCreateFailDict | OtherErrorDict
