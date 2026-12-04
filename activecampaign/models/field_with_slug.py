from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .labels_variant_jltayb import LabelsVariantJltayb, LabelsVariantJltaybDict


class FieldWithSlug(SdkBaseModel):
    id: Optional[str] = UNSET
    slug: Optional[str] = UNSET
    labels: Optional[LabelsVariantJltayb] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    scale: Optional[int] = UNSET
    is_required: Optional[bool] = Field(default=UNSET, alias="isRequired")


class FieldWithSlugDict(TypedDict):
    id: NotRequired[str]
    slug: NotRequired[str]
    labels: NotRequired[LabelsVariantJltaybDict]
    type_: NotRequired[str]
    scale: NotRequired[int]
    is_required: NotRequired[bool]
