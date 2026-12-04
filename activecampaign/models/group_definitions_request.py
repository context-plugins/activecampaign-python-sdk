from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupDefinitionsRequest(SdkBaseModel):
    group_definition: Optional[str] = Field(default=UNSET, alias="groupDefinition")


class GroupDefinitionsRequestDict(TypedDict):
    group_definition: NotRequired[str]
