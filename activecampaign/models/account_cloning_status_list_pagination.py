from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccountCloningStatusListPagination(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    total: int
    page: int
    per_page: int
    total_pages: int


class AccountCloningStatusListPaginationDict(TypedDict):
    total: int
    page: int
    per_page: int
    total_pages: int
