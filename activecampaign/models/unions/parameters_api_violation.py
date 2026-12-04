from __future__ import annotations

from typing import Annotated, Any, TypeAlias

from pydantic import Field

from ...core import Unknown

ParametersApiViolation: TypeAlias = Annotated[list[Any] | dict[str, Any] | Unknown, Field(union_mode="left_to_right")]

ParametersApiViolationDict: TypeAlias = list[Any] | dict[str, Any]
