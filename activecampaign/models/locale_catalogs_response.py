from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LocaleCatalogsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    languages: dict[str, str]
    """Supported language catalog. Keys are the values to send back on writes (e.g. "english", "german"); values are
    display labels."""

    timezones: dict[str, str]
    """Supported timezone catalog. Keys are the IANA identifiers to send back on writes (e.g. "America/Chicago"); values
    are display labels."""


class LocaleCatalogsResponseDict(TypedDict):
    languages: dict[str, str]
    timezones: dict[str, str]
