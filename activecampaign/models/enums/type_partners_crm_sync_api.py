from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePartnersCrmSyncApi(str, Enum):
    ALL = "all"
    LABEL = "label"
    MANUAL = "manual"

    __str__ = str.__str__


TypePartnersCrmSyncApiOrStr: TypeAlias = Annotated[
    TypePartnersCrmSyncApi | str, open_enum_validator(TypePartnersCrmSyncApi)
]
