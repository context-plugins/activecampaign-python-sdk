from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_custom_objects_schemas_child_response import (
    SchemaCustomObjectsSchemasChildResponse,
    SchemaCustomObjectsSchemasChildResponseDict,
)


class CustomObjectsSchemasChildResponse(SdkBaseModel):
    schema_value: Optional[SchemaCustomObjectsSchemasChildResponse] = Field(default=UNSET, alias="schema")


class CustomObjectsSchemasChildResponseDict(TypedDict):
    schema_value: NotRequired[SchemaCustomObjectsSchemasChildResponseDict]
