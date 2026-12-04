from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.parameters import Parameters, ParametersDict


class ApiViolation(SdkBaseModel):
    property_path: str = Field(alias="propertyPath")
    title: str
    template: str
    parameters: Parameters


class ApiViolationDict(TypedDict):
    property_path: str
    title: str
    template: str
    parameters: ParametersDict
