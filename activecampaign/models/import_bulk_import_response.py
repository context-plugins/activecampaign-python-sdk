from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportBulkImportResponse(SdkBaseModel):
    success: int = Field(default=0, alias="Success")
    queued_contacts: int = 0
    batch_id: Optional[str] = Field(default=UNSET, alias="batchId")
    message: Optional[str] = UNSET


class ImportBulkImportResponseDict(TypedDict):
    success: NotRequired[int]
    queued_contacts: NotRequired[int]
    batch_id: NotRequired[str]
    message: NotRequired[str]
