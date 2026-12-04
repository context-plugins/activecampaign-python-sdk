from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomObjectsRecords404ErrorListRecordsCreatedFromASchema(SdkBaseModel):
    message: Optional[str] = UNSET


class CustomObjectsRecords404ErrorListRecordsCreatedFromASchemaDict(TypedDict):
    message: NotRequired[str]
