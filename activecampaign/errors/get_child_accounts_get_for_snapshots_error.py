from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

GetChildAccountsGetForSnapshotsErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetChildAccountsGetForSnapshotsError:
    def map(self, status_code: int, content: bytes) -> GetChildAccountsGetForSnapshotsErrorBody:
        match status_code:
            case 400 | 404 | 503:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_child_accounts_get_for_snapshots_error_mapper: Final[
    ErrorMapper[GetChildAccountsGetForSnapshotsErrorBody]
] = _GetChildAccountsGetForSnapshotsError()
