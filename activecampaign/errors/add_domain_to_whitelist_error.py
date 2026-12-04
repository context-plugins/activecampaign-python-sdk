from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

AddDomainToWhitelistErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _AddDomainToWhitelistError:
    def map(self, status_code: int, content: bytes) -> AddDomainToWhitelistErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 409:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


add_domain_to_whitelist_error_mapper: Final[ErrorMapper[AddDomainToWhitelistErrorBody]] = _AddDomainToWhitelistError()
