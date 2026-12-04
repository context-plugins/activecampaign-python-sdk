from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_rel_field_rels_request import FieldRelFieldRelsRequest, FieldRelFieldRelsRequestDict


class FieldRelsRequest(SdkBaseModel):
    field_rel: Optional[FieldRelFieldRelsRequest] = Field(default=UNSET, alias="fieldRel")


class FieldRelsRequestDict(TypedDict):
    field_rel: NotRequired[FieldRelFieldRelsRequestDict]
