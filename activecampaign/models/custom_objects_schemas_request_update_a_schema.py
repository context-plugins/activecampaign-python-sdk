from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_custom_objects_schemas_request_update_a_schema import (
    SchemaCustomObjectsSchemasRequestUpdateASchema,
    SchemaCustomObjectsSchemasRequestUpdateASchemaDict,
)


class CustomObjectsSchemasRequestUpdateASchema(SdkBaseModel):
    schema_value: Optional[SchemaCustomObjectsSchemasRequestUpdateASchema] = Field(default=UNSET, alias="schema")


class CustomObjectsSchemasRequestUpdateASchemaDict(TypedDict):
    schema_value: NotRequired[SchemaCustomObjectsSchemasRequestUpdateASchemaDict]
