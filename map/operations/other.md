<!-- Generated file — do not edit; regenerated with the SDK. -->

# Other — operations

Accessor: `client.other` · Source: `activecampaign/apis/other.py` · 18 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.other.add_domain_to_whitelist

- **Route**: `POST /prism/urlWhitelistings`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def add_domain_to_whitelist(*, body: PrismUrlWhitelistingsRequest | PrismUrlWhitelistingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, AddDomainToWhitelistErrorBody]`
- **Error**: `AddDomainToWhitelistErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PrismUrlWhitelistingsRequest` | `activecampaign/models/prism_url_whitelistings_request.py` |
| `PrismUrlWhitelistingsRequestDict` | `activecampaign/models/prism_url_whitelistings_request.py` |
| `AddDomainToWhitelistErrorBody` | `activecampaign/errors/add_domain_to_whitelist_error.py` |

### client.other.create_connection

- **Route**: `POST /connections`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_connection(*, body: ConnectionsRequest | ConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ConnectionsResponse`
- **Returns (raw)**: `ApiResult[ConnectionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ConnectionsRequest` | `activecampaign/models/connections_request.py` |
| `ConnectionsRequestDict` | `activecampaign/models/connections_request.py` |
| `ConnectionsResponse` | `activecampaign/models/connections_response.py` |

### client.other.delete_connection

- **Route**: `DELETE /connections/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_connection(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConnectionErrorBody]`
- **Error**: `DeleteConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectionErrorBody` | `activecampaign/errors/delete_connection_error.py` |

### client.other.get_a_single_record_using_external_id

- **Route**: `GET /records/{schemdId}/external/{externalId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_a_single_record_using_external_id(schemd_id: str, external_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schemd_id`, `external_id`
- **Params**: `schemd_id` — path `schemdId` · `external_id` — path `externalId`
- **Returns (parsed)**: `RecordsExternalResponse`
- **Returns (raw)**: `ApiResult[RecordsExternalResponse, GetASingleRecordUsingExternalIdErrorBody]`
- **Error**: `GetASingleRecordUsingExternalIdErrorBody` — **Case A (typed)**
- **Error arms**: `RecordsExternal400ErrorGetASingleRecordUsingExternalId` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordsExternalResponse` | `activecampaign/models/records_external_response.py` |
| `GetASingleRecordUsingExternalIdErrorBody` | `activecampaign/errors/get_a_single_record_using_external_id_error.py` |
| `RecordsExternal400ErrorGetASingleRecordUsingExternalId` | `activecampaign/models/records_external400_error_get_a_single_record_using_external_id.py` |

### client.other.get_connection

- **Route**: `GET /connections/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_connection(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ConnectionsResponse`
- **Returns (raw)**: `ApiResult[ConnectionsResponse, GetConnectionErrorBody]`
- **Error**: `GetConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectionsResponse` | `activecampaign/models/connections_response.py` |
| `GetConnectionErrorBody` | `activecampaign/errors/get_connection_error.py` |

### client.other.get_contact_by_event_id

- **Route**: `GET /trackingLogs/{eventId}/contact`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_contact_by_event_id(event_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — path `eventId`
- **Returns (parsed)**: `TrackingLogsContactResponse`
- **Returns (raw)**: `ApiResult[TrackingLogsContactResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TrackingLogsContactResponse` | `activecampaign/models/tracking_logs_contact_response.py` |

### client.other.get_editor_markup

- **Route**: `GET /content/editorMarkup/{messageId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_editor_markup(message_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `message_id`
- **Params**: `message_id` — path `messageId`
- **Returns (parsed)**: `ContentEditorMarkupResponse`
- **Returns (raw)**: `ApiResult[ContentEditorMarkupResponse, GetEditorMarkupErrorBody]`
- **Error**: `GetEditorMarkupErrorBody` — **Case A (typed)**
- **Error arms**: `ContentEditorMarkup404ErrorGetEditorMarkup` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContentEditorMarkupResponse` | `activecampaign/models/content_editor_markup_response.py` |
| `GetEditorMarkupErrorBody` | `activecampaign/errors/get_editor_markup_error.py` |
| `ContentEditorMarkup404ErrorGetEditorMarkup` | `activecampaign/models/content_editor_markup404_error_get_editor_markup.py` |

### client.other.list_all_connections

- **Route**: `GET /connections`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_connections(*, filters_service: str | None = None, filters_externalid: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_service` — query `filters[service]` · `filters_externalid` — query `filters[externalid]`
- **Returns (parsed)**: `ConnectionsResponseListAllConnections`
- **Returns (raw)**: `ApiResult[ConnectionsResponseListAllConnections, ListAllConnectionsErrorBody]`
- **Error**: `ListAllConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectionsResponseListAllConnections` | `activecampaign/models/connections_response_list_all_connections.py` |
| `ListAllConnectionsErrorBody` | `activecampaign/errors/list_all_connections_error.py` |

### client.other.list_all_email_activities

- **Route**: `GET /emailActivities`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_email_activities(*, filters_subscriberid: int | None = None, filters_deal_id: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_subscriberid` — query `filters[subscriberid]` · `filters_deal_id` — query `filters[dealId]`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ListAllEmailActivitiesErrorBody]`
- **Error**: `ListAllEmailActivitiesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAllEmailActivitiesErrorBody` | `activecampaign/errors/list_all_email_activities_error.py` |

### client.other.list_all_whitelisted_domains

- **Route**: `GET /prism/urlWhitelistings`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_whitelisted_domains(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `PrismUrlWhitelistingsResponse`
- **Returns (raw)**: `ApiResult[PrismUrlWhitelistingsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PrismUrlWhitelistingsResponse` | `activecampaign/models/prism_url_whitelistings_response.py` |

### client.other.list_contact_activities

- **Route**: `GET /activities`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_contact_activities(*, contact: int | None = None, after: Date | None = None, include: str | None = "activities to include", orders_tstamp: str | None = None, emails: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `contact` — query · `after` — query · `include` — query · `orders_tstamp` — query `orders[tstamp]` · `emails` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, ListContactActivitiesErrorBody]`
- **Error**: `ListContactActivitiesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListContactActivitiesErrorBody` | `activecampaign/errors/list_contact_activities_error.py` |

### client.other.local_events

- **Route**: `POST /localevent`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def local_events(*, body: LocaleventRequest | LocaleventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], LocalEventsErrorBody]`
- **Error**: `LocalEventsErrorBody` — **Case A (typed)**
- **Error arms**: `Localevent403ErrorLocalEvents` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LocaleventRequest` | `activecampaign/models/localevent_request.py` |
| `LocaleventRequestDict` | `activecampaign/models/localevent_request.py` |
| `LocalEventsErrorBody` | `activecampaign/errors/local_events_error.py` |
| `Localevent403ErrorLocalEvents` | `activecampaign/models/localevent403_error_local_events.py` |

### client.other.personalization_tags

- **Route**: `GET /stripo/personalizationTags`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def personalization_tags(*, scope: str | None = None, campaign_id: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `scope` — query · `campaign_id` — query `campaignId`
- **Returns (parsed)**: `list[StripoPersonalizationTagsResponse]`
- **Returns (raw)**: `ApiResult[list[StripoPersonalizationTagsResponse], PersonalizationTagsErrorBody]`
- **Error**: `PersonalizationTagsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StripoPersonalizationTagsResponse` | `activecampaign/models/stripo_personalization_tags_response.py` |
| `PersonalizationTagsErrorBody` | `activecampaign/errors/personalization_tags_error.py` |

### client.other.remove_domain_from_whitelist

- **Route**: `DELETE /prism/urlWhitelistings/{domain_id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def remove_domain_from_whitelist(*, domain_id: str = "", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `domain_id` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.other.retrieve_a_contacts_geo_ip_address

- **Route**: `GET /geoIps/{geoAddressID}/geoAddress`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_contacts_geo_ip_address(geo_address_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `geo_address_id`
- **Params**: `geo_address_id` — path `geoAddressID`
- **Returns (parsed)**: `GeoIpsGeoAddressResponse`
- **Returns (raw)**: `ApiResult[GeoIpsGeoAddressResponse, RetrieveAContactsGeoIpAddressErrorBody]`
- **Error**: `RetrieveAContactsGeoIpAddressErrorBody` — **Case A (typed)**
- **Error arms**: `GeoIpsGeoAddress404ErrorRetrieveAContactsGeoIpAddress` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeoIpsGeoAddressResponse` | `activecampaign/models/geo_ips_geo_address_response.py` |
| `RetrieveAContactsGeoIpAddressErrorBody` | `activecampaign/errors/retrieve_a_contacts_geo_ip_address_error.py` |
| `GeoIpsGeoAddress404ErrorRetrieveAContactsGeoIpAddress` | `activecampaign/models/geo_ips_geo_address404_error_retrieve_a_contacts_geo_ip_address.py` |

### client.other.set_config

- **Route**: `PUT /configs/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def set_config(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ConfigsResponse`
- **Returns (raw)**: `ApiResult[ConfigsResponse, SetConfigErrorBody]`
- **Error**: `SetConfigErrorBody` — **Case A (typed)**
- **Error arms**: `Configs404ErrorSetConfig` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigsResponse` | `activecampaign/models/configs_response.py` |
| `SetConfigErrorBody` | `activecampaign/errors/set_config_error.py` |
| `Configs404ErrorSetConfig` | `activecampaign/models/configs404_error_set_config.py` |

### client.other.stripo_config

- **Route**: `GET /stripo/config`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def stripo_config(*, campaign_id: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `campaign_id` — query `campaignId`
- **Returns (parsed)**: `StripoConfigResponse`
- **Returns (raw)**: `ApiResult[StripoConfigResponse, StripoConfigErrorBody]`
- **Error**: `StripoConfigErrorBody` — **Case A (typed)**
- **Error arms**: `StripoConfig422ErrorStripoConfig` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StripoConfigResponse` | `activecampaign/models/stripo_config_response.py` |
| `StripoConfigErrorBody` | `activecampaign/errors/stripo_config_error.py` |
| `StripoConfig422ErrorStripoConfig` | `activecampaign/models/stripo_config422_error_stripo_config.py` |

### client.other.update_connection

- **Route**: `PUT /connections/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_connection(id_: str, *, body: ConnectionsRequestUpdateConnection | ConnectionsRequestUpdateConnectionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ConnectionsResponseUpdateConnection`
- **Returns (raw)**: `ApiResult[ConnectionsResponseUpdateConnection, UpdateConnectionErrorBody]`
- **Error**: `UpdateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectionsRequestUpdateConnection` | `activecampaign/models/connections_request_update_connection.py` |
| `ConnectionsRequestUpdateConnectionDict` | `activecampaign/models/connections_request_update_connection.py` |
| `ConnectionsResponseUpdateConnection` | `activecampaign/models/connections_response_update_connection.py` |
| `UpdateConnectionErrorBody` | `activecampaign/errors/update_connection_error.py` |

