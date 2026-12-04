from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_geo_ips404_error_retrieve_contact_geo_ips import ContactsGeoIps404ErrorRetrieveContactGeoIps

RetrieveContactGeoIpsErrorBody: TypeAlias = ContactsGeoIps404ErrorRetrieveContactGeoIps | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactGeoIpsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactGeoIpsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsGeoIps404ErrorRetrieveContactGeoIps](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_geo_ips_error_mapper: Final[
    ErrorMapper[RetrieveContactGeoIpsErrorBody]
] = _RetrieveContactGeoIpsError()
