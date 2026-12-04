from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.deal_stages_deals422_error_move_deals_to_another_deal_stage import (
    DealStagesDeals422ErrorMoveDealsToAnotherDealStage,
)

MoveDealsToAnotherDealStageErrorBody: TypeAlias = DealStagesDeals422ErrorMoveDealsToAnotherDealStage | RawError


@dataclass(frozen=True, slots=True)
class _MoveDealsToAnotherDealStageError:
    def map(self, status_code: int, content: bytes) -> MoveDealsToAnotherDealStageErrorBody:
        match status_code:
            case 422:
                return decode_json[DealStagesDeals422ErrorMoveDealsToAnotherDealStage](content)
            case _:
                return RawError(status_code, content)


move_deals_to_another_deal_stage_error_mapper: Final[
    ErrorMapper[MoveDealsToAnotherDealStageErrorBody]
] = _MoveDealsToAnotherDealStageError()
