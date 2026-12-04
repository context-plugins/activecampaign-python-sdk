from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.notes403_error_model import Notes403ErrorModel

DeleteNoteErrorBody: TypeAlias = Notes403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteNoteError:
    def map(self, status_code: int, content: bytes) -> DeleteNoteErrorBody:
        match status_code:
            case 403:
                return decode_json[Notes403ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_note_error_mapper: Final[ErrorMapper[DeleteNoteErrorBody]] = _DeleteNoteError()
