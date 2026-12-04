from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_status import ErrorWithStatus, ErrorWithStatusDict


class RecordsExternal400ErrorGetASingleRecordUsingExternalId(SdkBaseModel):
    errors: Optional[list[ErrorWithStatus]] = UNSET


class RecordsExternal400ErrorGetASingleRecordUsingExternalIdDict(TypedDict):
    errors: NotRequired[list[ErrorWithStatusDict]]
