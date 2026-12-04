from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.saved_responses422_error_update_a_saved_response_model import (
    SavedResponses422ErrorUpdateASavedResponseModel,
)

UpdateASavedResponseErrorBody: TypeAlias = SavedResponses422ErrorUpdateASavedResponseModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateASavedResponseError:
    def map(self, status_code: int, content: bytes) -> UpdateASavedResponseErrorBody:
        match status_code:
            case 422:
                return decode_json[SavedResponses422ErrorUpdateASavedResponseModel](content)
            case _:
                return RawError(status_code, content)


update_a_saved_response_error_mapper: Final[ErrorMapper[UpdateASavedResponseErrorBody]] = _UpdateASavedResponseError()
