from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.messages404_error_model import Messages404ErrorModel

RetrieveAMessageErrorBody: TypeAlias = Messages404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAMessageError:
    def map(self, status_code: int, content: bytes) -> RetrieveAMessageErrorBody:
        match status_code:
            case 404:
                return decode_json[Messages404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_a_message_error_mapper: Final[ErrorMapper[RetrieveAMessageErrorBody]] = _RetrieveAMessageError()
