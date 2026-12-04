<!-- Generated file — do not edit; regenerated with the SDK. -->

# Credits — operations

Accessor: `client.credits` · Source: `activecampaign/apis/credits.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.credits.get_sms_credit_data

- **Route**: `GET /sms/credits`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_sms_credit_data(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CreditsResponse`
- **Returns (raw)**: `ApiResult[CreditsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CreditsResponse` | `activecampaign/models/credits_response.py` |

