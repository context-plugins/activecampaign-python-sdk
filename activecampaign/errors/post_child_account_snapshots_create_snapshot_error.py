from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_response import ApiErrorResponse

PostChildAccountSnapshotsCreateSnapshotErrorBody: TypeAlias = ApiErrorResponse | Any | RawError


@dataclass(frozen=True, slots=True)
class _PostChildAccountSnapshotsCreateSnapshotError:
    def map(self, status_code: int, content: bytes) -> PostChildAccountSnapshotsCreateSnapshotErrorBody:
        match status_code:
            case 400 | 404 | 422:
                return decode_json[ApiErrorResponse](content)
            case 401:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


post_child_account_snapshots_create_snapshot_error_mapper: Final[
    ErrorMapper[PostChildAccountSnapshotsCreateSnapshotErrorBody]
] = _PostChildAccountSnapshotsCreateSnapshotError()
