from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.messages404_error_model import Messages404ErrorModel

UpdateAMessageErrorBody: TypeAlias = Messages404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateAMessageError:
    def map(self, status_code: int, content: bytes) -> UpdateAMessageErrorBody:
        match status_code:
            case 404:
                return decode_json[Messages404ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_a_message_error_mapper: Final[ErrorMapper[UpdateAMessageErrorBody]] = _UpdateAMessageError()
