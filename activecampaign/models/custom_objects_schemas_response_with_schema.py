from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema import Schema, SchemaDict


class CustomObjectsSchemasResponseWithSchema(SdkBaseModel):
    schema_value: Optional[Schema] = Field(default=UNSET, alias="schema")


class CustomObjectsSchemasResponseWithSchemaDict(TypedDict):
    schema_value: NotRequired[SchemaDict]
