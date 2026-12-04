from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_status import ErrorWithStatus, ErrorWithStatusDict


class CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId(SdkBaseModel):
    errors: Optional[list[ErrorWithStatus]] = UNSET


class CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalIdDict(TypedDict):
    errors: NotRequired[list[ErrorWithStatusDict]]
