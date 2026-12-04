from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_model import ConfigModel, ConfigModelDict


class ConfigsResponse(SdkBaseModel):
    config: Optional[ConfigModel] = UNSET


class ConfigsResponseDict(TypedDict):
    config: NotRequired[ConfigModelDict]
