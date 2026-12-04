from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByPartnersCrmSyncApi(str, Enum):
    PIPELINE_NAME = "pipeline_name"

    __str__ = str.__str__


SortByPartnersCrmSyncApiOrStr: TypeAlias = Annotated[
    SortByPartnersCrmSyncApi | str, open_enum_validator(SortByPartnersCrmSyncApi)
]
