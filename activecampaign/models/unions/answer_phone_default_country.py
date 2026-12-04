from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..enums.answer_phone_default_country_enum import AnswerPhoneDefaultCountryEnumOrStr
from ..enums.blank_enum import BlankEnumOrStr

AnswerPhoneDefaultCountry: TypeAlias = Annotated[
    AnswerPhoneDefaultCountryEnumOrStr | BlankEnumOrStr | Unknown, Field(union_mode="left_to_right")
]

AnswerPhoneDefaultCountryDict: TypeAlias = AnswerPhoneDefaultCountryEnumOrStr | BlankEnumOrStr
