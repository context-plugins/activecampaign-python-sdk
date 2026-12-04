from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.field_rels403_error_model import FieldRels403ErrorModel

DeleteACustomFieldRelationshipToListsErrorBody: TypeAlias = FieldRels403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteACustomFieldRelationshipToListsError:
    def map(self, status_code: int, content: bytes) -> DeleteACustomFieldRelationshipToListsErrorBody:
        match status_code:
            case 403:
                return decode_json[FieldRels403ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_a_custom_field_relationship_to_lists_error_mapper: Final[
    ErrorMapper[DeleteACustomFieldRelationshipToListsErrorBody]
] = _DeleteACustomFieldRelationshipToListsError()
