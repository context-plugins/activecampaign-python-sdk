from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BodyFileTypeEnum(str, Enum):
    """* ``URL`` - Url
    * ``UPLOAD`` - Upload"""

    URL = "URL"
    UPLOAD = "UPLOAD"

    __str__ = str.__str__


BodyFileTypeEnumOrStr: TypeAlias = Annotated[BodyFileTypeEnum | str, open_enum_validator(BodyFileTypeEnum)]
