from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActiveCampaignApiV3DealsApi(str, Enum):
    """0 - Active status, 1 - Disabled status"""

    _0 = "0"
    _1 = "1"

    __str__ = str.__str__


StatusActiveCampaignApiV3DealsApiOrStr: TypeAlias = Annotated[
    StatusActiveCampaignApiV3DealsApi | str, open_enum_validator(StatusActiveCampaignApiV3DealsApi)
]
