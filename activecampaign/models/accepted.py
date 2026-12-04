from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_accepted import SchemaAccepted, SchemaAcceptedDict


class Accepted(SdkBaseModel):
    schema_value: Optional[SchemaAccepted] = Field(default=UNSET, alias="schema")


class AcceptedDict(TypedDict):
    schema_value: NotRequired[SchemaAcceptedDict]
