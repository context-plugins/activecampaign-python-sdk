from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..enums.action_request_method_enum import ActionRequestMethodEnumOrStr
from ..enums.blank_enum import BlankEnumOrStr

ActionRequestMethod: TypeAlias = Annotated[
    ActionRequestMethodEnumOrStr | BlankEnumOrStr | Unknown, Field(union_mode="left_to_right")
]

ActionRequestMethodDict: TypeAlias = ActionRequestMethodEnumOrStr | BlankEnumOrStr
