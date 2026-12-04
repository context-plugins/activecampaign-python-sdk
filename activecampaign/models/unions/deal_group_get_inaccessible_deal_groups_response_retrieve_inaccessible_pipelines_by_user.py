from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..missing_deal_ids_parameter import MissingDealIdsParameter, MissingDealIdsParameterDict
from ..non_existing_user import NonExistingUser, NonExistingUserDict

DealGroupGetInaccessibleDealGroupsResponseRetrieveInaccessiblePipelinesByUser: TypeAlias = Annotated[
    MissingDealIdsParameter | NonExistingUser | Unknown, Field(union_mode="left_to_right")
]

DealGroupGetInaccessibleDealGroupsResponseRetrieveInaccessiblePipelinesByUserDict: TypeAlias = (
    MissingDealIdsParameterDict | NonExistingUserDict
)
