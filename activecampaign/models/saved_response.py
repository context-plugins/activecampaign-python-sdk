from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SavedResponse(SdkBaseModel):
    title: str
    """Title of the saved response being created"""

    subject: str
    """Subject of the saved response being created"""

    body: str
    """Body of the saved response being created"""


class SavedResponseDict(TypedDict):
    title: str
    subject: str
    body: str
