from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort(str, Enum):
    ID = "id"
    ID2 = "-id"
    EMAIL = "email"
    EMAIL2 = "-email"
    PHONE = "phone"
    PHONE2 = "-phone"
    FIRST_NAME = "first_name"
    FIRST_NAME2 = "-first_name"
    LAST_NAME = "last_name"
    LAST_NAME2 = "-last_name"
    FULL_NAME = "full_name"
    FULL_NAME2 = "-full_name"
    CDATE = "cdate"
    CDATE2 = "-cdate"
    UDATE = "udate"
    UDATE2 = "-udate"
    ACCOUNT_NAME = "account_name"
    ACCOUNT_NAME2 = "-account_name"
    SCORE = "score"
    SCORE2 = "-score"
    SCORE_SCORE_ID = "score<score-id>"
    SCORE_SCORE_ID2 = "-score<score-id>"
    FIELD_CUSTOM_FIELD_ID = "field<custom-field-id>"
    FIELD_CUSTOM_FIELD_ID2 = "-field<custom-field-id>"

    __str__ = str.__str__


SortOrStr: TypeAlias = Annotated[Sort | str, open_enum_validator(Sort)]
