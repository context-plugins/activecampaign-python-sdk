from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_custom_objects_schemas_response import (
    SchemaCustomObjectsSchemasResponse,
    SchemaCustomObjectsSchemasResponseDict,
)


class CustomObjectsSchemasResponseUpdateASchema(SdkBaseModel):
    schema_value: Optional[SchemaCustomObjectsSchemasResponse] = Field(default=UNSET, alias="schema")


class CustomObjectsSchemasResponseUpdateASchemaDict(TypedDict):
    schema_value: NotRequired[SchemaCustomObjectsSchemasResponseDict]
