from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_custom_objects_schemas_fields_response import (
    SchemaCustomObjectsSchemasFieldsResponse,
    SchemaCustomObjectsSchemasFieldsResponseDict,
)


class CustomObjectsSchemasFieldsResponse(SdkBaseModel):
    schema_value: Optional[SchemaCustomObjectsSchemasFieldsResponse] = Field(default=UNSET, alias="schema")


class CustomObjectsSchemasFieldsResponseDict(TypedDict):
    schema_value: NotRequired[SchemaCustomObjectsSchemasFieldsResponseDict]
