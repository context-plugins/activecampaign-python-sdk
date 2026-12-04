from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_group_members404_error import ErrorGroupMembers404Error, ErrorGroupMembers404ErrorDict


class GroupMembers404ErrorWithErrorsModel(SdkBaseModel):
    errors: Optional[list[ErrorGroupMembers404Error]] = UNSET


class GroupMembers404ErrorWithErrorsModelDict(TypedDict):
    errors: NotRequired[list[ErrorGroupMembers404ErrorDict]]
