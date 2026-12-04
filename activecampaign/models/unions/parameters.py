from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from .parameters_api_violation import ParametersApiViolation, ParametersApiViolationDict

Parameters: TypeAlias = Annotated[ParametersApiViolation | dict[str, str] | Unknown, Field(union_mode="left_to_right")]

ParametersDict: TypeAlias = ParametersApiViolationDict | dict[str, str]
