from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_log import QueryLog, QueryLogDict


class MetaAccountContactsResponseRetrieveAnAssociation(SdkBaseModel):
    query_log: Optional[QueryLog] = Field(default=UNSET, alias="queryLog")


class MetaAccountContactsResponseRetrieveAnAssociationDict(TypedDict):
    query_log: NotRequired[QueryLogDict]
