from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.saved_responses422_error_saved_responses import SavedResponses422ErrorSavedResponses

SavedResponsesErrorBody: TypeAlias = SavedResponses422ErrorSavedResponses | RawError


@dataclass(frozen=True, slots=True)
class _SavedResponsesError:
    def map(self, status_code: int, content: bytes) -> SavedResponsesErrorBody:
        match status_code:
            case 422:
                return decode_json[SavedResponses422ErrorSavedResponses](content)
            case _:
                return RawError(status_code, content)


saved_responses_error_mapper: Final[ErrorMapper[SavedResponsesErrorBody]] = _SavedResponsesError()
