from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelProviderEnum(str, Enum):
    """* ``META_CLOUD_API`` - Meta Cloud Api
    * ``TECH_PROVIDER_CLOUD_API`` - Tech Provider Cloud Api
    * ``D360_CLOUD_API`` - D360 Cloud Api
    * ``360DIALOG`` - Dialog360"""

    META_CLOUD_API = "META_CLOUD_API"
    TECH_PROVIDER_CLOUD_API = "TECH_PROVIDER_CLOUD_API"
    D360_CLOUD_API = "D360_CLOUD_API"
    _360_DIALOG = "360DIALOG"

    __str__ = str.__str__


ChannelProviderEnumOrStr: TypeAlias = Annotated[ChannelProviderEnum | str, open_enum_validator(ChannelProviderEnum)]
