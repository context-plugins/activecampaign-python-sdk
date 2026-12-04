from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class UploadedAccountFile(SdkBaseModel):
    id: UUID
    url: str
    uploaded_file: str
    content_type: Optional[str] = UNSET
    original_name: OptionalNullable[str] = UNSET


class UploadedAccountFileDict(TypedDict):
    id: UUID
    url: str
    uploaded_file: str
    content_type: NotRequired[str]
    original_name: NotRequired[str | None]
