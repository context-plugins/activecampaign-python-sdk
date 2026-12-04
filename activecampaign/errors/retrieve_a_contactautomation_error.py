from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_automations404_error_retrieve_a_contactautomation import (
    ContactAutomations404ErrorRetrieveAContactautomation,
)

RetrieveAContactautomationErrorBody: TypeAlias = ContactAutomations404ErrorRetrieveAContactautomation | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAContactautomationError:
    def map(self, status_code: int, content: bytes) -> RetrieveAContactautomationErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactAutomations404ErrorRetrieveAContactautomation](content)
            case _:
                return RawError(status_code, content)


retrieve_a_contactautomation_error_mapper: Final[
    ErrorMapper[RetrieveAContactautomationErrorBody]
] = _RetrieveAContactautomationError()
