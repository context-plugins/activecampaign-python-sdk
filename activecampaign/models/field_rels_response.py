from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_rel_field_rels_response import FieldRelFieldRelsResponse, FieldRelFieldRelsResponseDict


class FieldRelsResponse(SdkBaseModel):
    field_rel: Optional[FieldRelFieldRelsResponse] = Field(default=UNSET, alias="fieldRel")


class FieldRelsResponseDict(TypedDict):
    field_rel: NotRequired[FieldRelFieldRelsResponseDict]
