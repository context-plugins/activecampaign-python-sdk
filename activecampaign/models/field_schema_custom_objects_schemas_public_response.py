from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .labels import Labels, LabelsDict


class FieldSchemaCustomObjectsSchemasPublicResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    labels: Optional[Labels] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class FieldSchemaCustomObjectsSchemasPublicResponseDict(TypedDict):
    id: NotRequired[str]
    labels: NotRequired[LabelsDict]
    type_: NotRequired[str]
