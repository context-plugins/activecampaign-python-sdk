from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_tags404_error_remove_a_contacts_tag_model import ContactTags404ErrorRemoveAContactsTagModel

RemoveAContactsTagErrorBody: TypeAlias = ContactTags404ErrorRemoveAContactsTagModel | RawError


@dataclass(frozen=True, slots=True)
class _RemoveAContactsTagError:
    def map(self, status_code: int, content: bytes) -> RemoveAContactsTagErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactTags404ErrorRemoveAContactsTagModel](content)
            case _:
                return RawError(status_code, content)


remove_a_contacts_tag_error_mapper: Final[ErrorMapper[RemoveAContactsTagErrorBody]] = _RemoveAContactsTagError()
