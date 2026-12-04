from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_tags404_error_create_contact_tag import ContactTags404ErrorCreateContactTag
from ..models.contact_tags422_error_create_contact_tag import ContactTags422ErrorCreateContactTag

CreateContactTagErrorBody: TypeAlias = (
    ContactTags404ErrorCreateContactTag | ContactTags422ErrorCreateContactTag | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateContactTagError:
    def map(self, status_code: int, content: bytes) -> CreateContactTagErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactTags404ErrorCreateContactTag](content)
            case 422:
                return decode_json[ContactTags422ErrorCreateContactTag](content)
            case _:
                return RawError(status_code, content)


create_contact_tag_error_mapper: Final[ErrorMapper[CreateContactTagErrorBody]] = _CreateContactTagError()
