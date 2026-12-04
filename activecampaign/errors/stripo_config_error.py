from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.stripo_config422_error_stripo_config import StripoConfig422ErrorStripoConfig

StripoConfigErrorBody: TypeAlias = StripoConfig422ErrorStripoConfig | RawError


@dataclass(frozen=True, slots=True)
class _StripoConfigError:
    def map(self, status_code: int, content: bytes) -> StripoConfigErrorBody:
        match status_code:
            case 422:
                return decode_json[StripoConfig422ErrorStripoConfig](content)
            case _:
                return RawError(status_code, content)


stripo_config_error_mapper: Final[ErrorMapper[StripoConfigErrorBody]] = _StripoConfigError()
