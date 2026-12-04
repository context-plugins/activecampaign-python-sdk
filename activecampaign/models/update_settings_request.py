from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sync_every import SyncEveryOrStr


class UpdateSettingsRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    sync_every: SyncEveryOrStr


class UpdateSettingsRequestDict(TypedDict):
    sync_every: SyncEveryOrStr
