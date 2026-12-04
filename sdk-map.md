<!-- Generated file — do not edit; regenerated with the SDK. -->

# SDK map — Activecampaign (Python)

> A generated table of contents for this SDK. Consult this map and its sub-pages to learn signatures, error types, and server/auth wiring **by lookup**. Model shapes and enum values are *not* duplicated here — the map names the module declaring each type; read the shape there. Every name is the emitted spelling, so a wrong one fails at import rather than working silently.

|  |  |
| --- | --- |
| SDK display name | Activecampaign |
| Root package | `activecampaign` |
| Distribution name | `activecampaign` |
| Requires | Python 3.10 or later |
| API spec version | `3` |
| Generator | APIMatic |

Staleness check: the API spec version above changes when the SDK is regenerated from a new spec, and the package version is what `pip show` reports for the installed SDK. If a lookup here fails at import, re-read the module named in the row.

All `Source` paths on this map and its sub-pages are relative to the **SDK root** — the directory holding this file and `pyproject.toml` — never to the page that carries them. Open them as-is from the SDK root; if the SDK sits under a subdirectory of a larger repo, prefix that subdirectory.

---

## Getting a client

### Synchronous client

```python
from activecampaign import ActivecampaignClient

client = ActivecampaignClient(
    sec0="YOUR_API_KEY",
    api_token="YOUR_API_KEY",
    partner_api_key="YOUR_API_KEY",
    partner_jwt_bearer_auth="YOUR_BEARER_TOKEN",
    token_auth="YOUR_API_KEY",
)

# TODO: call endpoints here -- see api-reference.md

client.close()
```

Alternatively, scope it — `with ActivecampaignClient(...) as client:` closes the pool on exit.

### Asynchronous client

```python
from asyncio import run

from activecampaign import AsyncActivecampaignClient


async def main() -> None:
    client = AsyncActivecampaignClient(
        sec0="YOUR_API_KEY",
        api_token="YOUR_API_KEY",
        partner_api_key="YOUR_API_KEY",
        partner_jwt_bearer_auth="YOUR_BEARER_TOKEN",
        token_auth="YOUR_API_KEY",
    )
    # TODO: call endpoints here, awaiting each -- see api-reference.md
    await client.aclose()


run(main())
```

Alternatively, scope it — `async with AsyncActivecampaignClient(...) as client:` closes the pool on exit.

`AsyncClient` (`activecampaign/async_client.py`) mirrors `Client` method for method, each endpoint method a coroutine. It takes the same keywords, except that each client accepts only its own transport and — where the **Async Type** column differs — only its own flavour.

`Client` and `AsyncClient` are aliases of `ActivecampaignClient` and `AsyncActivecampaignClient` — the names tracebacks and `repr()` show; all four import from the root.

`close()` / `aclose()` closes the transport even when you supplied one via `custom_http_client=` / `custom_async_http_client=`, and a closed client cannot be reused.

Every API group is a property on the client (e.g. `client.ai`). Every constructor argument is optional and keyword-only. Sources: `activecampaign/client.py`, `activecampaign/async_client.py`:

| Keyword | Sync Type | Async Type | Default |
| --- | --- | --- | --- |
| `server_config` | `ServerConfigOrDict \| None` | `ServerConfigOrDict \| None` | `None` |
| `timeout` | `float` | `float` | `30.0` seconds |
| `retry_options` | `int \| RetryOptionsOrDict \| None` | `int \| RetryOptionsOrDict \| None` | `None` |
| `logging_options` | `LoggingOptionsOrDict \| None` | `LoggingOptionsOrDict \| None` | `None` |
| `hooks` | `Sequence[SdkHook] \| SdkHooksDict \| None` | `Sequence[AsyncSdkHook] \| AsyncSdkHooksDict \| None` | `None` |
| `custom_http_client` | `HttpClient \| None` | — | `None` |
| `custom_async_http_client` | — | `AsyncHttpClient \| None` | `None` |
| `sec0` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |
| `api_token` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |
| `partner_api_key` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |
| `partner_jwt_bearer_auth` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |
| `token_auth` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |

The types those columns name — where each imports from and, for a credentials dict, its keys:

| Type | Import from | Shape |
| --- | --- | --- |
| `ServerConfigOrDict` | `activecampaign.server` | keys as the Servers & auth tables read |
| `RetryOptionsOrDict` | `activecampaign.core` | a retry count, `RetryOptions`, or a dict: `max_retries: int` · `initial_delay: float` · `backoff_factor: float` · `max_delay: float` · `max_jitter: float` · `status_codes_to_retry: frozenset[int]` · `http_methods_to_retry: frozenset[HttpMethod]` |
| `LoggingOptionsOrDict` | `activecampaign.core` | `LoggingOptions` or a dict: `log_request_headers: bool` · `log_response_headers: bool` · `log_request_body: bool` · `body_size_limit: int` · `redaction_placeholder: str` · `unmask_headers: AbstractSet[str]` · `mask_headers: AbstractSet[str]` · `mask_keys: AbstractSet[str]` |
| `SdkHook` | `activecampaign.core` | protocol — `before_request(request: HttpRequest, context: HookContext) -> HttpRequest` · `after_response(response: HttpResponse, context: HookContext) -> HttpResponse`; subclass it and override either, or pass plain functions as an `SdkHooksDict` |
| `SdkHooksDict` | `activecampaign.core` | dict — `on_request`: functions `(HttpRequest, HookContext) -> HttpRequest` · `on_response`: functions `(HttpResponse, HookContext) -> HttpResponse`; both optional, the `on_request` ones run first, any other key is ignored |
| `HttpClient` | `activecampaign.core` | protocol — `send(request: HttpRequest) -> HttpResponse` · `close()`; `send` returns once the head has arrived and never reads the body, and raises `SdkConnectionError` (from `core`; `SdkTimeoutError` for a timeout) when no response arrives, as the response's reads do for a body they cannot deliver, naming the call as `request.method` and `safe_url(request.url)` — anything else it raises is never retried |
| `Callable` | `activecampaign.core` | — |
| `AsyncSdkHook` | `activecampaign.core` | protocol — the same two methods as `async def`, taking `AsyncHookContext` and `AsyncHttpResponse`; `async def` functions go in an `AsyncSdkHooksDict` |
| `AsyncSdkHooksDict` | `activecampaign.core` | dict — the same two keys, each function `async def`, taking `AsyncHookContext` and, for a response, `AsyncHttpResponse` |
| `AsyncHttpClient` | `activecampaign.core` | protocol — `async send(request: HttpRequest) -> AsyncHttpResponse` · `async aclose()`; the same obligation, awaited |
| `Awaitable` | `activecampaign.core` | — |

### Retries — on by default

`retry_options` left at `None` applies the default `RetryOptions` policy below, so an unconfigured client **retries**: a request whose method is in `http_methods_to_retry` is sent again when it gets a status in `status_codes_to_retry`, or no response at all, and the last outcome reaches you only once its retries are spent. A body that cannot be re-sent byte for byte — a streamed file upload — is never retried. `retry_options=0` (or `{"max_retries": 0}`) turns retrying off; a bare count sets `max_retries` and leaves every other field at its default.

`RetryOptions` fields (source: `activecampaign/core/retries.py`). Pass only the fields you change; each one left out takes its default:

| Field | Type | Default |
| --- | --- | --- |
| `max_retries` | `int` | `3` |
| `initial_delay` | `float` (seconds) | `1.0` |
| `backoff_factor` | `float` | `2.0` |
| `max_delay` | `float` (seconds) | `60.0` |
| `max_jitter` | `float` (seconds) | `0.5` |
| `status_codes_to_retry` | `frozenset[int]` | `frozenset({408, 429, 500, 502, 503, 504})` |
| `http_methods_to_retry` | `frozenset[HttpMethod]` | `frozenset({"GET", "HEAD", "PUT", "OPTIONS"})` |

The wait before retry *n* is `initial_delay × backoff_factor^(n−1)` plus up to `max_jitter` of random delay, the sum capped at `max_delay`; a `Retry-After` header replaces it, trimmed to `max_delay`.

A single call overrides two of these through `request_options` (`activecampaign/core/request_options.py`): `max_retries` and `status_codes_to_retry`, each merged over the client's policy field by field — `request_options={"max_retries": 0}` turns retrying off for that one call and leaves every other call alone.

### Logging — off by default

Every HTTP exchange is written through the standard `logging` module under the `activecampaign` logger, and the SDK configures nothing itself. Set that logger's level to turn it on: INFO writes the request line and a 2xx response line, WARNING a non-2xx response line and each retry, ERROR a call that ends in an exception, and DEBUG the header dumps and the request body that the flags below turn on. Or set `ACTIVECAMPAIGN_LOG=info|debug` before the process starts: it sets the level, turns the three flags on for `debug`, and adds a stderr handler only where nothing listens.

`LoggingOptions` fields (source: `activecampaign/core/logging.py`). Pass only the fields you change; each one left out takes its default, and a name set you pass replaces its default:

| Field | Type | Default |
| --- | --- | --- |
| `log_request_headers` | `bool` | `False` |
| `log_response_headers` | `bool` | `False` |
| `log_request_body` | `bool` | `False` |
| `body_size_limit` | `int` (bytes) | `32768` |
| `redaction_placeholder` | `str` | `"REDACTED"` |
| `unmask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_keys` | `AbstractSet[str]` | `frozenset({"sig", "signature", "access_token", "apikey", "api_key", "client_secret", "password", "refresh_token", "code", "assertion", "client_assertion"})` |

A single call is quietened through `request_options` (`activecampaign/core/request_options.py`): `log_level`, a `logging` level constant, is a floor below which that call's records are not written; it never turns a dump or the body on. A header value prints `REDACTED` unless its name is on the runtime's safe list, a query value unless its key is a paging name, and a form field whose key is in `mask_keys` always; a JSON body prints as sent; a response body is never logged.

### Hooks — none by default

A hook is caller code run on every attempt of every request, retries included (source: `activecampaign/core/hooks.py`). `before_request` runs after authentication and before the request line is logged, and returns the request to send: the one it was given, or a `dataclasses.replace` of it. `after_response` runs after the response line and the 401 check and before the retry decision, and returns the response the call acts on. The client's hooks run first, in order, then the call's.

A single call adds hooks through `request_options` (`activecampaign/core/request_options.py`): `hooks`, a list of hooks or an `SdkHooksDict`, appended to the client's and never replacing them. The client keeps the hooks it was given uncopied, so a list changed after construction is read by the next call. On the async client the per-call options are `AsyncRequestOptions`, whose `hooks` are `AsyncSdkHook` or an `AsyncSdkHooksDict`; a hook of the other flavour is a type error, and nothing is checked at run time.

A hook that raises ends the call with that exception, after any open response is closed. The one exception is `SdkConnectionError` raised from `before_request` naming the call, `safe_url(context.url)`: the attempt is retried as a failed send, under the same method and retry-count rules as a transport failure. Raised from `after_response`, it ends the call like any other exception.

---

## Error-handling model (read once — applies to every operation)

Every operation is reached in two response modes:

- **Parsed call.** Returns the decoded payload and raises `ApiError` on an error status, with the decoded body on `.error` and the status on `.status_code`.
- **Raw call.** Reached through `.with_raw_response`; returns `ApiResult` — `Success` or `Failure` — and never raises for an API error. Read `.payload` on a `Success` or `.error` on a `Failure`; both carry `.status_code` and `.headers`.

Everything a call raises derives from `SdkError`, so one `except SdkError` covers any number of calls; every member names the call as `.method` and `.url` and keeps what caused it on `__cause__`. Besides `ApiError`, three members raise in **both** modes: `ResponseDecodeError` for a body its declared type rejects, `SdkConnectionError` for no usable response (`SdkTimeoutError` when it timed out) and `AuthSchemeError` for a credential that could not be applied. `ApiError` and `ResponseDecodeError` are siblings, so `except ApiError` never catches a 2xx that broke its contract.

What `.error` holds is fixed per operation. There are two cases:

- **Case A — typed error.** The operation documents at least one error status, so `activecampaign/errors/` declares a union alias over the bodies those statuses map to — `RawError` is always its last arm, for any undocumented status — and `.error` is annotated with that alias. Narrow it with a `match` class pattern or `isinstance`. The operation blocks name the alias and the status each arm maps from.
- **Case B — raw error.** The operation documents no error status; `.error` is `RawError` (`activecampaign/core/results.py`): `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any`.

Core runtime types (`activecampaign/core/`) — public members with their **declared types**, verbatim from source:

| Type | Public members | Source |
| --- | --- | --- |
| `SdkError` — the root of everything a call raises | `method: HttpMethod` · `url: str` — the path rendered, no query; the cause on `__cause__` | `activecampaign/core/exceptions.py` |
| `ApiError` — raised by every parsed call; `.error` is a Case A alias from `activecampaign/errors/` or `RawError` | `error: E` · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` | `activecampaign/core/exceptions.py` |
| `ResponseDecodeError` — a body its declared type rejects, in both modes | `status_code: int` · `headers: Mapping[str, str]` · `method` · `url` | `activecampaign/core/exceptions.py` |
| `SdkConnectionError` — no usable response, in both modes | `method` · `url`; the HTTP library's exception on `__cause__` | `activecampaign/core/exceptions.py` |
| `SdkTimeoutError` — the `SdkConnectionError` that timed out | `timeout: float` · `method` · `url` | `activecampaign/core/exceptions.py` |
| `AuthSchemeError` — a credential that could not be applied, in both modes | `scheme_failures: tuple[Exception, ...]` · `method` · `url` | `activecampaign/core/exceptions.py` |
| `ApiResult[T, E]` — returned by every raw call; the `Success[T] \| Failure[E]` union | `payload: T` (on `Success`) · `error: E` (on `Failure`) · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` (all four on either) | `activecampaign/core/results.py` |
| `RawError` | `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any` | `activecampaign/core/results.py` |

Typed error bodies (the arms of a Case A alias) are ordinary models — no special handling. The operation's **Type sources** table gives the module that declares each one; read field names, declared types and JSON aliases there, as for any other model.

```python
try:
    client.ai_customization_documents.delete_ai_customizations_documents_delete(1, 1)
except ApiError as e:
    # Case A — typed error: e.error is DeleteAiCustomizationsDocumentsDeleteErrorBody.
    match e.error:
        case ApiErrorResponse():
            # Handle 400.
            print(e.status_code, e.error)
        case RawError():
            # Any other error status.
            print(e.status_code, e.error.text())
except ResponseDecodeError as e:
    # Body rejected by its declared type.
    print(f"{e.status_code}: undecodable body ({type(e.__cause__).__name__})")
except SdkTimeoutError as e:
    # No response, body or next event in time.
    print(f"{e.method} {e.url} timed out after {e.timeout} s")
except SdkConnectionError as e:
    # Refused, dropped, or cut off mid-body.
    print(f"{e.method} {e.url} could not connect: {e.__cause__!r}")
except AuthSchemeError as e:
    # A credential could not be applied; one failure per scheme tried.
    for failure in e.scheme_failures:
        print(f"{e.method} {e.url} unauthenticated: {failure}")
except SdkError as e:
    # A member added later.
    print(e)
except Exception as e:
    # Not a call failure: input refused before sending (ValueError), a handler you wrote raising, or a bug here.
    print(f"not a call failure: {e!r}")
    raise e
```

**Raw (`.with_raw_response`) variants: present on every operation** — the same call returns `ApiResult` instead of raising, with the same body on `Failure.error`. Of **368 operations**, **280 are Case A (typed)** and **88 are Case B (raw)**.

---

## Operations — by controller (55 pages, 368 operations)

Each links to a sub-page with one block per operation, headed by its full accessor path: the HTTP verb and route (for a mock, a raw request or a provider-side log — never reconstruct it from the method name), the sync parsed signature with its required positional parameters, each parameter's role and — where it differs — wire name, both return types, and its error case — **Case A** names the alias and the status each arm maps from, **Case B** names `RawError`. Every block also carries a **Type sources** table — every *generated* type it names, with the module that declares it. A runtime type — a file alias, a date/time or byte converter — is not listed there.

**Each block states what is specific to its operation. Everything below holds for every operation, and blocks never restate it — silence means the default applies.**

| Applies to every operation | Stated where |
| --- | --- |
| **Four spellings, one signature** — the same method name and parameters on `Client` and `AsyncClient`, each also reachable through `.with_raw_response`; the async twin is a coroutine to `await`, with the same return types and error case, and where the **Async Type** column differs, pass the type it names | Getting a client |
| **Parsed raises, raw returns** — `ApiError` versus `ApiResult` | Error-handling model |
| **Case B error is always `RawError`** — also the last arm of every Case A alias, where a block's **Error arms** bullet ends in it | Error-handling model |
| **A trailing `request_options`** — keyword-only and optional, for per-call overrides such as a timeout, extra headers, `max_retries`, `status_codes_to_retry`, `log_level` or `hooks`; every signature ends with it | here (`activecampaign/core/request_options.py`), Retries, Logging, Hooks |
| **Each operation names its own server** — this SDK declares several, so every block carries a **Server** bullet with the server's key in `server_config=` | its block |
| **Parameter names are literal** — signatures are generated code verbatim, and everything behind the bare `*` must be passed by name | here |
| **A parameter's wire name is its Python name** — sent as-is on the path, query string, header or body, unless the block's **Params** bullet carries a wire name beside the role | here |

**The operation's behavioural prose lives on the operation itself**, as the method's docstring in the module named at the top of its page, and again in `api-reference.md` with a per-parameter description and a usage sample. Blocks here give you the contract — names, types, shapes, errors. Where an operation's *semantics* decide what you must pass, that is what the docstring settles; read it there rather than filling it in from memory.

Sub-pages chunk per `###` block: each block is self-contained given the table above, and assumes this page is loaded beside it.

| Controller | Class | Ops | Page |
| --- | --- | --- | --- |
| `client.ai` | `Ai` / `AsyncAi` | 3 | [map/operations/ai.md](map/operations/ai.md) |
| `client.ai_customization_documents` | `AiCustomizationDocuments` / `AsyncAiCustomizationDocuments` | 6 | [map/operations/ai_customization_documents.md](map/operations/ai_customization_documents.md) |
| `client.ai_customization_instructions` | `AiCustomizationInstructions` / `AsyncAiCustomizationInstructions` | 5 | [map/operations/ai_customization_instructions.md](map/operations/ai_customization_instructions.md) |
| `client.ai_customization_profiles` | `AiCustomizationProfiles` / `AsyncAiCustomizationProfiles` | 7 | [map/operations/ai_customization_profiles.md](map/operations/ai_customization_profiles.md) |
| `client.accounts` | `Accounts` / `AsyncAccounts` | 25 | [map/operations/accounts.md](map/operations/accounts.md) |
| `client.addresses` | `Addresses` / `AsyncAddresses` | 7 | [map/operations/addresses.md](map/operations/addresses.md) |
| `client.automations` | `Automations` / `AsyncAutomations` | 3 | [map/operations/automations.md](map/operations/automations.md) |
| `client.branding_api` | `BrandingApi` / `AsyncBrandingApi` | 3 | [map/operations/branding_api.md](map/operations/branding_api.md) |
| `client.broadcasts` | `Broadcasts` / `AsyncBroadcasts` | 6 | [map/operations/broadcasts.md](map/operations/broadcasts.md) |
| `client.bulk_import` | `BulkImport` / `AsyncBulkImport` | 3 | [map/operations/bulk_import.md](map/operations/bulk_import.md) |
| `client.crm_reporting` | `CrmReporting` / `AsyncCrmReporting` | 2 | [map/operations/crm_reporting.md](map/operations/crm_reporting.md) |
| `client.crm_sync` | `CrmSync` / `AsyncCrmSync` | 3 | [map/operations/crm_sync.md](map/operations/crm_sync.md) |
| `client.crm_sync_settings` | `CrmSyncSettings` / `AsyncCrmSyncSettings` | 2 | [map/operations/crm_sync_settings.md](map/operations/crm_sync_settings.md) |
| `client.calendars` | `Calendars` / `AsyncCalendars` | 5 | [map/operations/calendars.md](map/operations/calendars.md) |
| `client.campaigns` | `Campaigns` / `AsyncCampaigns` | 6 | [map/operations/campaigns.md](map/operations/campaigns.md) |
| `client.child_account_snapshots` | `ChildAccountSnapshots` / `AsyncChildAccountSnapshots` | 4 | [map/operations/child_account_snapshots.md](map/operations/child_account_snapshots.md) |
| `client.child_accounts` | `ChildAccounts` / `AsyncChildAccounts` | 3 | [map/operations/child_accounts.md](map/operations/child_accounts.md) |
| `client.contacts` | `Contacts` / `AsyncContacts` | 36 | [map/operations/contacts.md](map/operations/contacts.md) |
| `client.conversations` | `Conversations` / `AsyncConversations` | 3 | [map/operations/conversations.md](map/operations/conversations.md) |
| `client.count_history` | `CountHistory` / `AsyncCountHistory` | 2 | [map/operations/count_history.md](map/operations/count_history.md) |
| `client.credits` | `Credits` / `AsyncCredits` | 1 | [map/operations/credits.md](map/operations/credits.md) |
| `client.custom_objects` | `CustomObjects` / `AsyncCustomObjects` | 13 | [map/operations/custom_objects.md](map/operations/custom_objects.md) |
| `client.deals` | `Deals` / `AsyncDeals` | 47 | [map/operations/deals.md](map/operations/deals.md) |
| `client.ecommerce` | `Ecommerce` / `AsyncEcommerce` | 13 | [map/operations/ecommerce.md](map/operations/ecommerce.md) |
| `client.event` | `Event` / `AsyncEvent` | 1 | [map/operations/event.md](map/operations/event.md) |
| `client.event_tracking_api` | `EventTrackingApi` / `AsyncEventTrackingApi` | 5 | [map/operations/event_tracking_api.md](map/operations/event_tracking_api.md) |
| `client.failures` | `Failures` / `AsyncFailures` | 1 | [map/operations/failures.md](map/operations/failures.md) |
| `client.fields` | `Fields` / `AsyncFields` | 13 | [map/operations/fields.md](map/operations/fields.md) |
| `client.files` | `Files` / `AsyncFiles` | 1 | [map/operations/files.md](map/operations/files.md) |
| `client.flows` | `Flows` / `AsyncFlows` | 5 | [map/operations/flows.md](map/operations/flows.md) |
| `client.forms` | `Forms` / `AsyncForms` | 6 | [map/operations/forms.md](map/operations/forms.md) |
| `client.groups` | `Groups` / `AsyncGroups` | 12 | [map/operations/groups.md](map/operations/groups.md) |
| `client.insight_cards` | `InsightCards` / `AsyncInsightCards` | 2 | [map/operations/insight_cards.md](map/operations/insight_cards.md) |
| `client.lists` | `Lists` / `AsyncLists` | 8 | [map/operations/lists.md](map/operations/lists.md) |
| `client.locales` | `Locales` / `AsyncLocales` | 1 | [map/operations/locales.md](map/operations/locales.md) |
| `client.match_all` | `MatchAll` / `AsyncMatchAll` | 5 | [map/operations/match_all.md](map/operations/match_all.md) |
| `client.match_one` | `MatchOne` / `AsyncMatchOne` | 2 | [map/operations/match_one.md](map/operations/match_one.md) |
| `client.messages` | `Messages` / `AsyncMessages` | 5 | [map/operations/messages.md](map/operations/messages.md) |
| `client.metrics` | `Metrics` / `AsyncMetrics` | 4 | [map/operations/metrics.md](map/operations/metrics.md) |
| `client.most_recent_count_history` | `MostRecentCountHistory` / `AsyncMostRecentCountHistory` | 1 | [map/operations/most_recent_count_history.md](map/operations/most_recent_count_history.md) |
| `client.notes` | `Notes` / `AsyncNotes` | 5 | [map/operations/notes.md](map/operations/notes.md) |
| `client.other` | `Other` / `AsyncOther` | 18 | [map/operations/other.md](map/operations/other.md) |
| `client.personalizations` | `Personalizations` / `AsyncPersonalizations` | 8 | [map/operations/personalizations.md](map/operations/personalizations.md) |
| `client.recipients` | `Recipients` / `AsyncRecipients` | 2 | [map/operations/recipients.md](map/operations/recipients.md) |
| `client.saved_responses` | `SavedResponses` / `AsyncSavedResponses` | 5 | [map/operations/saved_responses.md](map/operations/saved_responses.md) |
| `client.saved_segment_summaries` | `SavedSegmentSummaries` / `AsyncSavedSegmentSummaries` | 2 | [map/operations/saved_segment_summaries.md](map/operations/saved_segment_summaries.md) |
| `client.scores` | `Scores` / `AsyncScores` | 2 | [map/operations/scores.md](map/operations/scores.md) |
| `client.segments` | `Segments` / `AsyncSegments` | 6 | [map/operations/segments.md](map/operations/segments.md) |
| `client.site_tracking_api` | `SiteTrackingApi` / `AsyncSiteTrackingApi` | 3 | [map/operations/site_tracking_api.md](map/operations/site_tracking_api.md) |
| `client.tags` | `Tags` / `AsyncTags` | 5 | [map/operations/tags.md](map/operations/tags.md) |
| `client.tasks` | `Tasks` / `AsyncTasks` | 11 | [map/operations/tasks.md](map/operations/tasks.md) |
| `client.template_api` | `TemplateApi` / `AsyncTemplateApi` | 1 | [map/operations/template_api.md](map/operations/template_api.md) |
| `client.templates` | `Templates` / `AsyncTemplates` | 6 | [map/operations/templates.md](map/operations/templates.md) |
| `client.users` | `Users` / `AsyncUsers` | 8 | [map/operations/users.md](map/operations/users.md) |
| `client.webhooks_api` | `WebhooksApi` / `AsyncWebhooksApi` | 6 | [map/operations/webhooks_api.md](map/operations/webhooks_api.md) |

---

## Models — where they live, how to build them

**Shapes live only in the source.** Every module under `activecampaign/models/` declares one type plus its input companion, and every module under `activecampaign/errors/` one alias plus the mapper that builds it; no two share a name. Take a type's module from the operation's **Type sources** table. When no retrieved chunk names it, the module is the type name in snake_case under the kind's directory below (`AiBroadcastRequest` ↔ `ai_broadcast_request.py`; an error alias drops its `Body` suffix: `AddCustomFieldToFieldGroupErrorBody` ↔ `add_custom_field_to_field_group_error.py`). Never grep for a type.

| Group | Count | Directory (module = `<type_name>.py`) |
| --- | --- | --- |
| Models (`SdkBaseModel` pydantic classes) | 1085 | `activecampaign/models/` |
| Enums (`Enum` over `str` / `int`) — Python member names + wire values | 89 | `activecampaign/models/enums/` |
| Unions (plain) — `TypeAlias` over the arms | 26 | `activecampaign/models/unions/` |
| Error aliases (one per Case A operation) | 280 | `activecampaign/errors/` |

Conventions: a model is a `SdkBaseModel` (pydantic) class; a field whose wire name differs from its Python name carries it as `Field(alias=…)` (`request_id` ↔ `"requestId"`) — read the alias off the field rather than deriving it. An omittable field is annotated `Optional[T]` and defaults to `UNSET`, and one that may also be explicitly null is `OptionalNullable[T]`; both come from `core` and neither is `typing.Optional` — there is no `None` arm unless the spec declared the property nullable, so passing `None` to the first is a type error rather than a value that serializes.

Every model, enum and union also has an **input companion**, exported beside it from the same package (`AiBroadcastRequest` ↔ `AiBroadcastRequestDict`). Wherever a signature names the companion you may pass either the model instance or a plain dict with the same keys, whichever reads better at the call site. An enum is a real `Enum` subclass over `str` / `int`; its companion is spelled `<Name>OrStr` or `<Name>OrInt` (`ActionRequestMethodEnum` ↔ `ActionRequestMethodEnumOrStr`) and additionally accepts a wire value this SDK version does not know. A union is a `TypeAlias` over its arms, ending in `Unknown`: a value this SDK version does not know, kept as it arrived in `.root` and sent back unchanged. An untagged one takes the first arm, in the order listed, that accepts the value.

Import paths by content type (`from <package> import <Name>`):

| Contents | Import from |
| --- | --- |
| Client (root) | `activecampaign` |
| Operation controllers | `activecampaign.apis` |
| Models | `activecampaign.models` |
| Enums | `activecampaign.models.enums` |
| Unions | `activecampaign.models.unions`, `activecampaign.models` |
| Error aliases | `activecampaign.errors` |
| Core runtime (`SdkError`, `ApiError`, `ApiResult`, `RawError`, …) | `activecampaign.core` |

---

## Servers & auth

**API key (header `Api-Token`).** Pass `sec0="<api_key>"`, or a function returning it; sent as the `Api-Token` request header. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `ACTIVECAMPAIGN_SEC0`.

**API key (header `Api-Token`).** Pass `api_token="<api_key>"`, or a function returning it; sent as the `Api-Token` request header. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `ACTIVECAMPAIGN_API_TOKEN`.

**API key (header `api-key`).** Pass `partner_api_key="<api_key>"`, or a function returning it; sent as the `api-key` request header. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `ACTIVECAMPAIGN_PARTNER_API_KEY`.

**Bearer token.** Pass `partner_jwt_bearer_auth="<token>"`, or a function returning it. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `ACTIVECAMPAIGN_PARTNER_JWT_BEARER_AUTH`.

**API key (header `Token`).** Pass `token_auth="<api_key>"`, or a function returning it; sent as the `Token` request header. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `ACTIVECAMPAIGN_TOKEN_AUTH`.

Operation blocks name their scheme in an **Auth** bullet; an operation whose spec declares no scheme carries no such bullet.

- `AND` — every scheme listed must be configured for the call to succeed.
- `OR` — any one of the schemes listed can be used; the first one you configured is the one sent, in the order listed.

A credential an operation requires but you did not configure fails that call with `AuthSchemeError` before anything is sent, naming the missing keyword; it is never sent anonymously. A keyword left unset in code is read from its environment variables once, when the client is built; a blank variable counts as unset, and a credentials object is read only when every member it requires is set. A `401` to a token the SDK issued drops that token and re-sends the call once with a fresh one; a `401` to a Basic, bearer or API-key credential is returned as it is.

**One environment.** The spec declares a single environment, so no `environment` keyword exists and there is nothing to select.

**6 servers.** Base-URL templates and override points (`activecampaign/server/server_config.py`):

| Server | Base URL | Override point |
| --- | --- | --- |
| `default` | `https://{yourAccountName}.api-us1.com/api/3` | `{"default": {"base_url": …}}` |
| `default_partners_ai_customization_documents_api` | `https://agency-partner-hub-web.global-aws-use1-p.app-us1.com/` | `{"default_partners_ai_customization_documents_api": {"base_url": …}}` |
| `default_whats_app_conversations_api` | `https://{youraccountname}.api-us1.com/api/3` | `{"default_whats_app_conversations_api": {"base_url": …}}` |
| `default_segments_count_history_api` | `https://{yourAccountName}.api-us1.com` | `{"default_segments_count_history_api": {"base_url": …}}` |
| `default_trackcmp_event_api` | `https://trackcmp.net` | `{"default_trackcmp_event_api": {"base_url": …}}` |
| `default_v2_template_api` | `https://{youraccountname}.api-us1.com/api/2` | `{"default_v2_template_api": {"base_url": …}}` |

`default` template variables: `{yourAccountName}` defaults to `"yourAccountName"` — override `{"default": {"your_account_name": …}}`.

`default_whats_app_conversations_api` template variables: `{youraccountname}` defaults to `"youraccountnameDefaultValue"` — override `{"default_whats_app_conversations_api": {"youraccountname": …}}`.

`default_segments_count_history_api` template variables: `{yourAccountName}` defaults to `"yourAccountName"` — override `{"default_segments_count_history_api": {"your_account_name": …}}`.

`default_v2_template_api` template variables: `{youraccountname}` defaults to `"youraccountname"` — override `{"default_v2_template_api": {"youraccountname": …}}`.

Override any of these by passing `server_config=` a dict nested exactly as the columns above read — `{"default": {"base_url": …}}` — with each row's variables sitting beside its `base_url`.

