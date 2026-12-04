from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_log import QueryLog, QueryLogDict


class MetaAccountContactsResponse(SdkBaseModel):
    total: Optional[str] = UNSET
    query_log: Optional[QueryLog] = Field(default=UNSET, alias="queryLog")


class MetaAccountContactsResponseDict(TypedDict):
    total: NotRequired[str]
    query_log: NotRequired[QueryLogDict]
