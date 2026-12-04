from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelationshipsRecord(SdkBaseModel):
    primary_contact: Optional[list[str]] = Field(default=UNSET, alias="primary-contact")


class RelationshipsRecordDict(TypedDict):
    primary_contact: NotRequired[list[str]]
