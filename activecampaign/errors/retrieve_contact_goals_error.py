from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_contact_goals404_error_retrieve_contact_goals import (
    ContactsContactGoals404ErrorRetrieveContactGoals,
)

RetrieveContactGoalsErrorBody: TypeAlias = ContactsContactGoals404ErrorRetrieveContactGoals | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactGoalsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactGoalsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsContactGoals404ErrorRetrieveContactGoals](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_goals_error_mapper: Final[ErrorMapper[RetrieveContactGoalsErrorBody]] = _RetrieveContactGoalsError()
