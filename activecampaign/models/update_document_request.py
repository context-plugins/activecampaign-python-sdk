from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.tag_model import TagModelOrStr


class UpdateDocumentRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    description: OptionalNullable[str] = UNSET
    is_enabled: bool
    tags: OptionalNullable[list[TagModelOrStr]] = UNSET


class UpdateDocumentRequestDict(TypedDict):
    description: NotRequired[str | None]
    is_enabled: bool
    tags: NotRequired[list[TagModelOrStr] | None]
