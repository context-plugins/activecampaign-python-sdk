from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelationshipsRecordCustomObjectsRecordsRequest(SdkBaseModel):
    primary_contact: Optional[list[int]] = Field(default=UNSET, alias="primary-contact")
    """List of Contact integers"""


class RelationshipsRecordCustomObjectsRecordsRequestDict(TypedDict):
    primary_contact: NotRequired[list[int]]
