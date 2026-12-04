from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

BulkDeleteAccountsErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _BulkDeleteAccountsError:
    def map(self, status_code: int, content: bytes) -> BulkDeleteAccountsErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


bulk_delete_accounts_error_mapper: Final[ErrorMapper[BulkDeleteAccountsErrorBody]] = _BulkDeleteAccountsError()
