from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

Forms1ErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _Forms1Error:
    def map(self, status_code: int, content: bytes) -> Forms1ErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


forms1_error_mapper: Final[ErrorMapper[Forms1ErrorBody]] = _Forms1Error()
