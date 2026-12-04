from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sync_every import SyncEveryOrStr


class SettingsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    sync_every: SyncEveryOrStr


class SettingsResponseDict(TypedDict):
    sync_every: SyncEveryOrStr
