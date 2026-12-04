from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_custom_objects_schemas_request import (
    SchemaCustomObjectsSchemasRequest,
    SchemaCustomObjectsSchemasRequestDict,
)


class CustomObjectsSchemasRequest(SdkBaseModel):
    schema_value: Optional[SchemaCustomObjectsSchemasRequest] = Field(default=UNSET, alias="schema")


class CustomObjectsSchemasRequestDict(TypedDict):
    schema_value: NotRequired[SchemaCustomObjectsSchemasRequestDict]
