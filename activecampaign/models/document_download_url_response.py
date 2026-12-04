from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DocumentDownloadUrlResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    url: str
    expires_in: int
    """Seconds until the URL expires"""


class DocumentDownloadUrlResponseDict(TypedDict):
    url: str
    expires_in: int
