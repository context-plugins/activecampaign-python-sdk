<!-- Generated file — do not edit; regenerated with the SDK. -->

# Automations — operations

Accessor: `client.automations` · Source: `activecampaign/apis/automations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.automations.get_automations_by_id

- **Route**: `GET /automations/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_automations_by_id(*, id_: str = "ID of the automation to be retrieved", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AutomationsResponseGetAutomationsById`
- **Returns (raw)**: `ApiResult[AutomationsResponseGetAutomationsById, GetAutomationsByIdErrorBody]`
- **Error**: `GetAutomationsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomationsResponseGetAutomationsById` | `activecampaign/models/automations_response_get_automations_by_id.py` |
| `GetAutomationsByIdErrorBody` | `activecampaign/errors/get_automations_by_id_error.py` |

### client.automations.get_automations_1

- **Route**: `GET /automations/{automationId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_automations_1(*, automation_id: str = "Id of the automation to be retrieved", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `automation_id` — path `automationId`
- **Returns (parsed)**: `AutomationsResponse`
- **Returns (raw)**: `ApiResult[AutomationsResponse, GetAutomations1ErrorBody]`
- **Error**: `GetAutomations1ErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomationsResponse` | `activecampaign/models/automations_response.py` |
| `GetAutomations1ErrorBody` | `activecampaign/errors/get_automations1_error.py` |

### client.automations.list_all_automations

- **Route**: `GET /automations`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_automations(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AutomationsResponse`
- **Returns (raw)**: `ApiResult[AutomationsResponse, ListAllAutomationsErrorBody]`
- **Error**: `ListAllAutomationsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomationsResponse` | `activecampaign/models/automations_response.py` |
| `ListAllAutomationsErrorBody` | `activecampaign/errors/list_all_automations_error.py` |

