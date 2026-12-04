from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..enums.blank_enum import BlankEnumOrStr
from ..enums.message_type_enum import MessageTypeEnumOrStr

BodyType: TypeAlias = Annotated[MessageTypeEnumOrStr | BlankEnumOrStr | Unknown, Field(union_mode="left_to_right")]

BodyTypeDict: TypeAlias = MessageTypeEnumOrStr | BlankEnumOrStr
