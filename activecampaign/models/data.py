from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attributes import Attributes, AttributesDict


class Data(SdkBaseModel):
    attributes: Attributes
    type_: str = Field(default="urlWhitelistings", alias="type")


class DataDict(TypedDict):
    attributes: AttributesDict
    type_: str
