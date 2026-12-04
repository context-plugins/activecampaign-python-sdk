from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_lists_exclusions422_error import ErrorListsExclusions422Error, ErrorListsExclusions422ErrorDict


class ListsExclusions422Error(SdkBaseModel):
    errors: Optional[list[ErrorListsExclusions422Error]] = UNSET


class ListsExclusions422ErrorDict(TypedDict):
    errors: NotRequired[list[ErrorListsExclusions422ErrorDict]]
