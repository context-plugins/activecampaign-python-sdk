from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

SyncAContactsDataErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _SyncAContactsDataError:
    def map(self, status_code: int, content: bytes) -> SyncAContactsDataErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


sync_a_contacts_data_error_mapper: Final[ErrorMapper[SyncAContactsDataErrorBody]] = _SyncAContactsDataError()
