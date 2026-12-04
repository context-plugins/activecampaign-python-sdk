from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_custom_objects_schemas_public_response import (
    SchemaCustomObjectsSchemasPublicResponse,
    SchemaCustomObjectsSchemasPublicResponseDict,
)


class CustomObjectsSchemasPublicResponse(SdkBaseModel):
    schema_value: Optional[SchemaCustomObjectsSchemasPublicResponse] = Field(default=UNSET, alias="schema")


class CustomObjectsSchemasPublicResponseDict(TypedDict):
    schema_value: NotRequired[SchemaCustomObjectsSchemasPublicResponseDict]
