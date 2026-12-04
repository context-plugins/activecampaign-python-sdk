from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.geo_ips_geo_address404_error_retrieve_a_contacts_geo_ip_address import (
    GeoIpsGeoAddress404ErrorRetrieveAContactsGeoIpAddress,
)

RetrieveAContactsGeoIpAddressErrorBody: TypeAlias = GeoIpsGeoAddress404ErrorRetrieveAContactsGeoIpAddress | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAContactsGeoIpAddressError:
    def map(self, status_code: int, content: bytes) -> RetrieveAContactsGeoIpAddressErrorBody:
        match status_code:
            case 404:
                return decode_json[GeoIpsGeoAddress404ErrorRetrieveAContactsGeoIpAddress](content)
            case _:
                return RawError(status_code, content)


retrieve_a_contacts_geo_ip_address_error_mapper: Final[
    ErrorMapper[RetrieveAContactsGeoIpAddressErrorBody]
] = _RetrieveAContactsGeoIpAddressError()
