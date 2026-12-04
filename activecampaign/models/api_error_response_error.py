from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unions.violations import Violations, ViolationsDict


class ApiErrorResponseError(SdkBaseModel):
    type_: str = Field(alias="type")
    title: str
    status: int
    detail: str
    violations: Optional[Violations] = UNSET


class ApiErrorResponseErrorDict(TypedDict):
    type_: str
    title: str
    status: int
    detail: str
    violations: NotRequired[ViolationsDict]
