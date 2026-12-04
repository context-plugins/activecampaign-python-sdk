from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteADealTaskTypeErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _DeleteADealTaskTypeError:
    def map(self, status_code: int, content: bytes) -> DeleteADealTaskTypeErrorBody:
        match status_code:
            case 403:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


delete_a_deal_task_type_error_mapper: Final[ErrorMapper[DeleteADealTaskTypeErrorBody]] = _DeleteADealTaskTypeError()
