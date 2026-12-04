from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_custom_objects_schemas_public_request import (
    SchemaCustomObjectsSchemasPublicRequest,
    SchemaCustomObjectsSchemasPublicRequestDict,
)


class CustomObjectsSchemasPublicRequest(SdkBaseModel):
    schema_value: Optional[SchemaCustomObjectsSchemasPublicRequest] = Field(default=UNSET, alias="schema")


class CustomObjectsSchemasPublicRequestDict(TypedDict):
    schema_value: NotRequired[SchemaCustomObjectsSchemasPublicRequestDict]
