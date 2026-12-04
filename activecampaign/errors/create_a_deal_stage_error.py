from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateADealStageErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _CreateADealStageError:
    def map(self, status_code: int, content: bytes) -> CreateADealStageErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


create_a_deal_stage_error_mapper: Final[ErrorMapper[CreateADealStageErrorBody]] = _CreateADealStageError()
