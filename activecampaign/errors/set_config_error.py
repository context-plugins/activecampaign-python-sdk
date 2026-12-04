from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.configs404_error_set_config import Configs404ErrorSetConfig

SetConfigErrorBody: TypeAlias = Configs404ErrorSetConfig | RawError


@dataclass(frozen=True, slots=True)
class _SetConfigError:
    def map(self, status_code: int, content: bytes) -> SetConfigErrorBody:
        match status_code:
            case 404:
                return decode_json[Configs404ErrorSetConfig](content)
            case _:
                return RawError(status_code, content)


set_config_error_mapper: Final[ErrorMapper[SetConfigErrorBody]] = _SetConfigError()
