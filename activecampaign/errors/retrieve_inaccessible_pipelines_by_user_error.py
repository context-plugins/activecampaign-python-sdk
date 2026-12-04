from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.deal_group_get_inaccessible_deal_groups422_error_retrieve_inaccessible_pipelines_by_user import (
    DealGroupGetInaccessibleDealGroups422ErrorRetrieveInaccessiblePipelinesByUser,
)

RetrieveInaccessiblePipelinesByUserErrorBody: TypeAlias = (
    DealGroupGetInaccessibleDealGroups422ErrorRetrieveInaccessiblePipelinesByUser | RawError
)


@dataclass(frozen=True, slots=True)
class _RetrieveInaccessiblePipelinesByUserError:
    def map(self, status_code: int, content: bytes) -> RetrieveInaccessiblePipelinesByUserErrorBody:
        match status_code:
            case 422:
                return decode_json[DealGroupGetInaccessibleDealGroups422ErrorRetrieveInaccessiblePipelinesByUser](
                    content
                )
            case _:
                return RawError(status_code, content)


retrieve_inaccessible_pipelines_by_user_error_mapper: Final[
    ErrorMapper[RetrieveInaccessiblePipelinesByUserErrorBody]
] = _RetrieveInaccessiblePipelinesByUserError()
