from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.import_info400_error_bulk_import_status_info import ImportInfo400ErrorBulkImportStatusInfo

BulkImportStatusInfoErrorBody: TypeAlias = ImportInfo400ErrorBulkImportStatusInfo | RawError


@dataclass(frozen=True, slots=True)
class _BulkImportStatusInfoError:
    def map(self, status_code: int, content: bytes) -> BulkImportStatusInfoErrorBody:
        match status_code:
            case 400:
                return decode_json[ImportInfo400ErrorBulkImportStatusInfo](content)
            case _:
                return RawError(status_code, content)


bulk_import_status_info_error_mapper: Final[ErrorMapper[BulkImportStatusInfoErrorBody]] = _BulkImportStatusInfoError()
