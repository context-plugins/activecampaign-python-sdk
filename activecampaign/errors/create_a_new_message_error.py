from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateANewMessageErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _CreateANewMessageError:
    def map(self, status_code: int, content: bytes) -> CreateANewMessageErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


create_a_new_message_error_mapper: Final[ErrorMapper[CreateANewMessageErrorBody]] = _CreateANewMessageError()
