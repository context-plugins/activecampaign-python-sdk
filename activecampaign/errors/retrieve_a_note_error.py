from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RetrieveANoteErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveANoteError:
    def map(self, status_code: int, content: bytes) -> RetrieveANoteErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


retrieve_a_note_error_mapper: Final[ErrorMapper[RetrieveANoteErrorBody]] = _RetrieveANoteError()
