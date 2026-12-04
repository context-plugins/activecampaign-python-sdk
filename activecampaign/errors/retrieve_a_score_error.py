from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.scores404_error_retrieve_a_score import Scores404ErrorRetrieveAScore

RetrieveAScoreErrorBody: TypeAlias = Scores404ErrorRetrieveAScore | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAScoreError:
    def map(self, status_code: int, content: bytes) -> RetrieveAScoreErrorBody:
        match status_code:
            case 404:
                return decode_json[Scores404ErrorRetrieveAScore](content)
            case _:
                return RawError(status_code, content)


retrieve_a_score_error_mapper: Final[ErrorMapper[RetrieveAScoreErrorBody]] = _RetrieveAScoreError()
