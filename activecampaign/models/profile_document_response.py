from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.tag_model import TagModelOrStr


class ProfileDocumentResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    description: str
    filename: str
    file_size_bytes: int
    file_extension: str
    status: str
    created_date: RFC3339DateTime
    enabled: bool
    tags: Optional[list[TagModelOrStr]] = UNSET


class ProfileDocumentResponseDict(TypedDict):
    id: int
    description: str
    filename: str
    file_size_bytes: int
    file_extension: str
    status: str
    created_date: RFC3339DateTime
    enabled: bool
    tags: NotRequired[list[TagModelOrStr]]
