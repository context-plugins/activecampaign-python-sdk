from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..enums.blank_enum import BlankEnumOrStr
from ..enums.body_file_type_enum import BodyFileTypeEnumOrStr

BodyFileType: TypeAlias = Annotated[BodyFileTypeEnumOrStr | BlankEnumOrStr | Unknown, Field(union_mode="left_to_right")]

BodyFileTypeDict: TypeAlias = BodyFileTypeEnumOrStr | BlankEnumOrStr
