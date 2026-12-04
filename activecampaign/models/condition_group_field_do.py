from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConditionGroupFieldDo(SdkBaseModel):
    id: Optional[str] = UNSET
    """Id of the Condition that belongs to this Condition Group. Conditions must not be in more than one group"""

    type_: Literal["condition"] = Field(default="condition", alias="type")
    """Required. Type of "condition" indicates that the "id" attribute is a condition id."""


class ConditionGroupFieldDoDict(TypedDict):
    id: NotRequired[str]
    type_: Literal["condition"]
