from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_match_all_data_do import TypeMatchAllDataDoOrStr
from .match_all_attribute_do import MatchAllAttributeDo, MatchAllAttributeDoDict


class MatchAllDataDo(SdkBaseModel):
    attributes: Optional[MatchAllAttributeDo] = UNSET
    """Object representing the status and result of the match all request. Note that page number and total count
    information refer to the results in the "matches" attribute."""

    id: Optional[str] = UNSET
    """ID of the specific request"""

    type_: Optional[TypeMatchAllDataDoOrStr] = Field(default=UNSET, alias="type")


class MatchAllDataDoDict(TypedDict):
    attributes: NotRequired[MatchAllAttributeDoDict]
    id: NotRequired[str]
    type_: NotRequired[TypeMatchAllDataDoOrStr]
