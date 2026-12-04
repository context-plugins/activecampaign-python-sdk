from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateAnAccountNewErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _UpdateAnAccountNewError:
    def map(self, status_code: int, content: bytes) -> UpdateAnAccountNewErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


update_an_account_new_error_mapper: Final[ErrorMapper[UpdateAnAccountNewErrorBody]] = _UpdateAnAccountNewError()
