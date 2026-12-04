from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..enums.answer_type_enum import AnswerTypeEnumOrStr
from ..enums.blank_enum import BlankEnumOrStr

AnswerType: TypeAlias = Annotated[AnswerTypeEnumOrStr | BlankEnumOrStr | Unknown, Field(union_mode="left_to_right")]

AnswerTypeDict: TypeAlias = AnswerTypeEnumOrStr | BlankEnumOrStr
