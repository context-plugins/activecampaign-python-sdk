from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_definition_group_definitions_response import (
    GroupDefinitionGroupDefinitionsResponse,
    GroupDefinitionGroupDefinitionsResponseDict,
)


class GroupDefinitionsResponse(SdkBaseModel):
    group_definition: Optional[GroupDefinitionGroupDefinitionsResponse] = Field(default=UNSET, alias="groupDefinition")


class GroupDefinitionsResponseDict(TypedDict):
    group_definition: NotRequired[GroupDefinitionGroupDefinitionsResponseDict]
