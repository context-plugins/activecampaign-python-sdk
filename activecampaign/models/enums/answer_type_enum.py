from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnswerTypeEnum(str, Enum):
    """* ``ANY`` - Any
    * ``FREE_TEXT`` - Free Text
    * ``SINGLE_OPTION`` - Single Option
    * ``NUMBER`` - Number
    * ``URL`` - Url
    * ``EMAIL`` - Email
    * ``FILE`` - File
    * ``DOCUMENT`` - Document
    * ``VIDEO`` - Video
    * ``IMAGE`` - Image
    * ``PHONE`` - Phone
    * ``DATE`` - Date
    * ``TIME`` - Time
    * ``DATETIME`` - Datetime
    * ``BOOL`` - Bool
    * ``LOCATION`` - Location"""

    ANY = "ANY"
    FREE_TEXT = "FREE_TEXT"
    SINGLE_OPTION = "SINGLE_OPTION"
    NUMBER = "NUMBER"
    URL = "URL"
    EMAIL = "EMAIL"
    FILE = "FILE"
    DOCUMENT = "DOCUMENT"
    VIDEO = "VIDEO"
    IMAGE = "IMAGE"
    PHONE = "PHONE"
    DATE = "DATE"
    TIME = "TIME"
    DATETIME = "DATETIME"
    BOOL = "BOOL"
    LOCATION = "LOCATION"

    __str__ = str.__str__


AnswerTypeEnumOrStr: TypeAlias = Annotated[AnswerTypeEnum | str, open_enum_validator(AnswerTypeEnum)]
