from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportInfo400ErrorBulkImportStatusInfo(SdkBaseModel):
    success: int = 0
    message: Optional[str] = UNSET


class ImportInfo400ErrorBulkImportStatusInfoDict(TypedDict):
    success: NotRequired[int]
    message: NotRequired[str]
