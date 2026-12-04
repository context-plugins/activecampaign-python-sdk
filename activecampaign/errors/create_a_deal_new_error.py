from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateADealNewErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _CreateADealNewError:
    def map(self, status_code: int, content: bytes) -> CreateADealNewErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


create_a_deal_new_error_mapper: Final[ErrorMapper[CreateADealNewErrorBody]] = _CreateADealNewError()
