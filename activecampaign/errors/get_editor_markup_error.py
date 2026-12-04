from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.content_editor_markup404_error_get_editor_markup import ContentEditorMarkup404ErrorGetEditorMarkup

GetEditorMarkupErrorBody: TypeAlias = ContentEditorMarkup404ErrorGetEditorMarkup | RawError


@dataclass(frozen=True, slots=True)
class _GetEditorMarkupError:
    def map(self, status_code: int, content: bytes) -> GetEditorMarkupErrorBody:
        match status_code:
            case 404:
                return decode_json[ContentEditorMarkup404ErrorGetEditorMarkup](content)
            case _:
                return RawError(status_code, content)


get_editor_markup_error_mapper: Final[ErrorMapper[GetEditorMarkupErrorBody]] = _GetEditorMarkupError()
