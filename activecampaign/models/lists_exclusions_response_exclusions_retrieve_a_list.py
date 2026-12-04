from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exclusion import Exclusion, ExclusionDict
from .meta_lists_exclusions_response import MetaListsExclusionsResponse, MetaListsExclusionsResponseDict


class ListsExclusionsResponseExclusionsRetrieveAList(SdkBaseModel):
    exclusions: Optional[list[Exclusion]] = UNSET
    meta: Optional[MetaListsExclusionsResponse] = UNSET


class ListsExclusionsResponseExclusionsRetrieveAListDict(TypedDict):
    exclusions: NotRequired[list[ExclusionDict]]
    meta: NotRequired[MetaListsExclusionsResponseDict]
