from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ai_customizations_pagination_metadata import (
    AiCustomizationsPaginationMetadata,
    AiCustomizationsPaginationMetadataDict,
)
from .profile_document_response import ProfileDocumentResponse, ProfileDocumentResponseDict


class ProfileDocumentListResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    data: list[ProfileDocumentResponse]
    pagination: AiCustomizationsPaginationMetadata


class ProfileDocumentListResponseDict(TypedDict):
    data: list[ProfileDocumentResponseDict]
    pagination: AiCustomizationsPaginationMetadataDict
