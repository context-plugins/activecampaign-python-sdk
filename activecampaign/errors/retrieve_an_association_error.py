from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.account_contacts404_error_model import AccountContacts404ErrorModel

RetrieveAnAssociationErrorBody: TypeAlias = AccountContacts404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAnAssociationError:
    def map(self, status_code: int, content: bytes) -> RetrieveAnAssociationErrorBody:
        match status_code:
            case 404:
                return decode_json[AccountContacts404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_an_association_error_mapper: Final[ErrorMapper[RetrieveAnAssociationErrorBody]] = _RetrieveAnAssociationError()
