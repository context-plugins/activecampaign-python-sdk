<!-- Generated file — do not edit; regenerated with the SDK. -->

# Calendars — operations

Accessor: `client.calendars` · Source: `activecampaign/apis/calendars.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.calendars.create_a_calendar_feed

- **Route**: `POST /calendars`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_calendar_feed(*, body: CalendarsRequest | CalendarsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CalendarsResponse`
- **Returns (raw)**: `ApiResult[CalendarsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CalendarsRequest` | `activecampaign/models/calendars_request.py` |
| `CalendarsRequestDict` | `activecampaign/models/calendars_request.py` |
| `CalendarsResponse` | `activecampaign/models/calendars_response.py` |

### client.calendars.list_all_calendar_feeds

- **Route**: `GET /calendars`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_calendar_feeds(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CalendarsResponseListAllCalendarFeeds`
- **Returns (raw)**: `ApiResult[CalendarsResponseListAllCalendarFeeds, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CalendarsResponseListAllCalendarFeeds` | `activecampaign/models/calendars_response_list_all_calendar_feeds.py` |

### client.calendars.list_all_calendar_feeds_1

- **Route**: `GET /calendars/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_calendar_feeds_1(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CalendarsResponseListAllCalendarFeeds1`
- **Returns (raw)**: `ApiResult[CalendarsResponseListAllCalendarFeeds1, ListAllCalendarFeeds1ErrorBody]`
- **Error**: `ListAllCalendarFeeds1ErrorBody` — **Case A (typed)**
- **Error arms**: `Calendars404ErrorListAllCalendarFeeds1` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CalendarsResponseListAllCalendarFeeds1` | `activecampaign/models/calendars_response_list_all_calendar_feeds1.py` |
| `ListAllCalendarFeeds1ErrorBody` | `activecampaign/errors/list_all_calendar_feeds1_error.py` |
| `Calendars404ErrorListAllCalendarFeeds1` | `activecampaign/models/calendars404_error_list_all_calendar_feeds1.py` |

### client.calendars.remove_a_calendar_feed

- **Route**: `DELETE /calendars/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def remove_a_calendar_feed(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.calendars.update_a_calendar_feed

- **Route**: `PUT /calendars/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_calendar_feed(id_: int, *, body: CalendarsRequestUpdateACalendarFeed | CalendarsRequestUpdateACalendarFeedDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `CalendarsResponse`
- **Returns (raw)**: `ApiResult[CalendarsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CalendarsRequestUpdateACalendarFeed` | `activecampaign/models/calendars_request_update_a_calendar_feed.py` |
| `CalendarsRequestUpdateACalendarFeedDict` | `activecampaign/models/calendars_request_update_a_calendar_feed.py` |
| `CalendarsResponse` | `activecampaign/models/calendars_response.py` |

