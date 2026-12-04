from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteAnAccountErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnAccountError:
    def map(self, status_code: int, content: bytes) -> DeleteAnAccountErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


delete_an_account_error_mapper: Final[ErrorMapper[DeleteAnAccountErrorBody]] = _DeleteAnAccountError()
