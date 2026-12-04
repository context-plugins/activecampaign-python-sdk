from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.unions.import_bulk_import_response_bulk_import_contacts import ImportBulkImportResponseBulkImportContacts

BulkImportContactsErrorBody: TypeAlias = ImportBulkImportResponseBulkImportContacts | RawError


@dataclass(frozen=True, slots=True)
class _BulkImportContactsError:
    def map(self, status_code: int, content: bytes) -> BulkImportContactsErrorBody:
        match status_code:
            case 400:
                return decode_json[ImportBulkImportResponseBulkImportContacts](content)
            case _:
                return RawError(status_code, content)


bulk_import_contacts_error_mapper: Final[ErrorMapper[BulkImportContactsErrorBody]] = _BulkImportContactsError()
