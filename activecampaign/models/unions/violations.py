from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_violation import ApiViolation, ApiViolationDict

Violations: TypeAlias = Annotated[
    list[ApiViolation] | None | dict[str, ApiViolation] | None | Unknown, Field(union_mode="left_to_right")
]

ViolationsDict: TypeAlias = list[ApiViolationDict] | None | dict[str, ApiViolationDict] | None
