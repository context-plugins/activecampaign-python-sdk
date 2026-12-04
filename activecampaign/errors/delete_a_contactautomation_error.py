from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_automations403_error_model import ContactAutomations403ErrorModel

DeleteAContactautomationErrorBody: TypeAlias = ContactAutomations403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAContactautomationError:
    def map(self, status_code: int, content: bytes) -> DeleteAContactautomationErrorBody:
        match status_code:
            case 403:
                return decode_json[ContactAutomations403ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_a_contactautomation_error_mapper: Final[
    ErrorMapper[DeleteAContactautomationErrorBody]
] = _DeleteAContactautomationError()
