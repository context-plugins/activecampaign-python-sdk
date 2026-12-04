from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.deals_bulk_update422_error_bulk_update_deal_owners import DealsBulkUpdate422ErrorBulkUpdateDealOwners

BulkUpdateDealOwnersErrorBody: TypeAlias = DealsBulkUpdate422ErrorBulkUpdateDealOwners | RawError


@dataclass(frozen=True, slots=True)
class _BulkUpdateDealOwnersError:
    def map(self, status_code: int, content: bytes) -> BulkUpdateDealOwnersErrorBody:
        match status_code:
            case 422:
                return decode_json[DealsBulkUpdate422ErrorBulkUpdateDealOwners](content)
            case _:
                return RawError(status_code, content)


bulk_update_deal_owners_error_mapper: Final[ErrorMapper[BulkUpdateDealOwnersErrorBody]] = _BulkUpdateDealOwnersError()
