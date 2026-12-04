from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .labels import Labels, LabelsDict


class FieldSchema(SdkBaseModel):
    id: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    description: Optional[str] = UNSET
    is_required: bool = Field(default=True, alias="isRequired")
    origin: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class FieldSchemaDict(TypedDict):
    id: NotRequired[str]
    labels: NotRequired[LabelsDict]
    description: NotRequired[str]
    is_required: NotRequired[bool]
    origin: NotRequired[str]
    type_: NotRequired[str]
