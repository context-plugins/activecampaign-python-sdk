from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetAutomations1ErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _GetAutomations1Error:
    def map(self, status_code: int, content: bytes) -> GetAutomations1ErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


get_automations1_error_mapper: Final[ErrorMapper[GetAutomations1ErrorBody]] = _GetAutomations1Error()
