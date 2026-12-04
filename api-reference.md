# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [ActivecampaignClient](activecampaign/client.py)

## Ai

> Source: [Ai](activecampaign/apis/ai.py)

<details>
<summary><code>def create_ai_broadcast(body: AiBroadcastRequest | AiBroadcastRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> AiBroadcastResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a broadcast using AI based on prompt and tone

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai.create_ai_broadcast(
        AiBroadcastRequest(
            source=SourceActiveCampaignSmsBroadcastAiApi.AI_INDEX,
            prompt="some example string",
            tone="some example string",
        ),
    )
    # TODO: Handle 'response' of type AiBroadcastResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ai.create_ai_broadcast(
        AiBroadcastRequest(
            source=SourceActiveCampaignSmsBroadcastAiApi.AI_INDEX,
            prompt="some example string",
            tone="some example string",
        ),
    )
    # TODO: Handle 'response' of type AiBroadcastResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AiBroadcastRequest](activecampaign/models/ai_broadcast_request.py) \| [AiBroadcastRequestDict](activecampaign/models/ai_broadcast_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AiBroadcastResponse](activecampaign/models/ai_broadcast_response.py)</code> -- AI broadcast request initiated

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_broadcast_status(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> AiBroadcastStatus</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current status of the AI process execution

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai.get_ai_broadcast_status("some example string")
    # TODO: Handle 'response' of type AiBroadcastStatus
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ai.get_ai_broadcast_status("some example string")
    # TODO: Handle 'response' of type AiBroadcastStatus
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Request ID from AI broadcast creation |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AiBroadcastStatus](activecampaign/models/ai_broadcast_status.py)</code> -- Status retrieved successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ai_broadcast(body: AiBroadcastUpdateRequest | AiBroadcastUpdateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> AiBroadcastResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing broadcast using AI

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai.update_ai_broadcast(
        AiBroadcastUpdateRequest(
            source=SourceActiveCampaignSmsBroadcastAiApi.AI_INDEX,
            prompt="some example string",
            tone="some example string",
            broadcast_id=1,
        ),
    )
    # TODO: Handle 'response' of type AiBroadcastResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ai.update_ai_broadcast(
        AiBroadcastUpdateRequest(
            source=SourceActiveCampaignSmsBroadcastAiApi.AI_INDEX,
            prompt="some example string",
            tone="some example string",
            broadcast_id=1,
        ),
    )
    # TODO: Handle 'response' of type AiBroadcastResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AiBroadcastUpdateRequest](activecampaign/models/ai_broadcast_update_request.py) \| [AiBroadcastUpdateRequestDict](activecampaign/models/ai_broadcast_update_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AiBroadcastResponse](activecampaign/models/ai_broadcast_response.py)</code> -- AI broadcast update request initiated

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## AiCustomizationDocuments

> Source: [AiCustomizationDocuments](activecampaign/apis/ai_customization_documents.py)

<details>
<summary><code>def delete_ai_customizations_documents_delete(profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.ai_customization_documents.delete_ai_customizations_documents_delete(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAiCustomizationsDocumentsDeleteErrorBody
```

**Async**

```python
try:
    await async_client.ai_customization_documents.delete_ai_customizations_documents_delete(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAiCustomizationsDocumentsDeleteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>document_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAiCustomizationsDocumentsDeleteErrorBody](activecampaign/errors/delete_ai_customizations_documents_delete_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_customizations_documents_download(profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None) -> DocumentDownloadUrlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_documents.get_ai_customizations_documents_download(1, 1)
    # TODO: Handle 'response' of type DocumentDownloadUrlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsDocumentsDownloadErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_documents.get_ai_customizations_documents_download(1, 1)
    # TODO: Handle 'response' of type DocumentDownloadUrlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsDocumentsDownloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>document_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DocumentDownloadUrlResponse](activecampaign/models/document_download_url_response.py)</code> -- Presigned S3 URL for downloading the document file

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAiCustomizationsDocumentsDownloadErrorBody](activecampaign/errors/get_ai_customizations_documents_download_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_customizations_documents_get(profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ProfileDocumentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_documents.get_ai_customizations_documents_get(1, 1)
    # TODO: Handle 'response' of type ProfileDocumentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsDocumentsGetErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_documents.get_ai_customizations_documents_get(1, 1)
    # TODO: Handle 'response' of type ProfileDocumentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsDocumentsGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>document_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ProfileDocumentResponse](activecampaign/models/profile_document_response.py)</code> -- Document details

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAiCustomizationsDocumentsGetErrorBody](activecampaign/errors/get_ai_customizations_documents_get_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_customizations_documents_list(profile_id: int, *, page: int | None = 1, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ProfileDocumentListResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_documents.get_ai_customizations_documents_list(1)
    # TODO: Handle 'response' of type ProfileDocumentListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsDocumentsListErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_documents.get_ai_customizations_documents_list(1)
    # TODO: Handle 'response' of type ProfileDocumentListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsDocumentsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ProfileDocumentListResponse](activecampaign/models/profile_document_list_response.py)</code> -- Paginated list of documents for the profile

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAiCustomizationsDocumentsListErrorBody](activecampaign/errors/get_ai_customizations_documents_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_ai_customizations_documents_update(profile_id: int, document_id: int, body: UpdateDocumentRequest | UpdateDocumentRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ProfileDocumentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_documents.patch_ai_customizations_documents_update(
        1, 1, UpdateDocumentRequest(is_enabled=True)
    )
    # TODO: Handle 'response' of type ProfileDocumentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAiCustomizationsDocumentsUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_documents.patch_ai_customizations_documents_update(
        1, 1, UpdateDocumentRequest(is_enabled=True)
    )
    # TODO: Handle 'response' of type ProfileDocumentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAiCustomizationsDocumentsUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>document_id</code> | <code>int</code> | Value sent with the request. |
| <code>body</code> | <code>[UpdateDocumentRequest](activecampaign/models/update_document_request.py) \| [UpdateDocumentRequestDict](activecampaign/models/update_document_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ProfileDocumentResponse](activecampaign/models/profile_document_response.py)</code> -- Updated document details

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PatchAiCustomizationsDocumentsUpdateErrorBody](activecampaign/errors/patch_ai_customizations_documents_update_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| 404, 422 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_ai_customizations_documents_upload(profile_id: str, file: FileInput, *, description: str | None = None, tags: list[TagModelOrStr] | None = None, request_options: RequestOptionsOrDict | None = None) -> ProfileDocumentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_documents.post_ai_customizations_documents_upload(
        "some example string", Path("path/to/file.bin"), description="Product knowledge base for AI context"
    )
    # TODO: Handle 'response' of type ProfileDocumentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAiCustomizationsDocumentsUploadErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_documents.post_ai_customizations_documents_upload(
        "some example string", Path("path/to/file.bin"), description="Product knowledge base for AI context"
    )
    # TODO: Handle 'response' of type ProfileDocumentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAiCustomizationsDocumentsUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>str</code> | Value sent with the request. |
| <code>file</code> | <code>FileInput</code> | Value sent with the request. |
| <code>description</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>tags</code> | <code>list&#91;[TagModelOrStr](activecampaign/models/enums/tag_model.py)&#93; \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ProfileDocumentResponse](activecampaign/models/profile_document_response.py)</code> -- Document uploaded and revision created with extraction pending

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PostAiCustomizationsDocumentsUploadErrorBody](activecampaign/errors/post_ai_customizations_documents_upload_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| 404, 422 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AiCustomizationInstructions

> Source: [AiCustomizationInstructions](activecampaign/apis/ai_customization_instructions.py)

<details>
<summary><code>def delete_ai_customizations_instructions_delete(profile_id: int, instruction_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.ai_customization_instructions.delete_ai_customizations_instructions_delete(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAiCustomizationsInstructionsDeleteErrorBody
```

**Async**

```python
try:
    await async_client.ai_customization_instructions.delete_ai_customizations_instructions_delete(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAiCustomizationsInstructionsDeleteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>instruction_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAiCustomizationsInstructionsDeleteErrorBody](activecampaign/errors/delete_ai_customizations_instructions_delete_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_customizations_instructions_get(profile_id: int, instruction_id: int, *, request_options: RequestOptionsOrDict | None = None) -> CustomInstructionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_instructions.get_ai_customizations_instructions_get(1, 1)
    # TODO: Handle 'response' of type CustomInstructionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsInstructionsGetErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_instructions.get_ai_customizations_instructions_get(1, 1)
    # TODO: Handle 'response' of type CustomInstructionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsInstructionsGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>instruction_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomInstructionResponse](activecampaign/models/custom_instruction_response.py)</code> -- Custom instruction details

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAiCustomizationsInstructionsGetErrorBody](activecampaign/errors/get_ai_customizations_instructions_get_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_customizations_instructions_list(profile_id: int, *, request_options: RequestOptionsOrDict | None = None) -> CustomInstructionListResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_instructions.get_ai_customizations_instructions_list(1)
    # TODO: Handle 'response' of type CustomInstructionListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsInstructionsListErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_instructions.get_ai_customizations_instructions_list(1)
    # TODO: Handle 'response' of type CustomInstructionListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsInstructionsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomInstructionListResponse](activecampaign/models/custom_instruction_list_response.py)</code> -- List of custom instructions for the profile

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAiCustomizationsInstructionsListErrorBody](activecampaign/errors/get_ai_customizations_instructions_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_ai_customizations_instructions_update(profile_id: int, instruction_id: int, body: UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict, *, request_options: RequestOptionsOrDict | None = None) -> CustomInstructionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_instructions.patch_ai_customizations_instructions_update(
        1,
        1,
        UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateWithCustomInstruction(
            custom_instruction="some example string", is_enabled=True
        ),
    )
    # TODO: Handle 'response' of type CustomInstructionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAiCustomizationsInstructionsUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_instructions.patch_ai_customizations_instructions_update(
        1,
        1,
        UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateWithCustomInstruction(
            custom_instruction="some example string", is_enabled=True
        ),
    )
    # TODO: Handle 'response' of type CustomInstructionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAiCustomizationsInstructionsUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>instruction_id</code> | <code>int</code> | Value sent with the request. |
| <code>body</code> | <code>[UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf](activecampaign/models/unions/update_custom_instruction_request_patch_ai_customizations_instructions_update_one_of.py) \| [UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict](activecampaign/models/unions/update_custom_instruction_request_patch_ai_customizations_instructions_update_one_of.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomInstructionResponse](activecampaign/models/custom_instruction_response.py)</code> -- Profile details

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PatchAiCustomizationsInstructionsUpdateErrorBody](activecampaign/errors/patch_ai_customizations_instructions_update_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_ai_customizations_instructions_create(profile_id: int, body: CreateCustomInstructionRequest | CreateCustomInstructionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> CreateCustomInstructionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_instructions.post_ai_customizations_instructions_create(
        1, CreateCustomInstructionRequest(custom_instruction="some example string")
    )
    # TODO: Handle 'response' of type CreateCustomInstructionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAiCustomizationsInstructionsCreateErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_instructions.post_ai_customizations_instructions_create(
        1, CreateCustomInstructionRequest(custom_instruction="some example string")
    )
    # TODO: Handle 'response' of type CreateCustomInstructionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAiCustomizationsInstructionsCreateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profile_id</code> | <code>int</code> | Value sent with the request. |
| <code>body</code> | <code>[CreateCustomInstructionRequest](activecampaign/models/create_custom_instruction_request.py) \| [CreateCustomInstructionRequestDict](activecampaign/models/create_custom_instruction_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateCustomInstructionResponse](activecampaign/models/create_custom_instruction_response.py)</code> -- Custom instruction created successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PostAiCustomizationsInstructionsCreateErrorBody](activecampaign/errors/post_ai_customizations_instructions_create_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AiCustomizationProfiles

> Source: [AiCustomizationProfiles](activecampaign/apis/ai_customization_profiles.py)

<details>
<summary><code>def delete_ai_customizations_profiles_delete(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.ai_customization_profiles.delete_ai_customizations_profiles_delete(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAiCustomizationsProfilesDeleteErrorBody
```

**Async**

```python
try:
    await async_client.ai_customization_profiles.delete_ai_customizations_profiles_delete(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAiCustomizationsProfilesDeleteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAiCustomizationsProfilesDeleteErrorBody](activecampaign/errors/delete_ai_customizations_profiles_delete_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_customizations_profiles_get(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ProfileResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_profiles.get_ai_customizations_profiles_get(1)
    # TODO: Handle 'response' of type ProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsProfilesGetErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_profiles.get_ai_customizations_profiles_get(1)
    # TODO: Handle 'response' of type ProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsProfilesGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ProfileResponse](activecampaign/models/profile_response.py)</code> -- Profile details

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAiCustomizationsProfilesGetErrorBody](activecampaign/errors/get_ai_customizations_profiles_get_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_customizations_profiles_get_by_child_account(child_account_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiAiCustomizationsV1ProfilesChildAccountsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_profiles.get_ai_customizations_profiles_get_by_child_account(1)
    # TODO: Handle 'response' of type ApiAiCustomizationsV1ProfilesChildAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsProfilesGetByChildAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_profiles.get_ai_customizations_profiles_get_by_child_account(1)
    # TODO: Handle 'response' of type ApiAiCustomizationsV1ProfilesChildAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsProfilesGetByChildAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>child_account_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiAiCustomizationsV1ProfilesChildAccountsResponse](activecampaign/models/api_ai_customizations_v1_profiles_child_accounts_response.py)</code> -- AI customization profile assigned to the child account, or null when none is assigned (or the account does not belong to the reseller).

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAiCustomizationsProfilesGetByChildAccountErrorBody](activecampaign/errors/get_ai_customizations_profiles_get_by_child_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ai_customizations_profiles_list(*, request_options: RequestOptionsOrDict | None = None) -> ProfileListResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_profiles.get_ai_customizations_profiles_list()
    # TODO: Handle 'response' of type ProfileListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsProfilesListErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_profiles.get_ai_customizations_profiles_list()
    # TODO: Handle 'response' of type ProfileListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAiCustomizationsProfilesListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ProfileListResponse](activecampaign/models/profile_list_response.py)</code> -- Profile details

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAiCustomizationsProfilesListErrorBody](activecampaign/errors/get_ai_customizations_profiles_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_ai_customizations_profiles_assign_accounts(id_: int, body: AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.ai_customization_profiles.patch_ai_customizations_profiles_assign_accounts(
        1, AssignAccountsToProfileRequest(account_ids=[1])
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAiCustomizationsProfilesAssignAccountsErrorBody
```

**Async**

```python
try:
    await async_client.ai_customization_profiles.patch_ai_customizations_profiles_assign_accounts(
        1, AssignAccountsToProfileRequest(account_ids=[1])
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAiCustomizationsProfilesAssignAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Value sent with the request. |
| <code>body</code> | <code>[AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf](activecampaign/models/unions/assign_accounts_to_profile_request_patch_ai_customizations_profiles_assign_accounts_one_of.py) \| [AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict](activecampaign/models/unions/assign_accounts_to_profile_request_patch_ai_customizations_profiles_assign_accounts_one_of.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PatchAiCustomizationsProfilesAssignAccountsErrorBody](activecampaign/errors/patch_ai_customizations_profiles_assign_accounts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_ai_customizations_profiles_update(id_: int, body: UpdateProfileRequest | UpdateProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ProfileResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_profiles.patch_ai_customizations_profiles_update(
        1, UpdateProfileRequest(name="some example string")
    )
    # TODO: Handle 'response' of type ProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAiCustomizationsProfilesUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_profiles.patch_ai_customizations_profiles_update(
        1, UpdateProfileRequest(name="some example string")
    )
    # TODO: Handle 'response' of type ProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchAiCustomizationsProfilesUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Value sent with the request. |
| <code>body</code> | <code>[UpdateProfileRequest](activecampaign/models/update_profile_request.py) \| [UpdateProfileRequestDict](activecampaign/models/update_profile_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ProfileResponse](activecampaign/models/profile_response.py)</code> -- Profile updated successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PatchAiCustomizationsProfilesUpdateErrorBody](activecampaign/errors/patch_ai_customizations_profiles_update_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_ai_customizations_profiles_create(body: CreateProfileRequest | CreateProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> CreateProfileResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ai_customization_profiles.post_ai_customizations_profiles_create(
        CreateProfileRequest(name="some example string")
    )
    # TODO: Handle 'response' of type CreateProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAiCustomizationsProfilesCreateErrorBody
```

**Async**

```python
try:
    response = await async_client.ai_customization_profiles.post_ai_customizations_profiles_create(
        CreateProfileRequest(name="some example string")
    )
    # TODO: Handle 'response' of type CreateProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostAiCustomizationsProfilesCreateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateProfileRequest](activecampaign/models/create_profile_request.py) \| [CreateProfileRequestDict](activecampaign/models/create_profile_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateProfileResponse](activecampaign/models/create_profile_response.py)</code> -- Profile details

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PostAiCustomizationsProfilesCreateErrorBody](activecampaign/errors/post_ai_customizations_profiles_create_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Accounts

> Source: [Accounts](activecampaign/apis/accounts.py)

<details>
<summary><code>def bulk_create_a_custom_account_field_value(*, body: AccountCustomFieldDataBulkCreateRequest | AccountCustomFieldDataBulkCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldDataBulkCreateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.bulk_create_a_custom_account_field_value()
    # TODO: Handle 'response' of type AccountCustomFieldDataBulkCreateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.bulk_create_a_custom_account_field_value()
    # TODO: Handle 'response' of type AccountCustomFieldDataBulkCreateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountCustomFieldDataBulkCreateRequest](activecampaign/models/account_custom_field_data_bulk_create_request.py) \| [AccountCustomFieldDataBulkCreateRequestDict](activecampaign/models/account_custom_field_data_bulk_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldDataBulkCreateResponse](activecampaign/models/account_custom_field_data_bulk_create_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_delete_accounts(*, ids: int | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountsBulkDeleteResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.bulk_delete_accounts()
    # TODO: Handle 'response' of type AccountsBulkDeleteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BulkDeleteAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.bulk_delete_accounts()
    # TODO: Handle 'response' of type AccountsBulkDeleteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BulkDeleteAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ids</code> | <code>int \| None</code> | An integer id of the account to be deleted<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountsBulkDeleteResponse](activecampaign/models/accounts_bulk_delete_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[BulkDeleteAccountsErrorBody](activecampaign/errors/bulk_delete_accounts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_update_a_custom_account_field_value(*, body: AccountCustomFieldDataBulkUpdateRequest | AccountCustomFieldDataBulkUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldDataBulkUpdateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.bulk_update_a_custom_account_field_value()
    # TODO: Handle 'response' of type AccountCustomFieldDataBulkUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.bulk_update_a_custom_account_field_value()
    # TODO: Handle 'response' of type AccountCustomFieldDataBulkUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountCustomFieldDataBulkUpdateRequest](activecampaign/models/account_custom_field_data_bulk_update_request.py) \| [AccountCustomFieldDataBulkUpdateRequestDict](activecampaign/models/account_custom_field_data_bulk_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldDataBulkUpdateResponse](activecampaign/models/account_custom_field_data_bulk_update_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_custom_field_value(*, body: AccountCustomFieldDataRequest | AccountCustomFieldDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldDataResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.create_a_custom_field_value(
        body=AccountCustomFieldDataRequest(
            account_custom_field_datum=AccountCustomFieldDatum(
                customer_account_id=2, custom_field_id=2, field_value="||option 1||option 2||option 3||"
            ),
        ),
    )
    # TODO: Handle 'response' of type AccountCustomFieldDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.create_a_custom_field_value(
        body=AccountCustomFieldDataRequest(
            account_custom_field_datum=AccountCustomFieldDatum(
                customer_account_id=2, custom_field_id=2, field_value="||option 1||option 2||option 3||"
            ),
        ),
    )
    # TODO: Handle 'response' of type AccountCustomFieldDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountCustomFieldDataRequest](activecampaign/models/account_custom_field_data_request.py) \| [AccountCustomFieldDataRequestDict](activecampaign/models/account_custom_field_data_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldDataResponse](activecampaign/models/account_custom_field_data_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_customfieldmeta(*, body: AccountCustomFieldMetaRequest | AccountCustomFieldMetaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldMetaResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.create_a_customfieldmeta()
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateACustomfieldmetaErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.create_a_customfieldmeta()
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateACustomfieldmetaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountCustomFieldMetaRequest](activecampaign/models/account_custom_field_meta_request.py) \| [AccountCustomFieldMetaRequestDict](activecampaign/models/account_custom_field_meta_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldMetaResponse](activecampaign/models/account_custom_field_meta_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateACustomfieldmetaErrorBody](activecampaign/errors/create_a_customfieldmeta_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_an_account_1(*, body: AccountContactsRequest | AccountContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountContactsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new account association

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.create_an_account_1(
        body=AccountContactsRequest(account_contact=AccountContact(account=1, contact=2, job_title="Product Manager"))
    )
    # TODO: Handle 'response' of type AccountContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnAccount1ErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.create_an_account_1(
        body=AccountContactsRequest(account_contact=AccountContact(account=1, contact=2, job_title="Product Manager"))
    )
    # TODO: Handle 'response' of type AccountContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnAccount1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountContactsRequest](activecampaign/models/account_contacts_request.py) \| [AccountContactsRequestDict](activecampaign/models/account_contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountContactsResponse](activecampaign/models/account_contacts_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateAnAccount1ErrorBody](activecampaign/errors/create_an_account1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[AccountContacts422ErrorCreateAnAccount1](activecampaign/models/account_contacts422_error_create_an_account1.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_an_account_new(*, body: AccountsRequest | AccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.create_an_account_new(
        body=AccountsRequest(
            account=Account(
                name="Example Account",
                account_url="https://www.example.com",
                owner=1,
                fields=[
                    FieldModel(custom_field_id=9, field_value="500-1000"),
                    FieldModel(custom_field_id=20, field_value="1234", field_currency="GBP"),
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type AccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnAccountNewErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.create_an_account_new(
        body=AccountsRequest(
            account=Account(
                name="Example Account",
                account_url="https://www.example.com",
                owner=1,
                fields=[
                    FieldModel(custom_field_id=9, field_value="500-1000"),
                    FieldModel(custom_field_id=20, field_value="1234", field_currency="GBP"),
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type AccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnAccountNewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountsRequest](activecampaign/models/accounts_request.py) \| [AccountsRequestDict](activecampaign/models/accounts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountsResponse](activecampaign/models/accounts_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateAnAccountNewErrorBody](activecampaign/errors/create_an_account_new_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[Accounts422ErrorCreateAnAccountNew](activecampaign/models/accounts422_error_create_an_account_new.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_an_account_note(id_: str, *, body: AccountsNotesRequest | AccountsNotesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountsNotesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new note for an account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.create_an_account_note(
        "some example string", body=AccountsNotesRequest(note=Note(note="Note for the account"))
    )
    # TODO: Handle 'response' of type AccountsNotesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.create_an_account_note(
        "some example string", body=AccountsNotesRequest(note=Note(note="Note for the account"))
    )
    # TODO: Handle 'response' of type AccountsNotesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Account's id to assign new note to |
| <code>body</code> | <code>[AccountsNotesRequest](activecampaign/models/accounts_notes_request.py) \| [AccountsNotesRequestDict](activecampaign/models/accounts_notes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountsNotesResponse](activecampaign/models/accounts_notes_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_custom_field(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldMetaResponseDeleteACustomField</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.delete_a_custom_field(1)
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponseDeleteACustomField
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomFieldErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.delete_a_custom_field(1)
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponseDeleteACustomField
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the field to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldMetaResponseDeleteACustomField](activecampaign/models/account_custom_field_meta_response_delete_a_custom_field.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteACustomFieldErrorBody](activecampaign/errors/delete_a_custom_field_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AccountCustomFieldMeta404ErrorModel](activecampaign/models/account_custom_field_meta404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_custom_field_value(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldDataResponseDeleteACustomFieldValue</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.delete_a_custom_field_value(1)
    # TODO: Handle 'response' of type AccountCustomFieldDataResponseDeleteACustomFieldValue
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomFieldValueErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.delete_a_custom_field_value(1)
    # TODO: Handle 'response' of type AccountCustomFieldDataResponseDeleteACustomFieldValue
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomFieldValueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the dealCustomFieldData to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldDataResponseDeleteACustomFieldValue](activecampaign/models/account_custom_field_data_response_delete_a_custom_field_value.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteACustomFieldValueErrorBody](activecampaign/errors/delete_a_custom_field_value_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AccountCustomFieldData404ErrorModel](activecampaign/models/account_custom_field_data404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_an_account(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.delete_an_account(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.delete_an_account(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Account's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAnAccountErrorBody](activecampaign/errors/delete_an_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_an_association_1(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing account association

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.delete_an_association_1(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAssociation1ErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.delete_an_association_1(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAssociation1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Association's ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAnAssociation1ErrorBody](activecampaign/errors/delete_an_association1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AccountContacts404ErrorModel](activecampaign/models/account_contacts404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_accounts(*, search: str | None = None, count_deals: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all existing account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.list_all_accounts()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.list_all_accounts()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>search</code> | <code>str \| None</code> | Search by name<br>**Default**: <code>None</code> |
| <code>count_deals</code> | <code>bool \| None</code> | Whether to compute the contactCount and dealCount counts for the number of contacts/deals associated with each account. Set it to true to include the right counts. If set to false or omitted from the call, then contactCount and dealCount will not be counted and be simply displayed as 0.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllAccountsErrorBody](activecampaign/errors/list_all_accounts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_associations_1(*, filters_contact: int | None = None, filters_account: int | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountContactsResponseListAllAssociations1</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all existing account association

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.list_all_associations_1()
    # TODO: Handle 'response' of type AccountContactsResponseListAllAssociations1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.list_all_associations_1()
    # TODO: Handle 'response' of type AccountContactsResponseListAllAssociations1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_contact</code> | <code>int \| None</code> | Filter by Contact ID<br>**Default**: <code>None</code> |
| <code>filters_account</code> | <code>int \| None</code> | Filter by Account ID<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountContactsResponseListAllAssociations1](activecampaign/models/account_contacts_response_list_all_associations1.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_custom_field_values_2(*, filters_customer_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldDataResponseListAllCustomFieldValues2</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.list_all_custom_field_values_2()
    # TODO: Handle 'response' of type AccountCustomFieldDataResponseListAllCustomFieldValues2
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.list_all_custom_field_values_2()
    # TODO: Handle 'response' of type AccountCustomFieldDataResponseListAllCustomFieldValues2
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_customer_account_id</code> | <code>str \| None</code> | Filter results by a specific account (note that Id uses a capital I)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldDataResponseListAllCustomFieldValues2](activecampaign/models/account_custom_field_data_response_list_all_custom_field_values2.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_custom_fields_meta(*, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldMetaResponseListAllCustomFieldsMeta</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.list_all_custom_fields_meta()
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponseListAllCustomFieldsMeta
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.list_all_custom_fields_meta()
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponseListAllCustomFieldsMeta
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | The number of fields returned per request.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldMetaResponseListAllCustomFieldsMeta](activecampaign/models/account_custom_field_meta_response_list_all_custom_fields_meta.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_custom_field_meta(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldMetaResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.retrieve_a_custom_field_meta(1)
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomFieldMetaErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.retrieve_a_custom_field_meta(1)
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomFieldMetaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the field to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldMetaResponse](activecampaign/models/account_custom_field_meta_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveACustomFieldMetaErrorBody](activecampaign/errors/retrieve_a_custom_field_meta_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AccountCustomFieldMeta404ErrorModel](activecampaign/models/account_custom_field_meta404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_custom_field_value(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldDataResponseRetrieveACustomFieldValue</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.retrieve_a_custom_field_value(1)
    # TODO: Handle 'response' of type AccountCustomFieldDataResponseRetrieveACustomFieldValue
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomFieldValueErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.retrieve_a_custom_field_value(1)
    # TODO: Handle 'response' of type AccountCustomFieldDataResponseRetrieveACustomFieldValue
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomFieldValueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the dealCustomFieldData to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldDataResponseRetrieveACustomFieldValue](activecampaign/models/account_custom_field_data_response_retrieve_a_custom_field_value.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveACustomFieldValueErrorBody](activecampaign/errors/retrieve_a_custom_field_value_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AccountCustomFieldData404ErrorModel](activecampaign/models/account_custom_field_data404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_an_account(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> AccountsResponseRetrieveAnAccount</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.retrieve_an_account(1)
    # TODO: Handle 'response' of type AccountsResponseRetrieveAnAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.retrieve_an_account(1)
    # TODO: Handle 'response' of type AccountsResponseRetrieveAnAccount
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Account's ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountsResponseRetrieveAnAccount](activecampaign/models/accounts_response_retrieve_an_account.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_an_association(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> AccountContactsResponseRetrieveAnAssociation</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing account association

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.retrieve_an_association(1)
    # TODO: Handle 'response' of type AccountContactsResponseRetrieveAnAssociation
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAnAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.retrieve_an_association(1)
    # TODO: Handle 'response' of type AccountContactsResponseRetrieveAnAssociation
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAnAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Association's ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountContactsResponseRetrieveAnAssociation](activecampaign/models/account_contacts_response_retrieve_an_association.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAnAssociationErrorBody](activecampaign/errors/retrieve_an_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AccountContacts404ErrorModel](activecampaign/models/account_contacts404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_account_note(id_: str, noteid: str, *, body: AccountsNotesRequest | AccountsNotesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountsNotesResponseUpdateAAccountNote</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing note for a account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.update_a_account_note(
        "some example string", "some example string", body=AccountsNotesRequest(note=Note(note="Update with more info"))
    )
    # TODO: Handle 'response' of type AccountsNotesResponseUpdateAAccountNote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.update_a_account_note(
        "some example string", "some example string", body=AccountsNotesRequest(note=Note(note="Update with more info"))
    )
    # TODO: Handle 'response' of type AccountsNotesResponseUpdateAAccountNote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Account's id to assign new note to |
| <code>noteid</code> | <code>str</code> | Account note's id to update |
| <code>body</code> | <code>[AccountsNotesRequest](activecampaign/models/accounts_notes_request.py) \| [AccountsNotesRequestDict](activecampaign/models/accounts_notes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountsNotesResponseUpdateAAccountNote](activecampaign/models/accounts_notes_response_update_a_account_note.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_custom_field(id_: int, *, body: AccountCustomFieldMetaRequestUpdateACustomField | AccountCustomFieldMetaRequestUpdateACustomFieldDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldMetaResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.update_a_custom_field(1)
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomFieldErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.update_a_custom_field(1)
    # TODO: Handle 'response' of type AccountCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the custom field to update |
| <code>body</code> | <code>[AccountCustomFieldMetaRequestUpdateACustomField](activecampaign/models/account_custom_field_meta_request_update_a_custom_field.py) \| [AccountCustomFieldMetaRequestUpdateACustomFieldDict](activecampaign/models/account_custom_field_meta_request_update_a_custom_field.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldMetaResponse](activecampaign/models/account_custom_field_meta_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateACustomFieldErrorBody](activecampaign/errors/update_a_custom_field_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AccountCustomFieldMeta404ErrorModel](activecampaign/models/account_custom_field_meta404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_custom_field_value(id_: int, *, body: AccountCustomFieldDataRequestUpdateACustomFieldValue | AccountCustomFieldDataRequestUpdateACustomFieldValueDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountCustomFieldDataResponseUpdateACustomFieldValue</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.update_a_custom_field_value(
        1,
        body=AccountCustomFieldDataRequestUpdateACustomFieldValue(
            account_custom_field_datum=AccountCustomFieldDatumAccountCustomFieldDataRequest(field_value="New title")
        ),
    )
    # TODO: Handle 'response' of type AccountCustomFieldDataResponseUpdateACustomFieldValue
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomFieldValueErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.update_a_custom_field_value(
        1,
        body=AccountCustomFieldDataRequestUpdateACustomFieldValue(
            account_custom_field_datum=AccountCustomFieldDatumAccountCustomFieldDataRequest(field_value="New title")
        ),
    )
    # TODO: Handle 'response' of type AccountCustomFieldDataResponseUpdateACustomFieldValue
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomFieldValueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the custom fields value to update |
| <code>body</code> | <code>[AccountCustomFieldDataRequestUpdateACustomFieldValue](activecampaign/models/account_custom_field_data_request_update_a_custom_field_value.py) \| [AccountCustomFieldDataRequestUpdateACustomFieldValueDict](activecampaign/models/account_custom_field_data_request_update_a_custom_field_value.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCustomFieldDataResponseUpdateACustomFieldValue](activecampaign/models/account_custom_field_data_response_update_a_custom_field_value.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateACustomFieldValueErrorBody](activecampaign/errors/update_a_custom_field_value_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AccountCustomFieldData404ErrorModel](activecampaign/models/account_custom_field_data404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_an_account_new(id_: int, *, body: AccountsRequestUpdateAnAccountNew | AccountsRequestUpdateAnAccountNewDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.update_an_account_new(
        1,
        body=AccountsRequestUpdateAnAccountNew(
            account=AccountAccountsRequest(
                name="Exmaple Account",
                account_url="https://www.example.com",
                fields=[
                    FieldModel(custom_field_id=9, field_value="500-1000"),
                    FieldModel(custom_field_id=20, field_value="1234", field_currency="GBP"),
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type AccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnAccountNewErrorBody
```

**Async**

```python
try:
    response = await async_client.accounts.update_an_account_new(
        1,
        body=AccountsRequestUpdateAnAccountNew(
            account=AccountAccountsRequest(
                name="Exmaple Account",
                account_url="https://www.example.com",
                fields=[
                    FieldModel(custom_field_id=9, field_value="500-1000"),
                    FieldModel(custom_field_id=20, field_value="1234", field_currency="GBP"),
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type AccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnAccountNewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Account's id |
| <code>body</code> | <code>[AccountsRequestUpdateAnAccountNew](activecampaign/models/accounts_request_update_an_account_new.py) \| [AccountsRequestUpdateAnAccountNewDict](activecampaign/models/accounts_request_update_an_account_new.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountsResponse](activecampaign/models/accounts_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateAnAccountNewErrorBody](activecampaign/errors/update_an_account_new_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_an_association_1(id_: int, *, body: AccountContactsRequest | AccountContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AccountContactsResponseUpdateAnAssociation1</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing account association

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.accounts.update_an_association_1(1)
    # TODO: Handle 'response' of type AccountContactsResponseUpdateAnAssociation1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.accounts.update_an_association_1(1)
    # TODO: Handle 'response' of type AccountContactsResponseUpdateAnAssociation1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Association's ID |
| <code>body</code> | <code>[AccountContactsRequest](activecampaign/models/account_contacts_request.py) \| [AccountContactsRequestDict](activecampaign/models/account_contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountContactsResponseUpdateAnAssociation1](activecampaign/models/account_contacts_response_update_an_association1.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Addresses

> Source: [Addresses](activecampaign/apis/addresses.py)

<details>
<summary><code>def create_an_address(*, body: AddressesRequest | AddressesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AddressesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.addresses.create_an_address(
        body=AddressesRequest(address=Address(company_name="TEST NAME", address_1="TEST ADDRESS", country="US"))
    )
    # TODO: Handle 'response' of type AddressesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnAddressErrorBody
```

**Async**

```python
try:
    response = await async_client.addresses.create_an_address(
        body=AddressesRequest(address=Address(company_name="TEST NAME", address_1="TEST ADDRESS", country="US"))
    )
    # TODO: Handle 'response' of type AddressesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AddressesRequest](activecampaign/models/addresses_request.py) \| [AddressesRequestDict](activecampaign/models/addresses_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AddressesResponse](activecampaign/models/addresses_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateAnAddressErrorBody](activecampaign/errors/create_an_address_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_an_address(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.addresses.delete_an_address(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAddressErrorBody
```

**Async**

```python
try:
    response = await async_client.addresses.delete_an_address(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the Address to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAnAddressErrorBody](activecampaign/errors/delete_an_address_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Addresses404ErrorModel](activecampaign/models/addresses404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_an_addressgroup(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.addresses.delete_an_addressgroup(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAddressgroupErrorBody
```

**Async**

```python
try:
    response = await async_client.addresses.delete_an_addressgroup(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAddressgroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the AddressGroup to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAnAddressgroupErrorBody](activecampaign/errors/delete_an_addressgroup_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AddressGroups404ErrorDeleteAnAddressgroup](activecampaign/models/address_groups404_error_delete_an_addressgroup.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_an_addresslist(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.addresses.delete_an_addresslist(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAddresslistErrorBody
```

**Async**

```python
try:
    response = await async_client.addresses.delete_an_addresslist(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnAddresslistErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the AddressList to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAnAddresslistErrorBody](activecampaign/errors/delete_an_addresslist_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[AddressLists404ErrorDeleteAnAddresslist](activecampaign/models/address_lists404_error_delete_an_addresslist.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_addresses(*, request_options: RequestOptionsOrDict | None = None) -> AddressesResponseListAllAddresses</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.addresses.list_all_addresses()
    # TODO: Handle 'response' of type AddressesResponseListAllAddresses
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllAddressesErrorBody
```

**Async**

```python
try:
    response = await async_client.addresses.list_all_addresses()
    # TODO: Handle 'response' of type AddressesResponseListAllAddresses
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllAddressesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AddressesResponseListAllAddresses](activecampaign/models/addresses_response_list_all_addresses.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllAddressesErrorBody](activecampaign/errors/list_all_addresses_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_an_address(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> AddressesResponseRetrieveAnAddress</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.addresses.retrieve_an_address(1)
    # TODO: Handle 'response' of type AddressesResponseRetrieveAnAddress
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAnAddressErrorBody
```

**Async**

```python
try:
    response = await async_client.addresses.retrieve_an_address(1)
    # TODO: Handle 'response' of type AddressesResponseRetrieveAnAddress
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAnAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the Address to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AddressesResponseRetrieveAnAddress](activecampaign/models/addresses_response_retrieve_an_address.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAnAddressErrorBody](activecampaign/errors/retrieve_an_address_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_an_address(id_: int, *, body: AddressesRequest | AddressesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AddressesResponseUpdateAnAddress</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.addresses.update_an_address(1)
    # TODO: Handle 'response' of type AddressesResponseUpdateAnAddress
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnAddressErrorBody
```

**Async**

```python
try:
    response = await async_client.addresses.update_an_address(1)
    # TODO: Handle 'response' of type AddressesResponseUpdateAnAddress
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the Address being changed |
| <code>body</code> | <code>[AddressesRequest](activecampaign/models/addresses_request.py) \| [AddressesRequestDict](activecampaign/models/addresses_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AddressesResponseUpdateAnAddress](activecampaign/models/addresses_response_update_an_address.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateAnAddressErrorBody](activecampaign/errors/update_an_address_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Addresses404ErrorModel](activecampaign/models/addresses404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Automations

> Source: [Automations](activecampaign/apis/automations.py)

<details>
<summary><code>def get_automations_by_id(*, id_: str = "ID of the automation to be retrieved", request_options: RequestOptionsOrDict | None = None) -> AutomationsResponseGetAutomationsById</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.automations.get_automations_by_id(id_="ID of the automation to be retrieved")
    # TODO: Handle 'response' of type AutomationsResponseGetAutomationsById
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAutomationsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.automations.get_automations_by_id(id_="ID of the automation to be retrieved")
    # TODO: Handle 'response' of type AutomationsResponseGetAutomationsById
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAutomationsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request.<br>**Default**: <code>"ID of the automation to be retrieved"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AutomationsResponseGetAutomationsById](activecampaign/models/automations_response_get_automations_by_id.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAutomationsByIdErrorBody](activecampaign/errors/get_automations_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_automations_1(*, automation_id: str = "Id of the automation to be retrieved", request_options: RequestOptionsOrDict | None = None) -> AutomationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.automations.get_automations_1(automation_id="Id of the automation to be retrieved")
    # TODO: Handle 'response' of type AutomationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAutomations1ErrorBody
```

**Async**

```python
try:
    response = await async_client.automations.get_automations_1(automation_id="Id of the automation to be retrieved")
    # TODO: Handle 'response' of type AutomationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAutomations1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>automation_id</code> | <code>str</code> | Value sent with the request.<br>**Default**: <code>"Id of the automation to be retrieved"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AutomationsResponse](activecampaign/models/automations_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAutomations1ErrorBody](activecampaign/errors/get_automations1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_automations(*, request_options: RequestOptionsOrDict | None = None) -> AutomationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.automations.list_all_automations()
    # TODO: Handle 'response' of type AutomationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllAutomationsErrorBody
```

**Async**

```python
try:
    response = await async_client.automations.list_all_automations()
    # TODO: Handle 'response' of type AutomationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllAutomationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AutomationsResponse](activecampaign/models/automations_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllAutomationsErrorBody](activecampaign/errors/list_all_automations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BrandingApi

> Source: [BrandingApi](activecampaign/apis/branding_api.py)

<details>
<summary><code>def brandings(*, api_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> BrandingsResponseBrandings</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all existing branding resources

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.branding_api.brandings()
    # TODO: Handle 'response' of type BrandingsResponseBrandings
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BrandingsErrorBody
```

**Async**

```python
try:
    response = await async_client.branding_api.brandings()
    # TODO: Handle 'response' of type BrandingsResponseBrandings
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BrandingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_key</code> | <code>str \| None</code> | ActiveCampaign API key<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BrandingsResponseBrandings](activecampaign/models/brandings_response_brandings.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[BrandingsErrorBody](activecampaign/errors/brandings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_branding(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> BrandingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing branding resource

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.branding_api.get_branding(1)
    # TODO: Handle 'response' of type BrandingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBrandingErrorBody
```

**Async**

```python
try:
    response = await async_client.branding_api.get_branding(1)
    # TODO: Handle 'response' of type BrandingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBrandingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BrandingsResponse](activecampaign/models/brandings_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetBrandingErrorBody](activecampaign/errors/get_branding_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_branding(*, id_: int = 1, body: BrandingsRequest | BrandingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BrandingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing branding resource

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.branding_api.update_branding(id_=1)
    # TODO: Handle 'response' of type BrandingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBrandingErrorBody
```

**Async**

```python
try:
    response = await async_client.branding_api.update_branding(id_=1)
    # TODO: Handle 'response' of type BrandingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBrandingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Branding ID<br>**Default**: <code>1</code> |
| <code>body</code> | <code>[BrandingsRequest](activecampaign/models/brandings_request.py) \| [BrandingsRequestDict](activecampaign/models/brandings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BrandingsResponse](activecampaign/models/brandings_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateBrandingErrorBody](activecampaign/errors/update_branding_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Broadcasts

> Source: [Broadcasts](activecampaign/apis/broadcasts.py)

<details>
<summary><code>def create_broadcast(body: BroadcastCreateRequest | BroadcastCreateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> BroadcastMessage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new SMS broadcast message

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.broadcasts.create_broadcast(
        BroadcastCreateRequest(name="some example string", body="some example string")
    )
    # TODO: Handle 'response' of type BroadcastMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBroadcastErrorBody
```

**Async**

```python
try:
    response = await async_client.broadcasts.create_broadcast(
        BroadcastCreateRequest(name="some example string", body="some example string")
    )
    # TODO: Handle 'response' of type BroadcastMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBroadcastErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BroadcastCreateRequest](activecampaign/models/broadcast_create_request.py) \| [BroadcastCreateRequestDict](activecampaign/models/broadcast_create_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BroadcastMessage](activecampaign/models/broadcast_message.py)</code> -- Broadcast created successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateBroadcastErrorBody](activecampaign/errors/create_broadcast_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_broadcast(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> BroadcastMessage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs a soft-delete on the requested message

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.broadcasts.delete_broadcast(1)
    # TODO: Handle 'response' of type BroadcastMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBroadcastErrorBody
```

**Async**

```python
try:
    response = await async_client.broadcasts.delete_broadcast(1)
    # TODO: Handle 'response' of type BroadcastMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBroadcastErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Broadcast ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BroadcastMessage](activecampaign/models/broadcast_message.py)</code> -- Broadcast deleted successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteBroadcastErrorBody](activecampaign/errors/delete_broadcast_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_broadcast(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> BroadcastMessage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the full details for one broadcast message

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.broadcasts.get_broadcast(1)
    # TODO: Handle 'response' of type BroadcastMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBroadcastErrorBody
```

**Async**

```python
try:
    response = await async_client.broadcasts.get_broadcast(1)
    # TODO: Handle 'response' of type BroadcastMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBroadcastErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Broadcast ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BroadcastMessage](activecampaign/models/broadcast_message.py)</code> -- Successful response

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetBroadcastErrorBody](activecampaign/errors/get_broadcast_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_broadcast_lists(*, offset: int | None = 0, limit: int | None = 20, filters_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> BroadcastListsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a paged list of all broadcast lists (SMS channel)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.broadcasts.list_broadcast_lists()
    # TODO: Handle 'response' of type BroadcastListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.broadcasts.list_broadcast_lists()
    # TODO: Handle 'response' of type BroadcastListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offset</code> | <code>int \| None</code> | Offset for pagination<br>**Default**: <code>0</code> |
| <code>limit</code> | <code>int \| None</code> | Number of items to return<br>**Default**: <code>20</code> |
| <code>filters_name</code> | <code>str \| None</code> | Filter by list name<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BroadcastListsResponse](activecampaign/models/broadcast_lists_response.py)</code> -- Successful response

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_broadcasts(*, offset: int | None = 0, limit: int | None = 20, filters_name: str | None = None, filters_status: FiltersStatusOrStr | None = None, filters_type: str | None = None, orders_field: OrdersFieldOrStr | None = None, start_date: Date | None = None, end_date: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> BroadcastListResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a paged list of all of a customer's broadcast messages with optional filtering

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.broadcasts.list_broadcasts()
    # TODO: Handle 'response' of type BroadcastListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBroadcastsErrorBody
```

**Async**

```python
try:
    response = await async_client.broadcasts.list_broadcasts()
    # TODO: Handle 'response' of type BroadcastListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBroadcastsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offset</code> | <code>int \| None</code> | Offset for pagination<br>**Default**: <code>0</code> |
| <code>limit</code> | <code>int \| None</code> | Number of items to return<br>**Default**: <code>20</code> |
| <code>filters_name</code> | <code>str \| None</code> | Filter by broadcast name<br>**Default**: <code>None</code> |
| <code>filters_status</code> | <code>[FiltersStatusOrStr](activecampaign/models/enums/filters_status.py) \| None</code> | Filter by broadcast status<br>**Default**: <code>None</code> |
| <code>filters_type</code> | <code>str \| None</code> | Filter by broadcast type (future feature)<br>**Default**: <code>None</code> |
| <code>orders_field</code> | <code>[OrdersFieldOrStr](activecampaign/models/enums/orders_field.py) \| None</code> | Order results by field (ASC or DESC)<br>**Default**: <code>None</code> |
| <code>start_date</code> | <code>Date \| None</code> | Filter by start date (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>Date \| None</code> | Filter by end date (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BroadcastListResponse](activecampaign/models/broadcast_list_response.py)</code> -- Successful response

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListBroadcastsErrorBody](activecampaign/errors/list_broadcasts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_broadcast(id_: int, body: BroadcastUpdateRequest | BroadcastUpdateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> BroadcastMessage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing broadcast message

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.broadcasts.update_broadcast(1, BroadcastUpdateRequest())
    # TODO: Handle 'response' of type BroadcastMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBroadcastErrorBody
```

**Async**

```python
try:
    response = await async_client.broadcasts.update_broadcast(1, BroadcastUpdateRequest())
    # TODO: Handle 'response' of type BroadcastMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateBroadcastErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Broadcast ID |
| <code>body</code> | <code>[BroadcastUpdateRequest](activecampaign/models/broadcast_update_request.py) \| [BroadcastUpdateRequestDict](activecampaign/models/broadcast_update_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BroadcastMessage](activecampaign/models/broadcast_message.py)</code> -- Broadcast updated successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateBroadcastErrorBody](activecampaign/errors/update_broadcast_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BulkImport

> Source: [BulkImport](activecampaign/apis/bulk_import.py)

<details>
<summary><code>def bulk_import_contacts(*, api_token: str | None = None, body: ImportBulkImportRequest | ImportBulkImportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ImportBulkImportResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.bulk_import.bulk_import_contacts(
        body=ImportBulkImportRequest(
            contacts=[
                Contact(
                    email="someone@somewhere.com",
                    first_name="Jane",
                    last_name="Doe",
                    phone="123-456-7890",
                    customer_acct_name="ActiveCampaign",
                    tags=["dictumst", "aliquam", "augue quam", "sollicitudin rutrum"],
                    fields=[
                        FieldActiveCampaignApiV3BulkImportApi(id=1, value="foo"),
                        FieldActiveCampaignApiV3BulkImportApi(id=2, value="||foo||bar||baz||"),
                    ],
                    subscribe=[Subscribe(listid="1"), Subscribe(listid="2")],
                    unsubscribe=[Unsubscribe(listid="3")],
                ),
            ],
            callback=Callback(
                url="www.your_web_server.com",
                request_type="POST",
                detailed_results="true",
                params=[ParamModel(key="", value="")],
                headers=[Header(key="", value="")],
            ),
        ),
    )
    # TODO: Handle 'response' of type ImportBulkImportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BulkImportContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.bulk_import.bulk_import_contacts(
        body=ImportBulkImportRequest(
            contacts=[
                Contact(
                    email="someone@somewhere.com",
                    first_name="Jane",
                    last_name="Doe",
                    phone="123-456-7890",
                    customer_acct_name="ActiveCampaign",
                    tags=["dictumst", "aliquam", "augue quam", "sollicitudin rutrum"],
                    fields=[
                        FieldActiveCampaignApiV3BulkImportApi(id=1, value="foo"),
                        FieldActiveCampaignApiV3BulkImportApi(id=2, value="||foo||bar||baz||"),
                    ],
                    subscribe=[Subscribe(listid="1"), Subscribe(listid="2")],
                    unsubscribe=[Unsubscribe(listid="3")],
                ),
            ],
            callback=Callback(
                url="www.your_web_server.com",
                request_type="POST",
                detailed_results="true",
                params=[ParamModel(key="", value="")],
                headers=[Header(key="", value="")],
            ),
        ),
    )
    # TODO: Handle 'response' of type ImportBulkImportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BulkImportContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ImportBulkImportRequest](activecampaign/models/import_bulk_import_request.py) \| [ImportBulkImportRequestDict](activecampaign/models/import_bulk_import_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ImportBulkImportResponse](activecampaign/models/import_bulk_import_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[BulkImportContactsErrorBody](activecampaign/errors/bulk_import_contacts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ImportBulkImportResponseBulkImportContacts](activecampaign/models/unions/import_bulk_import_response_bulk_import_contacts.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_import_status_info(*, batch_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ImportInfoResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.bulk_import.bulk_import_status_info()
    # TODO: Handle 'response' of type ImportInfoResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BulkImportStatusInfoErrorBody
```

**Async**

```python
try:
    response = await async_client.bulk_import.bulk_import_status_info()
    # TODO: Handle 'response' of type ImportInfoResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BulkImportStatusInfoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>batch_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ImportInfoResponse](activecampaign/models/import_info_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[BulkImportStatusInfoErrorBody](activecampaign/errors/bulk_import_status_info_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ImportInfo400ErrorBulkImportStatusInfo](activecampaign/models/import_info400_error_bulk_import_status_info.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_import_status_list(*, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.bulk_import.bulk_import_status_list()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.bulk_import.bulk_import_status_list()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## CrmReporting

> Source: [CrmReporting](activecampaign/apis/crm_reporting.py)

<details>
<summary><code>def get_crm_reporting_list_pipelines(start_date: Date, end_date: Date, *, timezone: str | None = "UTC", search: str | None = None, page: int | None = 1, limit: int | None = 10, request_options: RequestOptionsOrDict | None = None) -> PipelinesListResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.crm_reporting.get_crm_reporting_list_pipelines(
        date(2026, 3, 1), date(2026, 3, 31), timezone="America/New_York"
    )
    # TODO: Handle 'response' of type PipelinesListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmReportingListPipelinesErrorBody
```

**Async**

```python
try:
    response = await async_client.crm_reporting.get_crm_reporting_list_pipelines(
        date(2026, 3, 1), date(2026, 3, 31), timezone="America/New_York"
    )
    # TODO: Handle 'response' of type PipelinesListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmReportingListPipelinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_date</code> | <code>Date</code> | Value sent with the request. |
| <code>end_date</code> | <code>Date</code> | Value sent with the request. |
| <code>timezone</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>"UTC"</code> |
| <code>search</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>10</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PipelinesListResponse](activecampaign/models/pipelines_list_response.py)</code> -- Top Deals: per-pipeline counts, conversion, revenue, and top child account.

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCrmReportingListPipelinesErrorBody](activecampaign/errors/get_crm_reporting_list_pipelines_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_crm_reporting_pipelines_summary(start_date: Date, end_date: Date, *, timezone: str | None = "UTC", search: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PipelinesSummaryResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.crm_reporting.get_crm_reporting_pipelines_summary(
        date(2026, 3, 1), date(2026, 3, 31), timezone="America/New_York"
    )
    # TODO: Handle 'response' of type PipelinesSummaryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmReportingPipelinesSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.crm_reporting.get_crm_reporting_pipelines_summary(
        date(2026, 3, 1), date(2026, 3, 31), timezone="America/New_York"
    )
    # TODO: Handle 'response' of type PipelinesSummaryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmReportingPipelinesSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_date</code> | <code>Date</code> | Value sent with the request. |
| <code>end_date</code> | <code>Date</code> | Value sent with the request. |
| <code>timezone</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>"UTC"</code> |
| <code>search</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PipelinesSummaryResponse](activecampaign/models/pipelines_summary_response.py)</code> -- Top Deals: aggregate summary rolled up across all sync-enabled pipelines.

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCrmReportingPipelinesSummaryErrorBody](activecampaign/errors/get_crm_reporting_pipelines_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CrmSync

> Source: [CrmSync](activecampaign/apis/crm_sync.py)

<details>
<summary><code>def get_crm_sync_get_pipeline_sync_config(pipeline_id: int, *, request_options: RequestOptionsOrDict | None = None) -> PipelineSyncConfigResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.crm_sync.get_crm_sync_get_pipeline_sync_config(1)
    # TODO: Handle 'response' of type PipelineSyncConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmSyncGetPipelineSyncConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.crm_sync.get_crm_sync_get_pipeline_sync_config(1)
    # TODO: Handle 'response' of type PipelineSyncConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmSyncGetPipelineSyncConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pipeline_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PipelineSyncConfigResponse](activecampaign/models/pipeline_sync_config_response.py)</code> -- Saved CRM sync configuration for the pipeline

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCrmSyncGetPipelineSyncConfigErrorBody](activecampaign/errors/get_crm_sync_get_pipeline_sync_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_crm_sync_list_pipelines(*, search: str | None = None, page: int | None = 1, limit: int | None = 10, sort_by: SortByPartnersCrmSyncApiOrStr | None = SortByPartnersCrmSyncApi.PIPELINE_NAME, sort_direction: SortDirectionOrStr | None = SortDirection.ASC, request_options: RequestOptionsOrDict | None = None) -> PipelineListResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.crm_sync.get_crm_sync_list_pipelines()
    # TODO: Handle 'response' of type PipelineListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmSyncListPipelinesErrorBody
```

**Async**

```python
try:
    response = await async_client.crm_sync.get_crm_sync_list_pipelines()
    # TODO: Handle 'response' of type PipelineListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmSyncListPipelinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>search</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>10</code> |
| <code>sort_by</code> | <code>[SortByPartnersCrmSyncApiOrStr](activecampaign/models/enums/sort_by_partners_crm_sync_api.py) \| None</code> | Value sent with the request.<br>**Default**: <code>SortByPartnersCrmSyncApi.PIPELINE_NAME</code> |
| <code>sort_direction</code> | <code>[SortDirectionOrStr](activecampaign/models/enums/sort_direction.py) \| None</code> | Value sent with the request.<br>**Default**: <code>SortDirection.ASC</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PipelineListResponse](activecampaign/models/pipeline_list_response.py)</code> -- List of HQ pipelines with CRM sync state

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCrmSyncListPipelinesErrorBody](activecampaign/errors/get_crm_sync_list_pipelines_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_crm_sync_put_pipeline_sync_config(pipeline_id: int, body: UpsertPipelineSyncRequest | UpsertPipelineSyncRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.crm_sync.put_crm_sync_put_pipeline_sync_config(1, UpsertPipelineSyncRequest(sync_enabled=True))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCrmSyncPutPipelineSyncConfigErrorBody
```

**Async**

```python
try:
    await async_client.crm_sync.put_crm_sync_put_pipeline_sync_config(1, UpsertPipelineSyncRequest(sync_enabled=True))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCrmSyncPutPipelineSyncConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pipeline_id</code> | <code>int</code> | Value sent with the request. |
| <code>body</code> | <code>[UpsertPipelineSyncRequest](activecampaign/models/upsert_pipeline_sync_request.py) \| [UpsertPipelineSyncRequestDict](activecampaign/models/upsert_pipeline_sync_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PutCrmSyncPutPipelineSyncConfigErrorBody](activecampaign/errors/put_crm_sync_put_pipeline_sync_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| 404, 422 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CrmSyncSettings

> Source: [CrmSyncSettings](activecampaign/apis/crm_sync_settings.py)

<details>
<summary><code>def get_crm_sync_settings_get(*, request_options: RequestOptionsOrDict | None = None) -> SettingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.crm_sync_settings.get_crm_sync_settings_get()
    # TODO: Handle 'response' of type SettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmSyncSettingsGetErrorBody
```

**Async**

```python
try:
    response = await async_client.crm_sync_settings.get_crm_sync_settings_get()
    # TODO: Handle 'response' of type SettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCrmSyncSettingsGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SettingsResponse](activecampaign/models/settings_response.py)</code> -- Current sync settings

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCrmSyncSettingsGetErrorBody](activecampaign/errors/get_crm_sync_settings_get_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_crm_sync_settings_update(body: UpdateSettingsRequest | UpdateSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> SettingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.crm_sync_settings.put_crm_sync_settings_update(UpdateSettingsRequest(sync_every=SyncEvery.NEVER))
    # TODO: Handle 'response' of type SettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCrmSyncSettingsUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.crm_sync_settings.put_crm_sync_settings_update(
        UpdateSettingsRequest(sync_every=SyncEvery.NEVER)
    )
    # TODO: Handle 'response' of type SettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCrmSyncSettingsUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateSettingsRequest](activecampaign/models/update_settings_request.py) \| [UpdateSettingsRequestDict](activecampaign/models/update_settings_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SettingsResponse](activecampaign/models/settings_response.py)</code> -- Settings updated successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PutCrmSyncSettingsUpdateErrorBody](activecampaign/errors/put_crm_sync_settings_update_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Calendars

> Source: [Calendars](activecampaign/apis/calendars.py)

<details>
<summary><code>def create_a_calendar_feed(*, body: CalendarsRequest | CalendarsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CalendarsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.calendars.create_a_calendar_feed()
    # TODO: Handle 'response' of type CalendarsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.calendars.create_a_calendar_feed()
    # TODO: Handle 'response' of type CalendarsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CalendarsRequest](activecampaign/models/calendars_request.py) \| [CalendarsRequestDict](activecampaign/models/calendars_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CalendarsResponse](activecampaign/models/calendars_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_calendar_feeds(*, request_options: RequestOptionsOrDict | None = None) -> CalendarsResponseListAllCalendarFeeds</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.calendars.list_all_calendar_feeds()
    # TODO: Handle 'response' of type CalendarsResponseListAllCalendarFeeds
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.calendars.list_all_calendar_feeds()
    # TODO: Handle 'response' of type CalendarsResponseListAllCalendarFeeds
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CalendarsResponseListAllCalendarFeeds](activecampaign/models/calendars_response_list_all_calendar_feeds.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_calendar_feeds_1(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> CalendarsResponseListAllCalendarFeeds1</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.calendars.list_all_calendar_feeds_1(1)
    # TODO: Handle 'response' of type CalendarsResponseListAllCalendarFeeds1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllCalendarFeeds1ErrorBody
```

**Async**

```python
try:
    response = await async_client.calendars.list_all_calendar_feeds_1(1)
    # TODO: Handle 'response' of type CalendarsResponseListAllCalendarFeeds1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllCalendarFeeds1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the calendar feed to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CalendarsResponseListAllCalendarFeeds1](activecampaign/models/calendars_response_list_all_calendar_feeds1.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllCalendarFeeds1ErrorBody](activecampaign/errors/list_all_calendar_feeds1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Calendars404ErrorListAllCalendarFeeds1](activecampaign/models/calendars404_error_list_all_calendar_feeds1.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_a_calendar_feed(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.calendars.remove_a_calendar_feed(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.calendars.remove_a_calendar_feed(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the calendar feed to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_calendar_feed(id_: int, *, body: CalendarsRequestUpdateACalendarFeed | CalendarsRequestUpdateACalendarFeedDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CalendarsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.calendars.update_a_calendar_feed(1)
    # TODO: Handle 'response' of type CalendarsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.calendars.update_a_calendar_feed(1)
    # TODO: Handle 'response' of type CalendarsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the calendar feed to update |
| <code>body</code> | <code>[CalendarsRequestUpdateACalendarFeed](activecampaign/models/calendars_request_update_a_calendar_feed.py) \| [CalendarsRequestUpdateACalendarFeedDict](activecampaign/models/calendars_request_update_a_calendar_feed.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CalendarsResponse](activecampaign/models/calendars_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Campaigns

> Source: [Campaigns](activecampaign/apis/campaigns.py)

<details>
<summary><code>def create_campaign(*, body: CampaignRequest | CampaignRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CampaignResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.campaigns.create_campaign(
        body=CampaignRequest(name="Campaign Name", type_="single", can_split_content=False)
    )
    # TODO: Handle 'response' of type CampaignResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.create_campaign(
        body=CampaignRequest(name="Campaign Name", type_="single", can_split_content=False)
    )
    # TODO: Handle 'response' of type CampaignResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CampaignRequest](activecampaign/models/campaign_request.py) \| [CampaignRequestDict](activecampaign/models/campaign_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CampaignResponse](activecampaign/models/campaign_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateCampaignErrorBody](activecampaign/errors/create_campaign_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Campaign400ErrorCreateCampaign](activecampaign/models/campaign400_error_create_campaign.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def duplicate_campaign(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> CampaignsCopyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.campaigns.duplicate_campaign(1)
    # TODO: Handle 'response' of type CampaignsCopyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DuplicateCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.duplicate_campaign(1)
    # TODO: Handle 'response' of type CampaignsCopyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DuplicateCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | id of the source campaign |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CampaignsCopyResponse](activecampaign/models/campaigns_copy_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DuplicateCampaignErrorBody](activecampaign/errors/duplicate_campaign_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def edit_campaign(id_: int, *, body: CampaignsEditRequest | CampaignsEditRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.campaigns.edit_campaign(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.campaigns.edit_campaign(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Value sent with the request. |
| <code>body</code> | <code>[CampaignsEditRequest](activecampaign/models/campaigns_edit_request.py) \| [CampaignsEditRequestDict](activecampaign/models/campaigns_edit_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_campaigns(*, orders_sdate: str | None = "ASC", orders_ldate: str | None = None, filters_seriesid: int | None = None, request_options: RequestOptionsOrDict | None = None) -> CampaignsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.campaigns.list_all_campaigns()
    # TODO: Handle 'response' of type CampaignsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllCampaignsErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.list_all_campaigns()
    # TODO: Handle 'response' of type CampaignsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllCampaignsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>orders_sdate</code> | <code>str \| None</code> | Order campaigns by send date<br>**Default**: <code>"ASC"</code> |
| <code>orders_ldate</code> | <code>str \| None</code> | Order campaigns by last send date<br>**Default**: <code>None</code> |
| <code>filters_seriesid</code> | <code>int \| None</code> | Filter to return the campaigns from the targeted automationId/seriesIds<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CampaignsResponse](activecampaign/models/campaigns_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllCampaignsErrorBody](activecampaign/errors/list_all_campaigns_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_campaign(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> CampaignsResponseRetrieveACampaign</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.campaigns.retrieve_a_campaign(1)
    # TODO: Handle 'response' of type CampaignsResponseRetrieveACampaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.campaigns.retrieve_a_campaign(1)
    # TODO: Handle 'response' of type CampaignsResponseRetrieveACampaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of campaign to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CampaignsResponseRetrieveACampaign](activecampaign/models/campaigns_response_retrieve_a_campaign.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_links_associated_campaign(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> CampaignsLinksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.campaigns.retrieve_links_associated_campaign(1)
    # TODO: Handle 'response' of type CampaignsLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveLinksAssociatedCampaignErrorBody
```

**Async**

```python
try:
    response = await async_client.campaigns.retrieve_links_associated_campaign(1)
    # TODO: Handle 'response' of type CampaignsLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveLinksAssociatedCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of campaign to retrieve Links for |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CampaignsLinksResponse](activecampaign/models/campaigns_links_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveLinksAssociatedCampaignErrorBody](activecampaign/errors/retrieve_links_associated_campaign_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ChildAccountSnapshots

> Source: [ChildAccountSnapshots](activecampaign/apis/child_account_snapshots.py)

<details>
<summary><code>def delete_child_account_snapshots_delete_snapshot(snapshot_id: str, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.child_account_snapshots.delete_child_account_snapshots_delete_snapshot("some example string")
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteChildAccountSnapshotsDeleteSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.child_account_snapshots.delete_child_account_snapshots_delete_snapshot("some example string")
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteChildAccountSnapshotsDeleteSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>snapshot_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteChildAccountSnapshotsDeleteSnapshotErrorBody](activecampaign/errors/delete_child_account_snapshots_delete_snapshot_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_child_account_snapshots_get_list(*, status: str | None = None, page: int | None = 1, per_page: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> AccountCloningStatusListResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.child_account_snapshots.get_child_account_snapshots_get_list(status="in_progress,success")
    # TODO: Handle 'response' of type AccountCloningStatusListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChildAccountSnapshotsGetListErrorBody
```

**Async**

```python
try:
    response = await async_client.child_account_snapshots.get_child_account_snapshots_get_list(
        status="in_progress,success"
    )
    # TODO: Handle 'response' of type AccountCloningStatusListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChildAccountSnapshotsGetListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>str \| None</code> | Filter by status. Supports multiple comma-separated values (e.g., in_progress,success)<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number<br>**Default**: <code>1</code> |
| <code>per_page</code> | <code>int \| None</code> | Items per page<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AccountCloningStatusListResponse](activecampaign/models/account_cloning_status_list_response.py)</code> -- List of account cloning statuses

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetChildAccountSnapshotsGetListErrorBody](activecampaign/errors/get_child_account_snapshots_get_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_child_account_snapshots_list_snapshot_by_reseller(*, next_cursor: str | None = "", limit: int | None = 25, name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Am2GetSnapshotsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.child_account_snapshots.get_child_account_snapshots_list_snapshot_by_reseller()
    # TODO: Handle 'response' of type Am2GetSnapshotsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChildAccountSnapshotsListSnapshotByResellerErrorBody
```

**Async**

```python
try:
    response = await async_client.child_account_snapshots.get_child_account_snapshots_list_snapshot_by_reseller()
    # TODO: Handle 'response' of type Am2GetSnapshotsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChildAccountSnapshotsListSnapshotByResellerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_cursor</code> | <code>str \| None</code> | Pagination cursor token for the next page of results. Use the value from the previous response's next_cursor.<br>**Default**: <code>""</code> |
| <code>limit</code> | <code>int \| None</code> | Number of snapshots per page.<br>**Default**: <code>25</code> |
| <code>name</code> | <code>str \| None</code> | Filter snapshots by name.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Am2GetSnapshotsResponse](activecampaign/models/am2_get_snapshots_response.py)</code> -- List all snapshots of reseller accounts.

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetChildAccountSnapshotsListSnapshotByResellerErrorBody](activecampaign/errors/get_child_account_snapshots_list_snapshot_by_reseller_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_child_account_snapshots_create_snapshot(body: Am2CreateSnapshotRequest | Am2CreateSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.child_account_snapshots.post_child_account_snapshots_create_snapshot(
        Am2CreateSnapshotRequest(account_id=1, name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostChildAccountSnapshotsCreateSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.child_account_snapshots.post_child_account_snapshots_create_snapshot(
        Am2CreateSnapshotRequest(account_id=1, name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostChildAccountSnapshotsCreateSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Am2CreateSnapshotRequest](activecampaign/models/am2_create_snapshot_request.py) \| [Am2CreateSnapshotRequestDict](activecampaign/models/am2_create_snapshot_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PostChildAccountSnapshotsCreateSnapshotErrorBody](activecampaign/errors/post_child_account_snapshots_create_snapshot_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ChildAccounts

> Source: [ChildAccounts](activecampaign/apis/child_accounts.py)

<details>
<summary><code>def get_child_accounts_get_for_snapshots(*, sort_by: str | None = None, sort_direction: SortDirectionOrStr | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAccountForSnapshotResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.child_accounts.get_child_accounts_get_for_snapshots()
    # TODO: Handle 'response' of type ListAccountForSnapshotResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChildAccountsGetForSnapshotsErrorBody
```

**Async**

```python
try:
    response = await async_client.child_accounts.get_child_accounts_get_for_snapshots()
    # TODO: Handle 'response' of type ListAccountForSnapshotResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChildAccountsGetForSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sort_by</code> | <code>str \| None</code> | Field to sort by (e.g. date_time)<br>**Default**: <code>None</code> |
| <code>sort_direction</code> | <code>[SortDirectionOrStr](activecampaign/models/enums/sort_direction.py) \| None</code> | Sort direction: asc or desc<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | Filter accounts by name<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAccountForSnapshotResponse](activecampaign/models/list_account_for_snapshot_response.py)</code> -- Get List of Accounts for snapshots

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetChildAccountsGetForSnapshotsErrorBody](activecampaign/errors/get_child_accounts_get_for_snapshots_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 503 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_child_accounts_get_list(*, search: str | None = None, id_: int | None = None, page: int | None = 1, limit: int | None = 20, is_archived: bool | None = None, sort_by: SortByOrStr | None = SortBy.UPDATED_AT, sort_direction: SortDirectionOrStr | None = SortDirection.DESC, request_options: RequestOptionsOrDict | None = None) -> ChildAccountListResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.child_accounts.get_child_accounts_get_list()
    # TODO: Handle 'response' of type ChildAccountListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChildAccountsGetListErrorBody
```

**Async**

```python
try:
    response = await async_client.child_accounts.get_child_accounts_get_list()
    # TODO: Handle 'response' of type ChildAccountListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChildAccountsGetListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>search</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>id_</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>20</code> |
| <code>is_archived</code> | <code>bool \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByOrStr](activecampaign/models/enums/sort_by.py) \| None</code> | Value sent with the request.<br>**Default**: <code>SortBy.UPDATED_AT</code> |
| <code>sort_direction</code> | <code>[SortDirectionOrStr](activecampaign/models/enums/sort_direction.py) \| None</code> | Value sent with the request.<br>**Default**: <code>SortDirection.DESC</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ChildAccountListResponse](activecampaign/models/child_account_list_response.py)</code> -- List of child accounts

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetChildAccountsGetListErrorBody](activecampaign/errors/get_child_accounts_get_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_child_accounts_create(body: CreateAccountRequest | CreateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For getting list of products use documentation here: https://www.activecampaign.com/partner/api/v2/example.php?call=/api/v1/products.
More detailed instructions can be found in Step 1 of this document: https://www.activecampaign.com/partner/api/v2/account_add_flow.php

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.child_accounts.post_child_accounts_create(
        CreateAccountRequest(
            account_name="some example string",
            name="some example string",
            email="user@example.com",
            notification="some example string",
            billing_interval=1,
            products=[
                ChildAccountsProduct(
                    code="some example string", tier="some example string", entitlements=[ProductEntitlementDto()]
                ),
            ],
            country="US",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostChildAccountsCreateErrorBody
```

**Async**

```python
try:
    await async_client.child_accounts.post_child_accounts_create(
        CreateAccountRequest(
            account_name="some example string",
            name="some example string",
            email="user@example.com",
            notification="some example string",
            billing_interval=1,
            products=[
                ChildAccountsProduct(
                    code="some example string", tier="some example string", entitlements=[ProductEntitlementDto()]
                ),
            ],
            country="US",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostChildAccountsCreateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateAccountRequest](activecampaign/models/create_account_request.py) \| [CreateAccountRequestDict](activecampaign/models/create_account_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PostChildAccountsCreateErrorBody](activecampaign/errors/post_child_accounts_create_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Contacts

> Source: [Contacts](activecampaign/apis/contacts.py)

<details>
<summary><code>def create_a_new_contact(*, body: ContactsRequest | ContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.create_a_new_contact(
        body=ContactsRequest(
            contact=ContactActiveCampaignApiV3ContactsApi(
                email="johndoe@example.com",
                first_name="John",
                last_name="Doe",
                phone="7223224241",
                field_values=[
                    {"field": "1", "value": "The Value for First Field"},
                    {"field": "6", "value": "2008-01-20"},
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type ContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateANewContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.create_a_new_contact(
        body=ContactsRequest(
            contact=ContactActiveCampaignApiV3ContactsApi(
                email="johndoe@example.com",
                first_name="John",
                last_name="Doe",
                phone="7223224241",
                field_values=[
                    {"field": "1", "value": "The Value for First Field"},
                    {"field": "6", "value": "2008-01-20"},
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type ContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateANewContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactsRequest](activecampaign/models/contacts_request.py) \| [ContactsRequestDict](activecampaign/models/contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsResponse](activecampaign/models/contacts_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateANewContactErrorBody](activecampaign/errors/create_a_new_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Contacts404ErrorModel](activecampaign/models/contacts404_error_model.py)</code> |
| 422 | <code>[Contacts422ErrorCreateANewContact](activecampaign/models/contacts422_error_create_a_new_contact.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_secondary_contact(*, body: ContactDealsRequest | ContactDealsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactDealsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new secondary contact for a deal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.create_a_secondary_contact(
        body=ContactDealsRequest(contact_deal=ContactDealContactDealsRequest(deal="2", contact="1"))
    )
    # TODO: Handle 'response' of type ContactDealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateASecondaryContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.create_a_secondary_contact(
        body=ContactDealsRequest(contact_deal=ContactDealContactDealsRequest(deal="2", contact="1"))
    )
    # TODO: Handle 'response' of type ContactDealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateASecondaryContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactDealsRequest](activecampaign/models/contact_deals_request.py) \| [ContactDealsRequestDict](activecampaign/models/contact_deals_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactDealsResponse](activecampaign/models/contact_deals_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateASecondaryContactErrorBody](activecampaign/errors/create_a_secondary_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[ContactDeals422ErrorModel](activecampaign/models/contact_deals422_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_contact_tag(*, body: ContactTagsRequest | ContactTagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactTagsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a contact tag object

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.create_contact_tag(body=ContactTagsRequest(contact_tag=ContactTag(contact=1, tag=20)))
    # TODO: Handle 'response' of type ContactTagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactTagErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.create_contact_tag(
        body=ContactTagsRequest(contact_tag=ContactTag(contact=1, tag=20))
    )
    # TODO: Handle 'response' of type ContactTagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactTagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactTagsRequest](activecampaign/models/contact_tags_request.py) \| [ContactTagsRequestDict](activecampaign/models/contact_tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactTagsResponse](activecampaign/models/contact_tags_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateContactTagErrorBody](activecampaign/errors/create_contact_tag_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactTags404ErrorCreateContactTag](activecampaign/models/contact_tags404_error_create_contact_tag.py)</code> |
| 422 | <code>[ContactTags422ErrorCreateContactTag](activecampaign/models/contact_tags422_error_create_contact_tag.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_new_contactautomation(*, body: ContactAutomationsRequest | ContactAutomationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactAutomationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.create_new_contactautomation(
        body=ContactAutomationsRequest(
            contact_automation=ContactAutomationContactAutomationsRequest(contact=117, automation=42)
        ),
    )
    # TODO: Handle 'response' of type ContactAutomationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNewContactautomationErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.create_new_contactautomation(
        body=ContactAutomationsRequest(
            contact_automation=ContactAutomationContactAutomationsRequest(contact=117, automation=42)
        ),
    )
    # TODO: Handle 'response' of type ContactAutomationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNewContactautomationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactAutomationsRequest](activecampaign/models/contact_automations_request.py) \| [ContactAutomationsRequestDict](activecampaign/models/contact_automations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactAutomationsResponse](activecampaign/models/contact_automations_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateNewContactautomationErrorBody](activecampaign/errors/create_new_contactautomation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[ContactAutomations403ErrorModel](activecampaign/models/contact_automations403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_contactautomation(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.delete_a_contactautomation(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAContactautomationErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.delete_a_contactautomation(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAContactautomationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contactAutomation to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAContactautomationErrorBody](activecampaign/errors/delete_a_contactautomation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[ContactAutomations403ErrorModel](activecampaign/models/contact_automations403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_secondary_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing secondary contact

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.delete_a_secondary_contact(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteASecondaryContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.delete_a_secondary_contact(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteASecondaryContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Secondary Contact's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteASecondaryContactErrorBody](activecampaign/errors/delete_a_secondary_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactDeals404ErrorModel](activecampaign/models/contact_deals404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing contact

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.delete_contact(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.delete_contact(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The contact id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteContactErrorBody](activecampaign/errors/delete_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Contacts404ErrorModel](activecampaign/models/contacts404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsResponseGetContact</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing contact

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.get_contact(1)
    # TODO: Handle 'response' of type ContactsResponseGetContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.get_contact(1)
    # TODO: Handle 'response' of type ContactsResponseGetContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsResponseGetContact](activecampaign/models/contacts_response_get_contact.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetContactErrorBody](activecampaign/errors/get_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Contacts404ErrorModel](activecampaign/models/contacts404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contacts_tracking_logsevents(contact_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ContactsTrackingLogsResponseGetContactsTrackingLogsevents</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a log of events for a Contact

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.get_contacts_tracking_logsevents("some example string")
    # TODO: Handle 'response' of type ContactsTrackingLogsResponseGetContactsTrackingLogsevents
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.contacts.get_contacts_tracking_logsevents("some example string")
    # TODO: Handle 'response' of type ContactsTrackingLogsResponseGetContactsTrackingLogsevents
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact_id</code> | <code>str</code> | The Contact's ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsTrackingLogsResponseGetContactsTrackingLogsevents](activecampaign/models/contacts_tracking_logs_response_get_contacts_tracking_logsevents.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_contact_automations(*, request_options: RequestOptionsOrDict | None = None) -> ContactAutomationsResponseListAllContactAutomations</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.list_all_contact_automations()
    # TODO: Handle 'response' of type ContactAutomationsResponseListAllContactAutomations
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.contacts.list_all_contact_automations()
    # TODO: Handle 'response' of type ContactAutomationsResponseListAllContactAutomations
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactAutomationsResponseListAllContactAutomations](activecampaign/models/contact_automations_response_list_all_contact_automations.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_contactautomations_for_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsContactAutomationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.list_all_contactautomations_for_contact(1)
    # TODO: Handle 'response' of type ContactsContactAutomationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllContactautomationsForContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.list_all_contactautomations_for_contact(1)
    # TODO: Handle 'response' of type ContactsContactAutomationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllContactautomationsForContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact to receive automations for |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsContactAutomationsResponse](activecampaign/models/contacts_contact_automations_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllContactautomationsForContactErrorBody](activecampaign/errors/list_all_contactautomations_for_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsContactAutomations404ErrorListAllContactautomationsForContact](activecampaign/models/contacts_contact_automations404_error_list_all_contactautomations_for_contact.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_contacts(*, ids: str | None = None, email: str | None = None, email_like: str | None = None, exclude: int | None = None, formid: int | None = None, id_greater: int | None = None, id_less: int | None = None, listid: str | None = None, phone: str | None = None, organization: int | None = None, search: str | None = "null", segmentid: str | None = None, seriesid: int | None = None, status: int | None = -1, tagid: int | None = None, filters_created_before: Date | None = None, filters_created_after: Date | None = None, filters_updated_before: Date | None = None, filters_updated_after: Date | None = None, waitid: int | None = None, orders_id: OrdersIdOrStr | None = None, orders_cdate: OrdersCdateOrStr | None = None, orders_email: OrdersEmailOrStr | None = None, orders_first_name: OrdersFirstNameOrStr | None = None, orders_last_name: OrdersLastNameOrStr | None = None, orders_name: OrdersNameOrStr | None = None, orders_score: OrdersScoreOrStr | None = None, in_group_lists: str | None = None, force_query: ForceQueryOrInt | None = ForceQuery.VALUE_0, sort_id: float | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactsResponseListAllContactsOneOf</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this API endpoint to list all contacts, search contacts, or filter contacts by many criteria. For example, search for specific contacts by email, list, account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.list_all_contacts()
    # TODO: Handle 'response' of type ContactsResponseListAllContactsOneOf
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.list_all_contacts()
    # TODO: Handle 'response' of type ContactsResponseListAllContactsOneOf
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ids</code> | <code>str \| None</code> | Filter contacts by ID. Can be repeated for multiple IDs. Example: ids[]=1&ids[]=2&ids[]=42<br>**Default**: <code>None</code> |
| <code>email</code> | <code>str \| None</code> | Email address of the contact you want to get<br>**Default**: <code>None</code> |
| <code>email_like</code> | <code>str \| None</code> | Filter contacts that contain the given value in the email address<br>**Default**: <code>None</code> |
| <code>exclude</code> | <code>int \| None</code> | Exclude from the response the contact with the given ID<br>**Default**: <code>None</code> |
| <code>formid</code> | <code>int \| None</code> | Filter contacts associated with the given form<br>**Default**: <code>None</code> |
| <code>id_greater</code> | <code>int \| None</code> | Only include contacts with an ID greater than the given ID<br>**Default**: <code>None</code> |
| <code>id_less</code> | <code>int \| None</code> | Only include contacts with an ID less than the given ID<br>**Default**: <code>None</code> |
| <code>listid</code> | <code>str \| None</code> | Filter contacts associated with the given list<br>**Default**: <code>None</code> |
| <code>phone</code> | <code>str \| None</code> | Filter contacts where the phone number starts with the given value<br>**Default**: <code>None</code> |
| <code>organization</code> | <code>int \| None</code> | (Deprecated) Please use Account-Contact end points. Filter contacts associated with the given organization ID<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | Filter contacts that match the given value in the contact names, organization, phone or email<br>**Default**: <code>"null"</code> |
| <code>segmentid</code> | <code>str \| None</code> | Return only contacts that match a list segment. The first API call within 1 hour or an API call with the param `forceQuery=1` will kick off an new segment request. When the segment results are ready, subsequent API calls without the `forceQuery` param will return contacts that match the segment - timeout 1hr)<br>**Default**: <code>None</code> |
| <code>seriesid</code> | <code>int \| None</code> | Filter contacts associated with the given automation<br>**Default**: <code>None</code> |
| <code>status</code> | <code>int \| None</code> | See [available values](https://developers.activecampaign.com/reference/contact)<br>**Default**: <code>-1</code> |
| <code>tagid</code> | <code>int \| None</code> | Filter contacts associated with the given tag<br>**Default**: <code>None</code> |
| <code>filters_created_before</code> | <code>Date \| None</code> | Filter contacts that were created prior to this date<br>**Default**: <code>None</code> |
| <code>filters_created_after</code> | <code>Date \| None</code> | Filter contacts that were created after this date<br>**Default**: <code>None</code> |
| <code>filters_updated_before</code> | <code>Date \| None</code> | Filter contacts that were updated before this date<br>**Default**: <code>None</code> |
| <code>filters_updated_after</code> | <code>Date \| None</code> | Filter contacts that were updated after this date<br>**Default**: <code>None</code> |
| <code>waitid</code> | <code>int \| None</code> | Filter by contacts in the wait queue of an automation block<br>**Default**: <code>None</code> |
| <code>orders_id</code> | <code>[OrdersIdOrStr](activecampaign/models/enums/orders_id.py) \| None</code> | Order contacts by unique ID<br>**Default**: <code>None</code> |
| <code>orders_cdate</code> | <code>[OrdersCdateOrStr](activecampaign/models/enums/orders_cdate.py) \| None</code> | Order contacts by creation date<br>**Default**: <code>None</code> |
| <code>orders_email</code> | <code>[OrdersEmailOrStr](activecampaign/models/enums/orders_email.py) \| None</code> | Order contacts by email<br>**Default**: <code>None</code> |
| <code>orders_first_name</code> | <code>[OrdersFirstNameOrStr](activecampaign/models/enums/orders_first_name.py) \| None</code> | Order contacts by first name<br>**Default**: <code>None</code> |
| <code>orders_last_name</code> | <code>[OrdersLastNameOrStr](activecampaign/models/enums/orders_last_name.py) \| None</code> | Order contacts by last name<br>**Default**: <code>None</code> |
| <code>orders_name</code> | <code>[OrdersNameOrStr](activecampaign/models/enums/orders_name.py) \| None</code> | Order contacts by full name<br>**Default**: <code>None</code> |
| <code>orders_score</code> | <code>[OrdersScoreOrStr](activecampaign/models/enums/orders_score.py) \| None</code> | Order contacts by score. Must be used in conjunction with the `sortId` parameter<br>**Default**: <code>None</code> |
| <code>in_group_lists</code> | <code>str \| None</code> | Set this to "true" in order to return only contacts that the current user has permissions to see.<br>**Default**: <code>None</code> |
| <code>force_query</code> | <code>[ForceQueryOrInt](activecampaign/models/enums/force_query.py) \| None</code> | If present and equal to 1, a new segment request is kicked off which will return an updated result set. Otherwise, a segmented API request with a consistent sorting will return the same results for 1 hour. Note that re-ordering the results will also cause an updated result set to be returned.<br>**Default**: <code>ForceQuery.VALUE_0</code> |
| <code>sort_id</code> | <code>float \| None</code> | If sorting results by a score or custom field, this parameter holds the id of the score or custom field respectively<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsResponseListAllContactsOneOf](activecampaign/models/unions/contacts_response_list_all_contacts_one_of.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllContactsErrorBody](activecampaign/errors/list_all_contacts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_secondary_contacts(*, request_options: RequestOptionsOrDict | None = None) -> ContactDealsResponseListAllSecondaryContacts</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all secondary contacts

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.list_all_secondary_contacts()
    # TODO: Handle 'response' of type ContactDealsResponseListAllSecondaryContacts
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllSecondaryContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.list_all_secondary_contacts()
    # TODO: Handle 'response' of type ContactDealsResponseListAllSecondaryContacts
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllSecondaryContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactDealsResponseListAllSecondaryContacts](activecampaign/models/contact_deals_response_list_all_secondary_contacts.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllSecondaryContactsErrorBody](activecampaign/errors/list_all_secondary_contacts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_a_contacts_tag(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a contact tag object

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.remove_a_contacts_tag(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveAContactsTagErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.remove_a_contacts_tag(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveAContactsTagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The contactTag id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RemoveAContactsTagErrorBody](activecampaign/errors/remove_a_contacts_tag_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactTags404ErrorRemoveAContactsTagModel](activecampaign/models/contact_tags404_error_remove_a_contacts_tag_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_contactautomation(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactAutomationsResponseRetrieveAContactautomation</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_a_contactautomation(1)
    # TODO: Handle 'response' of type ContactAutomationsResponseRetrieveAContactautomation
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAContactautomationErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_a_contactautomation(1)
    # TODO: Handle 'response' of type ContactAutomationsResponseRetrieveAContactautomation
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAContactautomationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contactAutomation to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactAutomationsResponseRetrieveAContactautomation](activecampaign/models/contact_automations_response_retrieve_a_contactautomation.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAContactautomationErrorBody](activecampaign/errors/retrieve_a_contactautomation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactAutomations404ErrorRetrieveAContactautomation](activecampaign/models/contact_automations404_error_retrieve_a_contactautomation.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_contacts_score_value(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsScoreValuesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_a_contacts_score_value(1)
    # TODO: Handle 'response' of type ContactsScoreValuesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAContactsScoreValueErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_a_contacts_score_value(1)
    # TODO: Handle 'response' of type ContactsScoreValuesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAContactsScoreValueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | id of the Contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsScoreValuesResponse](activecampaign/models/contacts_score_values_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAContactsScoreValueErrorBody](activecampaign/errors/retrieve_a_contacts_score_value_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsScoreValues404ErrorRetrieveAContactsScoreValue](activecampaign/models/contacts_score_values404_error_retrieve_a_contacts_score_value.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_secondary_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactDealsResponseRetrieveASecondaryContact</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing secondary contact

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_a_secondary_contact(1)
    # TODO: Handle 'response' of type ContactDealsResponseRetrieveASecondaryContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveASecondaryContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_a_secondary_contact(1)
    # TODO: Handle 'response' of type ContactDealsResponseRetrieveASecondaryContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveASecondaryContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Secondary Contact's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactDealsResponseRetrieveASecondaryContact](activecampaign/models/contact_deals_response_retrieve_a_secondary_contact.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveASecondaryContactErrorBody](activecampaign/errors/retrieve_a_secondary_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactDeals404ErrorModel](activecampaign/models/contact_deals404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_account_contacts(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsAccountContactsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_account_contacts(1)
    # TODO: Handle 'response' of type ContactsAccountContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactAccountContactsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_account_contacts(1)
    # TODO: Handle 'response' of type ContactsAccountContactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactAccountContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsAccountContactsResponse](activecampaign/models/contacts_account_contacts_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactAccountContactsErrorBody](activecampaign/errors/retrieve_contact_account_contacts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsAccountContacts404ErrorRetrieveContactAccountContacts](activecampaign/models/contacts_account_contacts404_error_retrieve_contact_account_contacts.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_automation_entry_counts(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsAutomationEntryCountsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_automation_entry_counts(1)
    # TODO: Handle 'response' of type ContactsAutomationEntryCountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactAutomationEntryCountsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_automation_entry_counts(1)
    # TODO: Handle 'response' of type ContactsAutomationEntryCountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactAutomationEntryCountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsAutomationEntryCountsResponse](activecampaign/models/contacts_automation_entry_counts_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactAutomationEntryCountsErrorBody](activecampaign/errors/retrieve_contact_automation_entry_counts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts](activecampaign/models/contacts_automation_entry_counts404_error_retrieve_contact_automation_entry_counts.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_bounce_logs(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsBounceLogsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_bounce_logs(1)
    # TODO: Handle 'response' of type ContactsBounceLogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactBounceLogsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_bounce_logs(1)
    # TODO: Handle 'response' of type ContactsBounceLogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactBounceLogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsBounceLogsResponse](activecampaign/models/contacts_bounce_logs_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactBounceLogsErrorBody](activecampaign/errors/retrieve_contact_bounce_logs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsBounceLogs404ErrorRetrieveContactBounceLogs](activecampaign/models/contacts_bounce_logs404_error_retrieve_contact_bounce_logs.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_data(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsContactDataResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_data(1)
    # TODO: Handle 'response' of type ContactsContactDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactDataErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_data(1)
    # TODO: Handle 'response' of type ContactsContactDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsContactDataResponse](activecampaign/models/contacts_contact_data_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactDataErrorBody](activecampaign/errors/retrieve_contact_data_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsContactData404ErrorRetrieveContactData](activecampaign/models/contacts_contact_data404_error_retrieve_contact_data.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_deals(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsDealsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_deals(1)
    # TODO: Handle 'response' of type ContactsDealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactDealsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_deals(1)
    # TODO: Handle 'response' of type ContactsDealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactDealsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsDealsResponse](activecampaign/models/contacts_deals_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactDealsErrorBody](activecampaign/errors/retrieve_contact_deals_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsDeals404ErrorRetrieveContactDeals](activecampaign/models/contacts_deals404_error_retrieve_contact_deals.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_deals_list(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsContactDealsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_deals_list(1)
    # TODO: Handle 'response' of type ContactsContactDealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactDealsListErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_deals_list(1)
    # TODO: Handle 'response' of type ContactsContactDealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactDealsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsContactDealsResponse](activecampaign/models/contacts_contact_deals_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactDealsListErrorBody](activecampaign/errors/retrieve_contact_deals_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsContactDeals404ErrorRetrieveContactDealsList](activecampaign/models/contacts_contact_deals404_error_retrieve_contact_deals_list.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_field_values(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsFieldValuesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_field_values(1)
    # TODO: Handle 'response' of type ContactsFieldValuesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactFieldValuesErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_field_values(1)
    # TODO: Handle 'response' of type ContactsFieldValuesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactFieldValuesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsFieldValuesResponse](activecampaign/models/contacts_field_values_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactFieldValuesErrorBody](activecampaign/errors/retrieve_contact_field_values_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsFieldValues404ErrorRetrieveContactFieldValues](activecampaign/models/contacts_field_values404_error_retrieve_contact_field_values.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_geo_ips(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsGeoIpsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_geo_ips(1)
    # TODO: Handle 'response' of type ContactsGeoIpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactGeoIpsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_geo_ips(1)
    # TODO: Handle 'response' of type ContactsGeoIpsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactGeoIpsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsGeoIpsResponse](activecampaign/models/contacts_geo_ips_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactGeoIpsErrorBody](activecampaign/errors/retrieve_contact_geo_ips_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsGeoIps404ErrorRetrieveContactGeoIps](activecampaign/models/contacts_geo_ips404_error_retrieve_contact_geo_ips.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_goals(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsContactGoalsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_goals(1)
    # TODO: Handle 'response' of type ContactsContactGoalsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactGoalsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_goals(1)
    # TODO: Handle 'response' of type ContactsContactGoalsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactGoalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsContactGoalsResponse](activecampaign/models/contacts_contact_goals_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactGoalsErrorBody](activecampaign/errors/retrieve_contact_goals_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsContactGoals404ErrorRetrieveContactGoals](activecampaign/models/contacts_contact_goals404_error_retrieve_contact_goals.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_list_memberships(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsContactListsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_list_memberships(1)
    # TODO: Handle 'response' of type ContactsContactListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactListMembershipsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_list_memberships(1)
    # TODO: Handle 'response' of type ContactsContactListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactListMembershipsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsContactListsResponse](activecampaign/models/contacts_contact_lists_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactListMembershipsErrorBody](activecampaign/errors/retrieve_contact_list_memberships_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsContactLists404ErrorRetrieveContactListMemberships](activecampaign/models/contacts_contact_lists404_error_retrieve_contact_list_memberships.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_logs(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsContactLogsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_logs(1)
    # TODO: Handle 'response' of type ContactsContactLogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactLogsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_logs(1)
    # TODO: Handle 'response' of type ContactsContactLogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactLogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsContactLogsResponse](activecampaign/models/contacts_contact_logs_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactLogsErrorBody](activecampaign/errors/retrieve_contact_logs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsContactLogs404ErrorRetrieveContactLogs](activecampaign/models/contacts_contact_logs404_error_retrieve_contact_logs.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_notes(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsNotesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_notes(1)
    # TODO: Handle 'response' of type ContactsNotesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactNotesErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_notes(1)
    # TODO: Handle 'response' of type ContactsNotesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactNotesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsNotesResponse](activecampaign/models/contacts_notes_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactNotesErrorBody](activecampaign/errors/retrieve_contact_notes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsNotes404ErrorRetrieveContactNotes](activecampaign/models/contacts_notes404_error_retrieve_contact_notes.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_organization(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsOrganizationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_organization(1)
    # TODO: Handle 'response' of type ContactsOrganizationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactOrganizationErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_organization(1)
    # TODO: Handle 'response' of type ContactsOrganizationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsOrganizationResponse](activecampaign/models/contacts_organization_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactOrganizationErrorBody](activecampaign/errors/retrieve_contact_organization_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsOrganization404ErrorRetrieveContactOrganization](activecampaign/models/contacts_organization404_error_retrieve_contact_organization.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_plus_append(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsPlusAppendResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_plus_append(1)
    # TODO: Handle 'response' of type ContactsPlusAppendResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactPlusAppendErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_plus_append(1)
    # TODO: Handle 'response' of type ContactsPlusAppendResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactPlusAppendErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsPlusAppendResponse](activecampaign/models/contacts_plus_append_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactPlusAppendErrorBody](activecampaign/errors/retrieve_contact_plus_append_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsPlusAppend404ErrorRetrieveContactPlusAppend](activecampaign/models/contacts_plus_append404_error_retrieve_contact_plus_append.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_contact_tracking_logs(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ContactsTrackingLogsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.retrieve_contact_tracking_logs(1)
    # TODO: Handle 'response' of type ContactsTrackingLogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactTrackingLogsErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.retrieve_contact_tracking_logs(1)
    # TODO: Handle 'response' of type ContactsTrackingLogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveContactTrackingLogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsTrackingLogsResponse](activecampaign/models/contacts_tracking_logs_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveContactTrackingLogsErrorBody](activecampaign/errors/retrieve_contact_tracking_logs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs](activecampaign/models/contacts_tracking_logs404_error_retrieve_contact_tracking_logs.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def sync_a_contacts_data(*, body: ContactSyncRequest | ContactSyncRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactSyncResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.sync_a_contacts_data(
        body=ContactSyncRequest(
            contact=ContactContactSyncRequest(
                email="jondoe@example.com",
                first_name="John",
                last_name="Doe",
                phone="7223224241",
                field_values=[
                    {"field": "1", "value": "The Value for First Field"},
                    {"field": "6", "value": "2008-01-20"},
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type ContactSyncResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SyncAContactsDataErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.sync_a_contacts_data(
        body=ContactSyncRequest(
            contact=ContactContactSyncRequest(
                email="jondoe@example.com",
                first_name="John",
                last_name="Doe",
                phone="7223224241",
                field_values=[
                    {"field": "1", "value": "The Value for First Field"},
                    {"field": "6", "value": "2008-01-20"},
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type ContactSyncResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SyncAContactsDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactSyncRequest](activecampaign/models/contact_sync_request.py) \| [ContactSyncRequestDict](activecampaign/models/contact_sync_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactSyncResponse](activecampaign/models/contact_sync_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[SyncAContactsDataErrorBody](activecampaign/errors/sync_a_contacts_data_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_contact_new(id_: int, *, body: ContactsRequestUpdateAContactNew | ContactsRequestUpdateAContactNewDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactsResponseUpdateAContactNew</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.update_a_contact_new(
        1,
        body=ContactsRequestUpdateAContactNew(
            contact=ContactContactsRequest(
                email="johndoe@example.com",
                first_name="John",
                last_name="Doe",
                field_values=[
                    {"field": "1", "value": "The Value for First Field"},
                    {"field": "6", "value": "2008-01-20"},
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type ContactsResponseUpdateAContactNew
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAContactNewErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.update_a_contact_new(
        1,
        body=ContactsRequestUpdateAContactNew(
            contact=ContactContactsRequest(
                email="johndoe@example.com",
                first_name="John",
                last_name="Doe",
                field_values=[
                    {"field": "1", "value": "The Value for First Field"},
                    {"field": "6", "value": "2008-01-20"},
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type ContactsResponseUpdateAContactNew
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAContactNewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the contact to update |
| <code>body</code> | <code>[ContactsRequestUpdateAContactNew](activecampaign/models/contacts_request_update_a_contact_new.py) \| [ContactsRequestUpdateAContactNewDict](activecampaign/models/contacts_request_update_a_contact_new.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactsResponseUpdateAContactNew](activecampaign/models/contacts_response_update_a_contact_new.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateAContactNewErrorBody](activecampaign/errors/update_a_contact_new_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Contacts404ErrorModel](activecampaign/models/contacts404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_secondary_contact(id_: int, *, body: ContactDealsRequestUpdateASecondaryContact | ContactDealsRequestUpdateASecondaryContactDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactDealsResponseUpdateASecondaryContactWithDeals</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing secondary contact

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.update_a_secondary_contact(
        1,
        body=ContactDealsRequestUpdateASecondaryContact(
            contact_deal=ContactDealContactDealsRequestUpdateASecondaryContact(deal="1", contact="4", role=1)
        ),
    )
    # TODO: Handle 'response' of type ContactDealsResponseUpdateASecondaryContactWithDeals
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateASecondaryContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.update_a_secondary_contact(
        1,
        body=ContactDealsRequestUpdateASecondaryContact(
            contact_deal=ContactDealContactDealsRequestUpdateASecondaryContact(deal="1", contact="4", role=1)
        ),
    )
    # TODO: Handle 'response' of type ContactDealsResponseUpdateASecondaryContactWithDeals
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateASecondaryContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Secondary Contact's id |
| <code>body</code> | <code>[ContactDealsRequestUpdateASecondaryContact](activecampaign/models/contact_deals_request_update_a_secondary_contact.py) \| [ContactDealsRequestUpdateASecondaryContactDict](activecampaign/models/contact_deals_request_update_a_secondary_contact.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactDealsResponseUpdateASecondaryContactWithDeals](activecampaign/models/contact_deals_response_update_a_secondary_contact_with_deals.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateASecondaryContactErrorBody](activecampaign/errors/update_a_secondary_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContactDeals404ErrorModel](activecampaign/models/contact_deals404_error_model.py)</code> |
| 422 | <code>[ContactDeals422ErrorModel](activecampaign/models/contact_deals422_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_list_status_for_contact(*, body: ContactListsRequest | ContactListsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ContactListsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Subscribe a contact to a list or unsubscribe a contact from a list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.contacts.update_list_status_for_contact(
        body=ContactListsRequest(contact_list=ContactListContactListsRequest(list_="2", contact="1", status="1"))
    )
    # TODO: Handle 'response' of type ContactListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateListStatusForContactErrorBody
```

**Async**

```python
try:
    response = await async_client.contacts.update_list_status_for_contact(
        body=ContactListsRequest(contact_list=ContactListContactListsRequest(list_="2", contact="1", status="1"))
    )
    # TODO: Handle 'response' of type ContactListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateListStatusForContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ContactListsRequest](activecampaign/models/contact_lists_request.py) \| [ContactListsRequestDict](activecampaign/models/contact_lists_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContactListsResponse](activecampaign/models/contact_lists_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateListStatusForContactErrorBody](activecampaign/errors/update_list_status_for_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Conversations

> Source: [Conversations](activecampaign/apis/conversations.py)

<details>
<summary><code>def list_conversations(*, contact: UUID | None = None, page: int | None = None, page_size: int | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedConversationReadSimpleList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Conversations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.conversations.list_conversations(contact=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"))
    # TODO: Handle 'response' of type PaginatedConversationReadSimpleList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.conversations.list_conversations(contact=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"))
    # TODO: Handle 'response' of type PaginatedConversationReadSimpleList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact</code> | <code>UUID \| None</code> | A Contact Id to filter the Conversations and only get those from that Contact.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | A page number within the paginated result set.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | Number of results to return per page.<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | A search term.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PaginatedConversationReadSimpleList](activecampaign/models/paginated_conversation_read_simple_list.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def partially_update_a_conversation(id_template: UUID, *, id_: str | None = None, contact: UUID | None = None, status: ConversationStatusEnumOrStr | None = None, assigned: list[UserBasicEdit | UserBasicEditDict] | None = None, tags: list[ConversationTag | ConversationTagDict] | None = None, created_on: RFC3339DateTime | None = None, source: ConversationSourceEnumOrStr | None = None, assigned_team: int | None = None, channel: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ConversationEdit</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially update a Conversation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.conversations.partially_update_a_conversation(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ConversationEdit
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.conversations.partially_update_a_conversation(
        UUID("00000000-0000-0000-0000-000000000000")
    )
    # TODO: Handle 'response' of type ConversationEdit
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_template</code> | <code>UUID</code> | Value sent with the request. |
| <code>id_</code> | <code>str \| None</code> | The UUID of the Conversation.<br>**Default**: <code>None</code> |
| <code>contact</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[ConversationStatusEnumOrStr](activecampaign/models/enums/conversation_status_enum.py) \| None</code> | * `CREATED` - Created<br>* `FLOW` - Flow<br>* `NEW` - New<br>* `IN_PROGRESS` - In Progress<br>* `RESOLVED` - Resolved<br>* `CLOSED` - Closed<br>**Default**: <code>None</code> |
| <code>assigned</code> | <code>list&#91;[UserBasicEdit](activecampaign/models/user_basic_edit.py) \| [UserBasicEditDict](activecampaign/models/user_basic_edit.py)&#93; \| None</code> | The Users assigned to the Conversation.<br>**Default**: <code>None</code> |
| <code>tags</code> | <code>list&#91;[ConversationTag](activecampaign/models/conversation_tag.py) \| [ConversationTagDict](activecampaign/models/conversation_tag.py)&#93; \| None</code> | The Tags assigned to the Conversation.<br>**Default**: <code>None</code> |
| <code>created_on</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>source</code> | <code>[ConversationSourceEnumOrStr](activecampaign/models/enums/conversation_source_enum.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>assigned_team</code> | <code>int \| None</code> | The ID of the Team assigned to the Conversation.<br>**Default**: <code>None</code> |
| <code>channel</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConversationEdit](activecampaign/models/conversation_edit.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_conversation(id_template: UUID, id_: str, contact: UUID, assigned: list[UserBasicEdit | UserBasicEditDict], created_on: RFC3339DateTime, source: ConversationSourceEnumOrStr, *, status: ConversationStatusEnumOrStr | None = None, tags: list[ConversationTag | ConversationTagDict] | None = None, assigned_team: int | None = None, channel: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ConversationEdit</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a Conversation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.conversations.update_a_conversation(
        UUID("00000000-0000-0000-0000-000000000000"),
        "some example string",
        UUID("00000000-0000-0000-0000-000000000000"),
        [UserBasicEdit(id=1)],
        datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
        ConversationSourceEnum.INBOX,
    )
    # TODO: Handle 'response' of type ConversationEdit
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.conversations.update_a_conversation(
        UUID("00000000-0000-0000-0000-000000000000"),
        "some example string",
        UUID("00000000-0000-0000-0000-000000000000"),
        [UserBasicEdit(id=1)],
        datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
        ConversationSourceEnum.INBOX,
    )
    # TODO: Handle 'response' of type ConversationEdit
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_template</code> | <code>UUID</code> | Value sent with the request. |
| <code>id_</code> | <code>str</code> | The UUID of the Conversation. |
| <code>contact</code> | <code>UUID</code> | Value sent with the request. |
| <code>assigned</code> | <code>list&#91;[UserBasicEdit](activecampaign/models/user_basic_edit.py) \| [UserBasicEditDict](activecampaign/models/user_basic_edit.py)&#93;</code> | The Users assigned to the Conversation. |
| <code>created_on</code> | <code>RFC3339DateTime</code> | Value sent with the request. |
| <code>source</code> | <code>[ConversationSourceEnumOrStr](activecampaign/models/enums/conversation_source_enum.py)</code> | Value sent with the request. |
| <code>status</code> | <code>[ConversationStatusEnumOrStr](activecampaign/models/enums/conversation_status_enum.py) \| None</code> | * `CREATED` - Created<br>* `FLOW` - Flow<br>* `NEW` - New<br>* `IN_PROGRESS` - In Progress<br>* `RESOLVED` - Resolved<br>* `CLOSED` - Closed<br>**Default**: <code>None</code> |
| <code>tags</code> | <code>list&#91;[ConversationTag](activecampaign/models/conversation_tag.py) \| [ConversationTagDict](activecampaign/models/conversation_tag.py)&#93; \| None</code> | The Tags assigned to the Conversation.<br>**Default**: <code>None</code> |
| <code>assigned_team</code> | <code>int \| None</code> | The ID of the Team assigned to the Conversation.<br>**Default**: <code>None</code> |
| <code>channel</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConversationEdit](activecampaign/models/conversation_edit.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## CountHistory

> Source: [CountHistory](activecampaign/apis/count_history.py)

<details>
<summary><code>def get_count_history_by_segment_id(segment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> SegmentCountHistoryResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Up to 50 results will be returned at once. To get the next page, request again with the last result's timestamp formatted as an EPOCH seconds value

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.count_history.get_count_history_by_segment_id("some example string")
    # TODO: Handle 'response' of type SegmentCountHistoryResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCountHistoryBySegmentIdErrorBody
```

**Async**

```python
try:
    response = await async_client.count_history.get_count_history_by_segment_id("some example string")
    # TODO: Handle 'response' of type SegmentCountHistoryResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCountHistoryBySegmentIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | A segment id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SegmentCountHistoryResponseRootDo](activecampaign/models/segment_count_history_response_root_do.py)</code> -- An array of segment count history results

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCountHistoryBySegmentIdErrorBody](activecampaign/errors/get_count_history_by_segment_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorResponseRootDo](activecampaign/models/error_response_root_do.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_count_history_with_timestamp(segment_id: str, timestamp: float, *, request_options: RequestOptionsOrDict | None = None) -> SegmentCountHistoryResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Up to 50 results will be returned at once. To get the next page, request again with the last result's timestamp formatted as an EPOCH seconds value

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.count_history.get_count_history_with_timestamp("some example string", 1.5)
    # TODO: Handle 'response' of type SegmentCountHistoryResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCountHistoryWithTimestampErrorBody
```

**Async**

```python
try:
    response = await async_client.count_history.get_count_history_with_timestamp("some example string", 1.5)
    # TODO: Handle 'response' of type SegmentCountHistoryResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCountHistoryWithTimestampErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | A segment id |
| <code>timestamp</code> | <code>float</code> | Epoch seconds. Exclusive. Retrieves up to 50 segment count history records that occurred before this point in time |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SegmentCountHistoryResponseRootDo](activecampaign/models/segment_count_history_response_root_do.py)</code> -- An array of segment count history results

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCountHistoryWithTimestampErrorBody](activecampaign/errors/get_count_history_with_timestamp_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorResponseRootDo](activecampaign/models/error_response_root_do.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Credits

> Source: [Credits](activecampaign/apis/credits.py)

<details>
<summary><code>def get_sms_credit_data(*, request_options: RequestOptionsOrDict | None = None) -> CreditsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve the current period's sms credit usage and remaining balance

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.credits.get_sms_credit_data()
    # TODO: Handle 'response' of type CreditsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.credits.get_sms_credit_data()
    # TODO: Handle 'response' of type CreditsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreditsResponse](activecampaign/models/credits_response.py)</code> -- Sms Credits for this period

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## CustomObjects

> Source: [CustomObjects](activecampaign/apis/custom_objects.py)

<details>
<summary><code>def create_a_child_schema(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> CustomObjectsSchemasChildResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.create_a_child_schema("some example string")
    # TODO: Handle 'response' of type CustomObjectsSchemasChildResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAChildSchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.create_a_child_schema("some example string")
    # TODO: Handle 'response' of type CustomObjectsSchemasChildResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAChildSchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Id of the parent schema the new child schema will extend |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsSchemasChildResponse](activecampaign/models/custom_objects_schemas_child_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateAChildSchemaErrorBody](activecampaign/errors/create_a_child_schema_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_public_schema(*, body: CustomObjectsSchemasPublicRequest | CustomObjectsSchemasPublicRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CustomObjectsSchemasPublicResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.create_a_public_schema(
        body=CustomObjectsSchemasPublicRequest(
            schema_value=SchemaCustomObjectsSchemasPublicRequest(
                slug="event-tickets",
                app_id="cxapp-studio-app-id",
                labels=LabelsVariantJltayb(singular="Event Ticket", plural="Event Tickets"),
                description="Event Tickets",
                fields=[
                    FieldWithSlug(
                        id="name", labels=LabelsVariantJltayb(singular="Name", plural="Names"), type_="textarea"
                    ),
                ],
                relationships=[
                    Relationships(
                        id="primary-contact",
                        labels=LabelsVariantJltayb(singular="Primary Contact", plural="Primary Contacts"),
                        description="Primary contact that owns a ticket",
                        namespace="contacts",
                    ),
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type CustomObjectsSchemasPublicResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAPublicSchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.create_a_public_schema(
        body=CustomObjectsSchemasPublicRequest(
            schema_value=SchemaCustomObjectsSchemasPublicRequest(
                slug="event-tickets",
                app_id="cxapp-studio-app-id",
                labels=LabelsVariantJltayb(singular="Event Ticket", plural="Event Tickets"),
                description="Event Tickets",
                fields=[
                    FieldWithSlug(
                        id="name", labels=LabelsVariantJltayb(singular="Name", plural="Names"), type_="textarea"
                    ),
                ],
                relationships=[
                    Relationships(
                        id="primary-contact",
                        labels=LabelsVariantJltayb(singular="Primary Contact", plural="Primary Contacts"),
                        description="Primary contact that owns a ticket",
                        namespace="contacts",
                    ),
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type CustomObjectsSchemasPublicResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAPublicSchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomObjectsSchemasPublicRequest](activecampaign/models/custom_objects_schemas_public_request.py) \| [CustomObjectsSchemasPublicRequestDict](activecampaign/models/custom_objects_schemas_public_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsSchemasPublicResponse](activecampaign/models/custom_objects_schemas_public_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateAPublicSchemaErrorBody](activecampaign/errors/create_a_public_schema_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_schema(*, body: CustomObjectsSchemasRequest | CustomObjectsSchemasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CustomObjectsSchemasResponseWithSchema</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.create_a_schema(
        body=CustomObjectsSchemasRequest(
            schema_value=SchemaCustomObjectsSchemasRequest(
                slug="my-object",
                labels=LabelsSchema(singular="My Object", plural="My Objects"),
                description="Sample Schema",
                fields=[
                    FieldWithSlug(
                        id="my-number-field",
                        labels=LabelsVariantJltayb(singular="Number", plural="Numbers"),
                        type_="number",
                        scale=0,
                    ),
                ],
                relationships=[
                    RelationshipSchema(
                        id="primary-contact",
                        labels=LabelsVariantJltayb(singular="Primary Contact", plural="Primary Contacts"),
                        description="Primary contact to this object",
                        namespace="contacts",
                        has_many=False,
                    ),
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type CustomObjectsSchemasResponseWithSchema
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateASchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.create_a_schema(
        body=CustomObjectsSchemasRequest(
            schema_value=SchemaCustomObjectsSchemasRequest(
                slug="my-object",
                labels=LabelsSchema(singular="My Object", plural="My Objects"),
                description="Sample Schema",
                fields=[
                    FieldWithSlug(
                        id="my-number-field",
                        labels=LabelsVariantJltayb(singular="Number", plural="Numbers"),
                        type_="number",
                        scale=0,
                    ),
                ],
                relationships=[
                    RelationshipSchema(
                        id="primary-contact",
                        labels=LabelsVariantJltayb(singular="Primary Contact", plural="Primary Contacts"),
                        description="Primary contact to this object",
                        namespace="contacts",
                        has_many=False,
                    ),
                ],
            ),
        ),
    )
    # TODO: Handle 'response' of type CustomObjectsSchemasResponseWithSchema
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateASchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomObjectsSchemasRequest](activecampaign/models/custom_objects_schemas_request.py) \| [CustomObjectsSchemasRequestDict](activecampaign/models/custom_objects_schemas_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsSchemasResponseWithSchema](activecampaign/models/custom_objects_schemas_response_with_schema.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateASchemaErrorBody](activecampaign/errors/create_a_schema_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[CustomObjectsSchemasResponseCreateASchema](activecampaign/models/unions/custom_objects_schemas_response_create_a_schema.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_or_update_record(schema_id: str, *, body: CustomObjectsRecordsRequest | CustomObjectsRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CustomObjectsRecordsResponseCreateOrUpdateRecord</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.create_or_update_record("some example string")
    # TODO: Handle 'response' of type CustomObjectsRecordsResponseCreateOrUpdateRecord
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateOrUpdateRecordErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.create_or_update_record("some example string")
    # TODO: Handle 'response' of type CustomObjectsRecordsResponseCreateOrUpdateRecord
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateOrUpdateRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_id</code> | <code>str</code> | ID of schema |
| <code>body</code> | <code>[CustomObjectsRecordsRequest](activecampaign/models/custom_objects_records_request.py) \| [CustomObjectsRecordsRequestDict](activecampaign/models/custom_objects_records_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsRecordsResponseCreateOrUpdateRecord](activecampaign/models/custom_objects_records_response_create_or_update_record.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateOrUpdateRecordErrorBody](activecampaign/errors/create_or_update_record_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CustomObjectsRecords400ErrorModel](activecampaign/models/custom_objects_records400_error_model.py)</code> |
| 422 | <code>[CustomObjectsRecords422ErrorCreateOrUpdateRecord](activecampaign/models/custom_objects_records422_error_create_or_update_record.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_field_1(schema_id: str, field_id: str, *, show_fields: str | None = "all", request_options: RequestOptionsOrDict | None = None) -> CustomObjectsSchemasFieldsResponseDeleteAField1</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deleting a schema field is an irreversible process.

Assuming a valid `202 Accepted` response is received, any associated field data on associated records will immediately be unavailable to the user. There may be a small delay if record requests are in the midst of processing when the field delete request is issued.

The deleted field id will *not* be immediately recycled for reuse. Users are encouraged to leverage the `?showFields=all` query parameter when programmatically creating new schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a `status: marked_for_deletion` attribute.

The field delete operation is only permitted for admin users.
Field deletion is not permitted on public or child schemas (private schemas only).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.delete_a_field_1("some example string", "some example string")
    # TODO: Handle 'response' of type CustomObjectsSchemasFieldsResponseDeleteAField1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.custom_objects.delete_a_field_1("some example string", "some example string")
    # TODO: Handle 'response' of type CustomObjectsSchemasFieldsResponseDeleteAField1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_id</code> | <code>str</code> | Schema ID of the field to be deleted |
| <code>field_id</code> | <code>str</code> | Field ID of the field to be deleted |
| <code>show_fields</code> | <code>str \| None</code> | Toggle which fields are shown in the response body of a schema (if there hidden due to e.g. recently being deleted). Omit this parameter entirely to hide fields by default.<br>**Default**: <code>"all"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsSchemasFieldsResponseDeleteAField1](activecampaign/models/unions/custom_objects_schemas_fields_response_delete_a_field1.py)</code> -- 202

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_record(schema_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.delete_a_record("some example string", "some example string")
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteARecordErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.delete_a_record("some example string", "some example string")
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteARecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_id</code> | <code>str</code> | ID of schema |
| <code>record_id</code> | <code>str</code> | ID of record |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 202

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteARecordErrorBody](activecampaign/errors/delete_a_record_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CustomObjectsRecords400ErrorModel](activecampaign/models/custom_objects_records400_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_record_by_external_id(schema_id: str, external_id: str, *, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.delete_a_record_by_external_id("some example string", "some example string")
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteARecordByExternalIdErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.delete_a_record_by_external_id(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteARecordByExternalIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_id</code> | <code>str</code> | ID of schema |
| <code>external_id</code> | <code>str</code> | External ID of record |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 202

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteARecordByExternalIdErrorBody](activecampaign/errors/delete_a_record_by_external_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId](activecampaign/models/custom_objects_records_external400_error_delete_a_record_by_external_id.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_schema(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.delete_a_schema("some example string")
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteASchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.delete_a_schema("some example string")
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteASchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Id of schema to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteASchemaErrorBody](activecampaign/errors/delete_a_schema_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[CustomObjectsSchemas404ErrorModel](activecampaign/models/custom_objects_schemas404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_single_record(schema_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None) -> CustomObjectsRecordsResponseGetASingleRecord</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.get_a_single_record("some example string", "some example string")
    # TODO: Handle 'response' of type CustomObjectsRecordsResponseGetASingleRecord
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetASingleRecordErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.get_a_single_record("some example string", "some example string")
    # TODO: Handle 'response' of type CustomObjectsRecordsResponseGetASingleRecord
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetASingleRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_id</code> | <code>str</code> | ID of schema |
| <code>record_id</code> | <code>str</code> | ID of record |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsRecordsResponseGetASingleRecord](activecampaign/models/custom_objects_records_response_get_a_single_record.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetASingleRecordErrorBody](activecampaign/errors/get_a_single_record_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CustomObjectsRecords400ErrorModel](activecampaign/models/custom_objects_records400_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_schemas(*, limit: int | None = 20, offset: int | None = 0, orders: list[str] | None = None, filters: str | None = None, show_fields: str | None = "all", request_options: RequestOptionsOrDict | None = None) -> CustomObjectsSchemasResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all schemas available within an account.

Users are encouraged to leverage the `?showFields=all` query parameter when programmatically creating new schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a `status: marked_for_deletion` attribute.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.list_all_schemas()
    # TODO: Handle 'response' of type CustomObjectsSchemasResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllSchemasErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.list_all_schemas()
    # TODO: Handle 'response' of type CustomObjectsSchemasResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllSchemasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | The number of schemas to retrieve for each API call. Maximum value is 100.<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Offset index of items to return<br>**Default**: <code>0</code> |
| <code>orders</code> | <code>list&#91;str&#93; \| None</code> | Array of sorting criteria to fetch items<br>**Default**: <code>None</code> |
| <code>filters</code> | <code>str \| None</code> | Filters schemas by different criteria<br>**Default**: <code>None</code> |
| <code>show_fields</code> | <code>str \| None</code> | Toggle which fields are shown in the response body of a schema (if there hidden due to e.g. recently being deleted). Omit this parameter entirely to hide fields by default.<br>**Default**: <code>"all"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsSchemasResponse](activecampaign/models/custom_objects_schemas_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllSchemasErrorBody](activecampaign/errors/list_all_schemas_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_records_created_from_a_schema(schema_id: str, *, limit: int | None = 20, offset: int | None = 0, filters: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> CustomObjectsRecordsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.list_records_created_from_a_schema("some example string")
    # TODO: Handle 'response' of type CustomObjectsRecordsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRecordsCreatedFromASchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.list_records_created_from_a_schema("some example string")
    # TODO: Handle 'response' of type CustomObjectsRecordsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRecordsCreatedFromASchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_id</code> | <code>str</code> | ID of schema |
| <code>limit</code> | <code>int \| None</code> | The number of records to return for each call. Maximum value is 100.<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Offset index of records to return<br>**Default**: <code>0</code> |
| <code>filters</code> | <code>list&#91;str&#93; \| None</code> | Use ?filters[relationships.{your-contact-relationship}][eq]={contactId} to filter records to a specific contact.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsRecordsResponse](activecampaign/models/custom_objects_records_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListRecordsCreatedFromASchemaErrorBody](activecampaign/errors/list_records_created_from_a_schema_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CustomObjectsRecords400ErrorModel](activecampaign/models/custom_objects_records400_error_model.py)</code> |
| 404 | <code>[CustomObjectsRecords404ErrorListRecordsCreatedFromASchema](activecampaign/models/custom_objects_records404_error_list_records_created_from_a_schema.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_schema(id_: str, *, show_fields: str | None = "all", request_options: RequestOptionsOrDict | None = None) -> CustomObjectsSchemasResponseWithSchema</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a specific schema by id.

Users are encouraged to leverage the `?showFields=all` query parameter when programmatically creating new schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a `status: marked_for_deletion` attribute.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.retrieve_a_schema("some example string")
    # TODO: Handle 'response' of type CustomObjectsSchemasResponseWithSchema
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveASchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.retrieve_a_schema("some example string")
    # TODO: Handle 'response' of type CustomObjectsSchemasResponseWithSchema
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveASchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Id of the Schema |
| <code>show_fields</code> | <code>str \| None</code> | Toggle which fields are shown in the response body of a schema (if there hidden due to e.g. recently being deleted). Omit this parameter entirely to hide fields by default.<br>**Default**: <code>"all"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsSchemasResponseWithSchema](activecampaign/models/custom_objects_schemas_response_with_schema.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveASchemaErrorBody](activecampaign/errors/retrieve_a_schema_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[CustomObjectsSchemas404ErrorModel](activecampaign/models/custom_objects_schemas404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_schema(schema_id: str, *, show_fields: str | None = "all", validate_only: bool | None = False, body: CustomObjectsSchemasRequestUpdateASchema | CustomObjectsSchemasRequestUpdateASchemaDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CustomObjectsSchemasResponseUpdateASchema</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Make an update to a given schema.

To delete a schema field, reference the field delete endpoint: https://developers.activecampaign.com/reference/delete-a-field-1

Users are encouraged to leverage the `?showFields=all` query parameter when programmatically creating new schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a `status: marked_for_deletion` attribute.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_objects.update_a_schema("some example string")
    # TODO: Handle 'response' of type CustomObjectsSchemasResponseUpdateASchema
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateASchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_objects.update_a_schema("some example string")
    # TODO: Handle 'response' of type CustomObjectsSchemasResponseUpdateASchema
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateASchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_id</code> | <code>str</code> | Id of Schema being updated |
| <code>show_fields</code> | <code>str \| None</code> | Toggle which fields are shown in the response body of a schema (if there hidden due to e.g. recently being deleted). Omit this parameter entirely to hide fields by default.<br>**Default**: <code>"all"</code> |
| <code>validate_only</code> | <code>bool \| None</code> | When set to `true` the API will validate the schema update without saving changes<br>**Default**: <code>False</code> |
| <code>body</code> | <code>[CustomObjectsSchemasRequestUpdateASchema](activecampaign/models/custom_objects_schemas_request_update_a_schema.py) \| [CustomObjectsSchemasRequestUpdateASchemaDict](activecampaign/models/custom_objects_schemas_request_update_a_schema.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomObjectsSchemasResponseUpdateASchema](activecampaign/models/custom_objects_schemas_response_update_a_schema.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateASchemaErrorBody](activecampaign/errors/update_a_schema_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>Any</code> |
| 422 | <code>[CustomObjectsSchemas422ErrorUpdateASchema](activecampaign/models/custom_objects_schemas422_error_update_a_schema.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deals

> Source: [Deals](activecampaign/apis/deals.py)

<details>
<summary><code>def bulk_create_a_custom_deal_field_value(*, body: DealCustomFieldDataBulkCreateRequest | DealCustomFieldDataBulkCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldDataBulkCreateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.bulk_create_a_custom_deal_field_value()
    # TODO: Handle 'response' of type DealCustomFieldDataBulkCreateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.bulk_create_a_custom_deal_field_value()
    # TODO: Handle 'response' of type DealCustomFieldDataBulkCreateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealCustomFieldDataBulkCreateRequest](activecampaign/models/deal_custom_field_data_bulk_create_request.py) \| [DealCustomFieldDataBulkCreateRequestDict](activecampaign/models/deal_custom_field_data_bulk_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldDataBulkCreateResponse](activecampaign/models/deal_custom_field_data_bulk_create_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_update_a_custom_field_value(*, body: DealCustomFieldDataBulkUpdateRequest | DealCustomFieldDataBulkUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldDataBulkUpdateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.bulk_update_a_custom_field_value()
    # TODO: Handle 'response' of type DealCustomFieldDataBulkUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.bulk_update_a_custom_field_value()
    # TODO: Handle 'response' of type DealCustomFieldDataBulkUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealCustomFieldDataBulkUpdateRequest](activecampaign/models/deal_custom_field_data_bulk_update_request.py) \| [DealCustomFieldDataBulkUpdateRequestDict](activecampaign/models/deal_custom_field_data_bulk_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldDataBulkUpdateResponse](activecampaign/models/deal_custom_field_data_bulk_update_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_update_deal_owners(*, body: DealsBulkUpdateRequest | DealsBulkUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealsBulkUpdateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing deal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.bulk_update_deal_owners(
        body=DealsBulkUpdateRequest(
            deals=[
                DealDealsBulkUpdateRequest(id="1", owner_id="1"),
                DealDealsBulkUpdateRequest(id="2", owner_id="1"),
                DealDealsBulkUpdateRequest(id="3", owner_id="1"),
            ],
        ),
    )
    # TODO: Handle 'response' of type DealsBulkUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BulkUpdateDealOwnersErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.bulk_update_deal_owners(
        body=DealsBulkUpdateRequest(
            deals=[
                DealDealsBulkUpdateRequest(id="1", owner_id="1"),
                DealDealsBulkUpdateRequest(id="2", owner_id="1"),
                DealDealsBulkUpdateRequest(id="3", owner_id="1"),
            ],
        ),
    )
    # TODO: Handle 'response' of type DealsBulkUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BulkUpdateDealOwnersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealsBulkUpdateRequest](activecampaign/models/deals_bulk_update_request.py) \| [DealsBulkUpdateRequestDict](activecampaign/models/deals_bulk_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealsBulkUpdateResponse](activecampaign/models/deals_bulk_update_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[BulkUpdateDealOwnersErrorBody](activecampaign/errors/bulk_update_deal_owners_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[DealsBulkUpdate422ErrorBulkUpdateDealOwners](activecampaign/models/deals_bulk_update422_error_bulk_update_deal_owners.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_deal_new(*, body: DealsRequest | DealsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new deal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_a_deal_new()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateADealNewErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.create_a_deal_new()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateADealNewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealsRequest](activecampaign/models/deals_request.py) \| [DealsRequestDict](activecampaign/models/deals_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateADealNewErrorBody](activecampaign/errors/create_a_deal_new_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_deal_note(id_: str, *, body: DealsNotesRequest | DealsNotesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealsNotesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new note for a deal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_a_deal_note(
        "some example string", body=DealsNotesRequest(note=NoteActiveCampaignApiV3DealsApi(note="Note for the deal"))
    )
    # TODO: Handle 'response' of type DealsNotesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.create_a_deal_note(
        "some example string", body=DealsNotesRequest(note=NoteActiveCampaignApiV3DealsApi(note="Note for the deal"))
    )
    # TODO: Handle 'response' of type DealsNotesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The Deal's id to assign new note to |
| <code>body</code> | <code>[DealsNotesRequest](activecampaign/models/deals_notes_request.py) \| [DealsNotesRequestDict](activecampaign/models/deals_notes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealsNotesResponse](activecampaign/models/deals_notes_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_deal_role(*, body: DealRolesRequest | DealRolesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealRolesResponseCreateADealRole</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_a_deal_role()
    # TODO: Handle 'response' of type DealRolesResponseCreateADealRole
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateADealRoleErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.create_a_deal_role()
    # TODO: Handle 'response' of type DealRolesResponseCreateADealRole
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateADealRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealRolesRequest](activecampaign/models/deal_roles_request.py) \| [DealRolesRequestDict](activecampaign/models/deal_roles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealRolesResponseCreateADealRole](activecampaign/models/deal_roles_response_create_a_deal_role.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateADealRoleErrorBody](activecampaign/errors/create_a_deal_role_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_deal_stage(*, reorder: int | None = None, body: DealStagesRequest | DealStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealStagesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new stage for a pipeline

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_a_deal_stage(
        body=DealStagesRequest(
            deal_stage=DealStageDealStagesRequest(
                title="Initial Contact",
                group="4",
                order=1,
                deal_order="next-action DESC",
                card_region1="title",
                card_region2="next-action",
                card_region3="show-avatar",
                card_region4="contact-fullname-orgname",
                card_region5="value",
                color="32B0FC",
                width=360,
            ),
        ),
    )
    # TODO: Handle 'response' of type DealStagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateADealStageErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.create_a_deal_stage(
        body=DealStagesRequest(
            deal_stage=DealStageDealStagesRequest(
                title="Initial Contact",
                group="4",
                order=1,
                deal_order="next-action DESC",
                card_region1="title",
                card_region2="next-action",
                card_region3="show-avatar",
                card_region4="contact-fullname-orgname",
                card_region5="value",
                color="32B0FC",
                width=360,
            ),
        ),
    )
    # TODO: Handle 'response' of type DealStagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateADealStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>reorder</code> | <code>int \| None</code> | Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of `0` and `1`. If set to `1`, new order values will be assigned to all stages within the same pipeline. If deal stages with the same order exists, the stage with the highest `id` will be assigned with the lowest `order`<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[DealStagesRequest](activecampaign/models/deal_stages_request.py) \| [DealStagesRequestDict](activecampaign/models/deal_stages_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealStagesResponse](activecampaign/models/deal_stages_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateADealStageErrorBody](activecampaign/errors/create_a_deal_stage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_deal_task_type(*, body: DealTasktypesRequest | DealTasktypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealTasktypesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new task type

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_a_deal_task_type()
    # TODO: Handle 'response' of type DealTasktypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateADealTaskTypeErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.create_a_deal_task_type()
    # TODO: Handle 'response' of type DealTasktypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateADealTaskTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealTasktypesRequest](activecampaign/models/deal_tasktypes_request.py) \| [DealTasktypesRequestDict](activecampaign/models/deal_tasktypes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealTasktypesResponse](activecampaign/models/deal_tasktypes_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateADealTaskTypeErrorBody](activecampaign/errors/create_a_deal_task_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_pipeline(*, body: DealGroupsRequest | DealGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealGroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new pipeline

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_a_pipeline(
        body=DealGroupsRequest(
            deal_group=DealGroup(
                title="Qualifications", currency="eur", allgroups=1, allusers=0, autoassign=1, users=["3", "4"]
            ),
        ),
    )
    # TODO: Handle 'response' of type DealGroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAPipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.create_a_pipeline(
        body=DealGroupsRequest(
            deal_group=DealGroup(
                title="Qualifications", currency="eur", allgroups=1, allusers=0, autoassign=1, users=["3", "4"]
            ),
        ),
    )
    # TODO: Handle 'response' of type DealGroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAPipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealGroupsRequest](activecampaign/models/deal_groups_request.py) \| [DealGroupsRequestDict](activecampaign/models/deal_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealGroupsResponse](activecampaign/models/deal_groups_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateAPipelineErrorBody](activecampaign/errors/create_a_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_custom_deal_field_meta(*, body: DealCustomFieldMetaRequest | DealCustomFieldMetaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldMetaResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_custom_deal_field_meta()
    # TODO: Handle 'response' of type DealCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomDealFieldMetaErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.create_custom_deal_field_meta()
    # TODO: Handle 'response' of type DealCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomDealFieldMetaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealCustomFieldMetaRequest](activecampaign/models/deal_custom_field_meta_request.py) \| [DealCustomFieldMetaRequestDict](activecampaign/models/deal_custom_field_meta_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldMetaResponse](activecampaign/models/deal_custom_field_meta_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateCustomDealFieldMetaErrorBody](activecampaign/errors/create_custom_deal_field_meta_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_custom_deal_field_value(*, body: DealCustomFieldDataRequest | DealCustomFieldDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldDataResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_custom_deal_field_value(
        body=DealCustomFieldDataRequest(
            deal_custom_field_datum=DealCustomFieldDatum(deal_id=2, custom_field_id=1, field_value="test title")
        ),
    )
    # TODO: Handle 'response' of type DealCustomFieldDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomDealFieldValueErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.create_custom_deal_field_value(
        body=DealCustomFieldDataRequest(
            deal_custom_field_datum=DealCustomFieldDatum(deal_id=2, custom_field_id=1, field_value="test title")
        ),
    )
    # TODO: Handle 'response' of type DealCustomFieldDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomDealFieldValueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealCustomFieldDataRequest](activecampaign/models/deal_custom_field_data_request.py) \| [DealCustomFieldDataRequestDict](activecampaign/models/deal_custom_field_data_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldDataResponse](activecampaign/models/deal_custom_field_data_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateCustomDealFieldValueErrorBody](activecampaign/errors/create_custom_deal_field_value_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf](activecampaign/models/unions/deal_custom_field_data_response_create_custom_deal_field_value_one_of.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_task(*, body: DealTasksRequest | DealTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.create_task()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.create_task()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DealTasksRequest](activecampaign/models/deal_tasks_request.py) \| [DealTasksRequestDict](activecampaign/models/deal_tasks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateTaskErrorBody](activecampaign/errors/create_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_custom_deal_field_data(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldDataResponseDeleteACustomDealFieldData</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.delete_a_custom_deal_field_data(1)
    # TODO: Handle 'response' of type DealCustomFieldDataResponseDeleteACustomDealFieldData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomDealFieldDataErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.delete_a_custom_deal_field_data(1)
    # TODO: Handle 'response' of type DealCustomFieldDataResponseDeleteACustomDealFieldData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomDealFieldDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the dealCustomFieldData to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldDataResponseDeleteACustomDealFieldData](activecampaign/models/deal_custom_field_data_response_delete_a_custom_deal_field_data.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteACustomDealFieldDataErrorBody](activecampaign/errors/delete_a_custom_deal_field_data_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[DealCustomFieldData404ErrorModel](activecampaign/models/deal_custom_field_data404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_custom_deal_field_meta(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldMetaResponseDeleteACustomDealFieldMeta</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.delete_a_custom_deal_field_meta(1)
    # TODO: Handle 'response' of type DealCustomFieldMetaResponseDeleteACustomDealFieldMeta
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomDealFieldMetaErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.delete_a_custom_deal_field_meta(1)
    # TODO: Handle 'response' of type DealCustomFieldMetaResponseDeleteACustomDealFieldMeta
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomDealFieldMetaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the field to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldMetaResponseDeleteACustomDealFieldMeta](activecampaign/models/deal_custom_field_meta_response_delete_a_custom_deal_field_meta.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteACustomDealFieldMetaErrorBody](activecampaign/errors/delete_a_custom_deal_field_meta_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[DealCustomFieldMeta404ErrorModel](activecampaign/models/deal_custom_field_meta404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_deal(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing deal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.delete_a_deal(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteADealErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.delete_a_deal(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteADealErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The Deal's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteADealErrorBody](activecampaign/errors/delete_a_deal_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_deal_role(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.delete_a_deal_role("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteADealRoleErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.delete_a_deal_role("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteADealRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Deal role's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteADealRoleErrorBody](activecampaign/errors/delete_a_deal_role_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_deal_stage(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing stage

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.delete_a_deal_stage(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.delete_a_deal_stage(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Deal stage's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_deal_task_type(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing task type

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deals.delete_a_deal_task_type(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteADealTaskTypeErrorBody
```

**Async**

```python
try:
    await async_client.deals.delete_a_deal_task_type(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteADealTaskTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Deal task type's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteADealTaskTypeErrorBody](activecampaign/errors/delete_a_deal_task_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_pipeline(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing pipeline

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.delete_a_pipeline(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.delete_a_pipeline(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Pipeline's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_task(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.delete_task(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.delete_task(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The task id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteTaskErrorBody](activecampaign/errors/delete_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_task(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealTasksResponseGetTask</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.get_task(1)
    # TODO: Handle 'response' of type DealTasksResponseGetTask
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.get_task(1)
    # TODO: Handle 'response' of type DealTasksResponseGetTask
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The ID of the task |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealTasksResponseGetTask](activecampaign/models/deal_tasks_response_get_task.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetTaskErrorBody](activecampaign/errors/get_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_custom_fielddata_field_values(*, filters_deal_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldDataResponseListAllCustomFielddataFieldValues</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.list_all_custom_fielddata_field_values()
    # TODO: Handle 'response' of type DealCustomFieldDataResponseListAllCustomFielddataFieldValues
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.list_all_custom_fielddata_field_values()
    # TODO: Handle 'response' of type DealCustomFieldDataResponseListAllCustomFielddataFieldValues
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_deal_id</code> | <code>str \| None</code> | Filter results by a specific deal (note that Id uses a capital I)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldDataResponseListAllCustomFielddataFieldValues](activecampaign/models/deal_custom_field_data_response_list_all_custom_fielddata_field_values.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_deal_activities(*, exclude: str | None = None, deal: str | None = None, filters_data_type: str | None = None, filters_data_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

View a recent activity for Deals. A specific deal's activity can also be viewed using /api/3/deals/[dealID]/dealActivities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.list_all_deal_activities()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealActivitiesErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.list_all_deal_activities()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealActivitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>exclude</code> | <code>str \| None</code> | Include this param to exclude "email", "connection_email", and "LinkData" activity types<br>**Default**: <code>None</code> |
| <code>deal</code> | <code>str \| None</code> | Filter by deal ID<br>**Default**: <code>None</code> |
| <code>filters_data_type</code> | <code>str \| None</code> | Enter any dataType (see Response Details) to filter by that type. Examples: "userid" or task" or "note"<br>**Default**: <code>None</code> |
| <code>filters_data_id</code> | <code>str \| None</code> | Enter any dataId (see Response details) to filter by related object. Example "291" for a note with ID 291<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllDealActivitiesErrorBody](activecampaign/errors/list_all_deal_activities_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_deal_roles(*, search: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DealRolesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.list_all_deal_roles()
    # TODO: Handle 'response' of type DealRolesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealRolesErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.list_all_deal_roles()
    # TODO: Handle 'response' of type DealRolesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealRolesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>search</code> | <code>str \| None</code> | (optional string used to search for matching titles)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealRolesResponse](activecampaign/models/deal_roles_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllDealRolesErrorBody](activecampaign/errors/list_all_deal_roles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_deal_stages(*, filters_title: str | None = None, filters_d_groupid: str | None = None, orders_title: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DealStagesResponseListAllDealStages</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all existing stages

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.list_all_deal_stages()
    # TODO: Handle 'response' of type DealStagesResponseListAllDealStages
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealStagesErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.list_all_deal_stages()
    # TODO: Handle 'response' of type DealStagesResponseListAllDealStages
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealStagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_title</code> | <code>str \| None</code> | Filter by deal stages' titles. Any stages whose titles partial-match the filter value are returned<br>**Default**: <code>None</code> |
| <code>filters_d_groupid</code> | <code>str \| None</code> | Filter by pipeline's id<br>**Default**: <code>None</code> |
| <code>orders_title</code> | <code>str \| None</code> | Order by deal stage's title<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealStagesResponseListAllDealStages](activecampaign/models/deal_stages_response_list_all_deal_stages.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllDealStagesErrorBody](activecampaign/errors/list_all_deal_stages_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_deal_task_types(*, request_options: RequestOptionsOrDict | None = None) -> DealTasktypesResponseListAllDealTaskTypes</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all existing task types

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.list_all_deal_task_types()
    # TODO: Handle 'response' of type DealTasktypesResponseListAllDealTaskTypes
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealTaskTypesErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.list_all_deal_task_types()
    # TODO: Handle 'response' of type DealTasktypesResponseListAllDealTaskTypes
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealTaskTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealTasktypesResponseListAllDealTaskTypes](activecampaign/models/deal_tasktypes_response_list_all_deal_task_types.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllDealTaskTypesErrorBody](activecampaign/errors/list_all_deal_task_types_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_deals(*, filters_search: str | None = None, filters_search_field: str | None = None, filters_title: str | None = None, filters_stage: int | None = None, filters_group: int | None = None, filters_status: int | None = None, filters_owner: int | None = None, filters_nextdate_range: str | None = None, filters_tag: str | None = None, filters_tasktype: str | None = None, filters_created_before: Date | None = None, filters_created_after: Date | None = None, filters_updated_before: Date | None = None, filters_updated_after: Date | None = None, filters_organization: int | None = None, filters_minimum_value: int | None = None, filters_maximum_value: int | None = None, filters_score_greater_than: str | None = None, filters_score_less_than: str | None = None, filters_score: str | None = None, orders_title: str | None = "ASC", orders_value: str | None = "ASC", orders_cdate: str | None = "ASC", orders_contact_name: str | None = "ASC", orders_contact_orgname: str | None = "ASC", orders_next_action: str | None = "ASC", request_options: RequestOptionsOrDict | None = None) -> DealsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all existing deals

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.list_all_deals()
    # TODO: Handle 'response' of type DealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealsErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.list_all_deals()
    # TODO: Handle 'response' of type DealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllDealsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_search</code> | <code>str \| None</code> | Search text to use with `search_field` parameter.<br>**Default**: <code>None</code> |
| <code>filters_search_field</code> | <code>str \| None</code> | Field to search for. See [available values](https://developers.activecampaign.com/reference/deal#deals-parameters-available-values).<br>**Default**: <code>None</code> |
| <code>filters_title</code> | <code>str \| None</code> | Filter by deal's title<br>**Default**: <code>None</code> |
| <code>filters_stage</code> | <code>int \| None</code> | Filter by deal's stage<br>**Default**: <code>None</code> |
| <code>filters_group</code> | <code>int \| None</code> | Filter by deal's pipeline<br>**Default**: <code>None</code> |
| <code>filters_status</code> | <code>int \| None</code> | Filter by deal's status.  See [available values](https://developers.activecampaign.com/reference/deal#deals-parameters-available-values)<br>**Default**: <code>None</code> |
| <code>filters_owner</code> | <code>int \| None</code> | Filter by deal's owner<br>**Default**: <code>None</code> |
| <code>filters_nextdate_range</code> | <code>str \| None</code> | Filter by deal's tasks due dates. See [available values](https://developers.activecampaign.com/reference/deal#deals-parameters-available-values)<br>**Default**: <code>None</code> |
| <code>filters_tag</code> | <code>str \| None</code> | Filter by tag names associated with deal's primary contact. See [available values](https://developers.activecampaign.com/reference/deal#deals-parameters-available-values).<br>**Default**: <code>None</code> |
| <code>filters_tasktype</code> | <code>str \| None</code> | Filter by deals that have tasks with given type<br>**Default**: <code>None</code> |
| <code>filters_created_before</code> | <code>Date \| None</code> | Returns deals that are created less than given date<br>**Default**: <code>None</code> |
| <code>filters_created_after</code> | <code>Date \| None</code> | Returns deals that are created greater than or equal to given date<br>**Default**: <code>None</code> |
| <code>filters_updated_before</code> | <code>Date \| None</code> | Returns deals that are updated less than given date<br>**Default**: <code>None</code> |
| <code>filters_updated_after</code> | <code>Date \| None</code> | Returns deals that are updated greater than or equal to given date<br>**Default**: <code>None</code> |
| <code>filters_organization</code> | <code>int \| None</code> | Filter by deal's primary contact's organization's id<br>**Default**: <code>None</code> |
| <code>filters_minimum_value</code> | <code>int \| None</code> | In USD with dollar portion. Returns deals whose values are greater than or equal to given value<br>**Default**: <code>None</code> |
| <code>filters_maximum_value</code> | <code>int \| None</code> | In USD with dollar portion. Returns deals whose values are less than or equal to given value<br>**Default**: <code>None</code> |
| <code>filters_score_greater_than</code> | <code>str \| None</code> | In a format of `<score_id>:<score_value>`. Returns deals whose score value is greater than given value<br>**Default**: <code>None</code> |
| <code>filters_score_less_than</code> | <code>str \| None</code> | In a format of `<score_id>:<score_value>`. Returns deals whose score value is less than given value<br>**Default**: <code>None</code> |
| <code>filters_score</code> | <code>str \| None</code> | In a format of `<score_id>:<score_value>`. Returns deals whose score value is equal to given value<br>**Default**: <code>None</code> |
| <code>orders_title</code> | <code>str \| None</code> | Order by deal's title.<br>**Default**: <code>"ASC"</code> |
| <code>orders_value</code> | <code>str \| None</code> | Order by deal's value.<br>**Default**: <code>"ASC"</code> |
| <code>orders_cdate</code> | <code>str \| None</code> | Order by deal's created date.<br>**Default**: <code>"ASC"</code> |
| <code>orders_contact_name</code> | <code>str \| None</code> | Order by deal's primary contact's first name.<br>**Default**: <code>"ASC"</code> |
| <code>orders_contact_orgname</code> | <code>str \| None</code> | Order by deal's primary contact's organization name.<br>**Default**: <code>"ASC"</code> |
| <code>orders_next_action</code> | <code>str \| None</code> | Order by deal's next task's due date first. Then append deals with no next task. Lastly append deals with overdue tasks. If dates are the same, order by deal's id.<br>**Default**: <code>"ASC"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealsResponse](activecampaign/models/deals_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllDealsErrorBody](activecampaign/errors/list_all_deals_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_pipelines(*, filters_title: str | None = None, filters_have_stages: int | None = None, orders_title: str | None = "ASC", orders_popular: str | None = "ASC", request_options: RequestOptionsOrDict | None = None) -> DealGroupsResponseListAllPipelines</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all existing pipelines

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.list_all_pipelines()
    # TODO: Handle 'response' of type DealGroupsResponseListAllPipelines
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllPipelinesErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.list_all_pipelines()
    # TODO: Handle 'response' of type DealGroupsResponseListAllPipelines
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllPipelinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_title</code> | <code>str \| None</code> | Filter by pipeline's title. The filter matches any pipeline titles that contain the provided title (i.e. "Contact" matches all of "In Contact", "To Contact", and "Contact Pipeline").<br>**Default**: <code>None</code> |
| <code>filters_have_stages</code> | <code>int \| None</code> | Filter by whether pipelines have deal stages. Can be either `1` or `0`. If `1`, only pipelines with at least one stage will be returned.<br>**Default**: <code>None</code> |
| <code>orders_title</code> | <code>str \| None</code> | Order by Pipeline's title<br>**Default**: <code>"ASC"</code> |
| <code>orders_popular</code> | <code>str \| None</code> | Order by number of deals each pipeline has. If pipelines have same number of deals, pipelines' created dates are used to determine the order.<br>**Default**: <code>"ASC"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealGroupsResponseListAllPipelines](activecampaign/models/deal_groups_response_list_all_pipelines.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllPipelinesErrorBody](activecampaign/errors/list_all_pipelines_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_tasks(*, filters_title: str | None = None, filters_reltype: str | None = None, filters_relid: int | None = None, filters_status: int | None = None, filters_note: str | None = None, filters_duedate: Date | None = None, filters_d_tasktypeid: int | None = None, filters_userid: int | None = None, filters_due_after: str | None = None, fitlers_due_before: str | None = None, filters_duedate_range: str | None = None, filters_assignee_userid: int | None = None, filters_outcome_id: int | None = None, request_options: RequestOptionsOrDict | None = None) -> DealTasksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a list of existing tasks

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.list_all_tasks()
    # TODO: Handle 'response' of type DealTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllTasksErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.list_all_tasks()
    # TODO: Handle 'response' of type DealTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_title</code> | <code>str \| None</code> | The title to be assigned to the task<br>**Default**: <code>None</code> |
| <code>filters_reltype</code> | <code>str \| None</code> | The name of the relating object (see relationships table)<br>**Default**: <code>None</code> |
| <code>filters_relid</code> | <code>int \| None</code> | The id of the relational object for this task<br>**Default**: <code>None</code> |
| <code>filters_status</code> | <code>int \| None</code> | Task status means complete or incomplete. 1 is complete and 0 is incomplete.<br>**Default**: <code>None</code> |
| <code>filters_note</code> | <code>str \| None</code> | The content describing the task<br>**Default**: <code>None</code> |
| <code>filters_duedate</code> | <code>Date \| None</code> | Due date of the task<br>**Default**: <code>None</code> |
| <code>filters_d_tasktypeid</code> | <code>int \| None</code> | The type of the task based on the available Task Types in the account<br>**Default**: <code>None</code> |
| <code>filters_userid</code> | <code>int \| None</code> | User ID this task belongs to<br>**Default**: <code>None</code> |
| <code>filters_due_after</code> | <code>str \| None</code> | Filter deal tasks that are due after a specific date<br>**Default**: <code>None</code> |
| <code>fitlers_due_before</code> | <code>str \| None</code> | Filter deal tasks that are due before a specific date<br>**Default**: <code>None</code> |
| <code>filters_duedate_range</code> | <code>str \| None</code> | Filter deal tasks that are due between specific date range (YYYY-MM-DD+YYYY-MM-DD format) or get categorized tasks (upcoming, scheduled, overdue values)<br>**Default**: <code>None</code> |
| <code>filters_assignee_userid</code> | <code>int \| None</code> | The id of the user a task is assigned to<br>**Default**: <code>None</code> |
| <code>filters_outcome_id</code> | <code>int \| None</code> | The id of a task outcome that the task belongs to.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealTasksResponse](activecampaign/models/deal_tasks_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllTasksErrorBody](activecampaign/errors/list_all_tasks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def move_deal_tasks_to_another_deal_task_type(id_: int, *, body: DealTasktypesDealTasksRequest | DealTasktypesDealTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealTasktypesDealTasksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Move tasks to a different task type

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.move_deal_tasks_to_another_deal_task_type(
        1, body=DealTasktypesDealTasksRequest(deal_task=DealTaskDealTasktypesDealTasksRequest(deal_tasktype="2"))
    )
    # TODO: Handle 'response' of type DealTasktypesDealTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MoveDealTasksToAnotherDealTaskTypeErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.move_deal_tasks_to_another_deal_task_type(
        1, body=DealTasktypesDealTasksRequest(deal_task=DealTaskDealTasktypesDealTasksRequest(deal_tasktype="2"))
    )
    # TODO: Handle 'response' of type DealTasktypesDealTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MoveDealTasksToAnotherDealTaskTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Deal task type's id |
| <code>body</code> | <code>[DealTasktypesDealTasksRequest](activecampaign/models/deal_tasktypes_deal_tasks_request.py) \| [DealTasktypesDealTasksRequestDict](activecampaign/models/deal_tasktypes_deal_tasks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealTasktypesDealTasksResponse](activecampaign/models/deal_tasktypes_deal_tasks_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[MoveDealTasksToAnotherDealTaskTypeErrorBody](activecampaign/errors/move_deal_tasks_to_another_deal_task_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def move_deals_to_another_deal_stage(id_: int, *, body: DealStagesDealsRequest | DealStagesDealsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealStagesDealsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Move all deals in one stage to another stage

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.move_deals_to_another_deal_stage(
        1, body=DealStagesDealsRequest(deal=DealDealStagesDealsRequest(stage="3"))
    )
    # TODO: Handle 'response' of type DealStagesDealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MoveDealsToAnotherDealStageErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.move_deals_to_another_deal_stage(
        1, body=DealStagesDealsRequest(deal=DealDealStagesDealsRequest(stage="3"))
    )
    # TODO: Handle 'response' of type DealStagesDealsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MoveDealsToAnotherDealStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Deal stage's id whose deals are to be moved to another deal stage |
| <code>body</code> | <code>[DealStagesDealsRequest](activecampaign/models/deal_stages_deals_request.py) \| [DealStagesDealsRequestDict](activecampaign/models/deal_stages_deals_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealStagesDealsResponse](activecampaign/models/deal_stages_deals_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[MoveDealsToAnotherDealStageErrorBody](activecampaign/errors/move_deals_to_another_deal_stage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[DealStagesDeals422ErrorMoveDealsToAnotherDealStage](activecampaign/models/deal_stages_deals422_error_move_deals_to_another_deal_stage.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_custom_deal_field_meta(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldMetaResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.retrieve_a_custom_deal_field_meta(1)
    # TODO: Handle 'response' of type DealCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomDealFieldMetaErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.retrieve_a_custom_deal_field_meta(1)
    # TODO: Handle 'response' of type DealCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomDealFieldMetaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the field to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldMetaResponse](activecampaign/models/deal_custom_field_meta_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveACustomDealFieldMetaErrorBody](activecampaign/errors/retrieve_a_custom_deal_field_meta_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[DealCustomFieldMeta404ErrorModel](activecampaign/models/deal_custom_field_meta404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_custom_deal_field_value(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldDataResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.retrieve_a_custom_deal_field_value(1)
    # TODO: Handle 'response' of type DealCustomFieldDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomDealFieldValueErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.retrieve_a_custom_deal_field_value(1)
    # TODO: Handle 'response' of type DealCustomFieldDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomDealFieldValueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the dealCustomFieldData to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldDataResponse](activecampaign/models/deal_custom_field_data_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveACustomDealFieldValueErrorBody](activecampaign/errors/retrieve_a_custom_deal_field_value_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[DealCustomFieldData404ErrorModel](activecampaign/models/deal_custom_field_data404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_deal(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealsResponseRetrieveADeal</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing deal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.retrieve_a_deal(1)
    # TODO: Handle 'response' of type DealsResponseRetrieveADeal
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.retrieve_a_deal(1)
    # TODO: Handle 'response' of type DealsResponseRetrieveADeal
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The Deal's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealsResponseRetrieveADeal](activecampaign/models/deals_response_retrieve_a_deal.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_deal_stage(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealStagesResponseRetrieveADealStage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing stage

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.retrieve_a_deal_stage(1)
    # TODO: Handle 'response' of type DealStagesResponseRetrieveADealStage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveADealStageErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.retrieve_a_deal_stage(1)
    # TODO: Handle 'response' of type DealStagesResponseRetrieveADealStage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveADealStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Deal stage's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealStagesResponseRetrieveADealStage](activecampaign/models/deal_stages_response_retrieve_a_deal_stage.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveADealStageErrorBody](activecampaign/errors/retrieve_a_deal_stage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_deal_task_type(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealTasktypesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing task type

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.retrieve_a_deal_task_type(1)
    # TODO: Handle 'response' of type DealTasktypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveADealTaskTypeErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.retrieve_a_deal_task_type(1)
    # TODO: Handle 'response' of type DealTasktypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveADealTaskTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Deal task type's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealTasktypesResponse](activecampaign/models/deal_tasktypes_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveADealTaskTypeErrorBody](activecampaign/errors/retrieve_a_deal_task_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_pipeline(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> DealGroupsResponseRetrieveAPipeline</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing pipeline

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.retrieve_a_pipeline("some example string")
    # TODO: Handle 'response' of type DealGroupsResponseRetrieveAPipeline
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAPipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.retrieve_a_pipeline("some example string")
    # TODO: Handle 'response' of type DealGroupsResponseRetrieveAPipeline
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAPipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Pipeline's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealGroupsResponseRetrieveAPipeline](activecampaign/models/deal_groups_response_retrieve_a_pipeline.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAPipelineErrorBody](activecampaign/errors/retrieve_a_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_all_custom_deal_field_meta(*, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.retrieve_all_custom_deal_field_meta()
    # TODO: Handle 'response' of type DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.retrieve_all_custom_deal_field_meta()
    # TODO: Handle 'response' of type DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | The number of fields returned per request.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta](activecampaign/models/deal_custom_field_meta_response_retrieve_all_custom_deal_field_meta.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_inaccessible_pipelines_by_user(deal_ids: list[int], user_id: int, *, request_options: RequestOptionsOrDict | None = None) -> DealGroupGetInaccessibleDealGroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve pipelines that given user doesn't have access to

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.retrieve_inaccessible_pipelines_by_user([1], 1)
    # TODO: Handle 'response' of type DealGroupGetInaccessibleDealGroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveInaccessiblePipelinesByUserErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.retrieve_inaccessible_pipelines_by_user([1], 1)
    # TODO: Handle 'response' of type DealGroupGetInaccessibleDealGroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveInaccessiblePipelinesByUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>deal_ids</code> | <code>list&#91;int&#93;</code> | Deal Ids |
| <code>user_id</code> | <code>int</code> | User's Id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealGroupGetInaccessibleDealGroupsResponse](activecampaign/models/deal_group_get_inaccessible_deal_groups_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveInaccessiblePipelinesByUserErrorBody](activecampaign/errors/retrieve_inaccessible_pipelines_by_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[DealGroupGetInaccessibleDealGroups422ErrorRetrieveInaccessiblePipelinesByUser](activecampaign/models/deal_group_get_inaccessible_deal_groups422_error_retrieve_inaccessible_pipelines_by_user.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_custom_deal_field_meta(id_: int, *, body: DealCustomFieldMetaRequestUpdateACustomDealFieldMeta | DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldMetaResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.update_a_custom_deal_field_meta(1)
    # TODO: Handle 'response' of type DealCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomDealFieldMetaErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.update_a_custom_deal_field_meta(1)
    # TODO: Handle 'response' of type DealCustomFieldMetaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomDealFieldMetaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the custom field to update |
| <code>body</code> | <code>[DealCustomFieldMetaRequestUpdateACustomDealFieldMeta](activecampaign/models/deal_custom_field_meta_request_update_a_custom_deal_field_meta.py) \| [DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict](activecampaign/models/deal_custom_field_meta_request_update_a_custom_deal_field_meta.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldMetaResponse](activecampaign/models/deal_custom_field_meta_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateACustomDealFieldMetaErrorBody](activecampaign/errors/update_a_custom_deal_field_meta_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[DealCustomFieldMeta404ErrorModel](activecampaign/models/deal_custom_field_meta404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_custom_deal_field_value(id_: int, *, body: DealCustomFieldDataRequestUpdateACustomDealFieldValue | DealCustomFieldDataRequestUpdateACustomDealFieldValueDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealCustomFieldDataResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.update_a_custom_deal_field_value(
        1,
        body=DealCustomFieldDataRequestUpdateACustomDealFieldValue(
            deal_custom_field_datum=DealCustomFieldDatumDealCustomFieldDataRequest(field_value="New title")
        ),
    )
    # TODO: Handle 'response' of type DealCustomFieldDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomDealFieldValueErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.update_a_custom_deal_field_value(
        1,
        body=DealCustomFieldDataRequestUpdateACustomDealFieldValue(
            deal_custom_field_datum=DealCustomFieldDatumDealCustomFieldDataRequest(field_value="New title")
        ),
    )
    # TODO: Handle 'response' of type DealCustomFieldDataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomDealFieldValueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the custom fields value to update |
| <code>body</code> | <code>[DealCustomFieldDataRequestUpdateACustomDealFieldValue](activecampaign/models/deal_custom_field_data_request_update_a_custom_deal_field_value.py) \| [DealCustomFieldDataRequestUpdateACustomDealFieldValueDict](activecampaign/models/deal_custom_field_data_request_update_a_custom_deal_field_value.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealCustomFieldDataResponse](activecampaign/models/deal_custom_field_data_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateACustomDealFieldValueErrorBody](activecampaign/errors/update_a_custom_deal_field_value_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[DealCustomFieldData404ErrorModel](activecampaign/models/deal_custom_field_data404_error_model.py)</code> |
| 422 | <code>[DealCustomFieldData422ErrorUpdateACustomDealFieldValue](activecampaign/models/deal_custom_field_data422_error_update_a_custom_deal_field_value.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_deal_new(id_: int, *, body: DealsRequestUpdateADealNew | DealsRequestUpdateADealNewDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing deal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.update_a_deal_new(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateADealNewErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.update_a_deal_new(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateADealNewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The Deal's id |
| <code>body</code> | <code>[DealsRequestUpdateADealNew](activecampaign/models/deals_request_update_a_deal_new.py) \| [DealsRequestUpdateADealNewDict](activecampaign/models/deals_request_update_a_deal_new.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateADealNewErrorBody](activecampaign/errors/update_a_deal_new_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_deal_note(id_: str, note_id: str, *, body: DealsNotesRequestUpdateADealNote | DealsNotesRequestUpdateADealNoteDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealsNotesResponseUpdateADealNote</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing note for a deal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.update_a_deal_note(
        "some example string",
        "some example string",
        body=DealsNotesRequestUpdateADealNote(note=NoteDealsNotesRequest(note="Update with more info")),
    )
    # TODO: Handle 'response' of type DealsNotesResponseUpdateADealNote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.deals.update_a_deal_note(
        "some example string",
        "some example string",
        body=DealsNotesRequestUpdateADealNote(note=NoteDealsNotesRequest(note="Update with more info")),
    )
    # TODO: Handle 'response' of type DealsNotesResponseUpdateADealNote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Deal's id to assign new note to |
| <code>note_id</code> | <code>str</code> | Deal note's id to update |
| <code>body</code> | <code>[DealsNotesRequestUpdateADealNote](activecampaign/models/deals_notes_request_update_a_deal_note.py) \| [DealsNotesRequestUpdateADealNoteDict](activecampaign/models/deals_notes_request_update_a_deal_note.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealsNotesResponseUpdateADealNote](activecampaign/models/deals_notes_response_update_a_deal_note.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_deal_stage(id_: int, *, reorder: int | None = None, body: DealStagesRequestUpdateADealStage | DealStagesRequestUpdateADealStageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealStagesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing stage

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.update_a_deal_stage(
        1,
        body=DealStagesRequestUpdateADealStage(
            deal_stage=DealStageDealStagesRequestUpdateADealStage(
                title="Qualifications - Low",
                group="4",
                order=1,
                deal_order="title ASC",
                card_region1="contact-orgname",
                card_region2="next-action",
                card_region3="hide-avatar",
                card_region4="contact-fullname-orgname",
                card_region5="value",
                color="696969",
                width=270,
            ),
        ),
    )
    # TODO: Handle 'response' of type DealStagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateADealStageErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.update_a_deal_stage(
        1,
        body=DealStagesRequestUpdateADealStage(
            deal_stage=DealStageDealStagesRequestUpdateADealStage(
                title="Qualifications - Low",
                group="4",
                order=1,
                deal_order="title ASC",
                card_region1="contact-orgname",
                card_region2="next-action",
                card_region3="hide-avatar",
                card_region4="contact-fullname-orgname",
                card_region5="value",
                color="696969",
                width=270,
            ),
        ),
    )
    # TODO: Handle 'response' of type DealStagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateADealStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Deal stage's id |
| <code>reorder</code> | <code>int \| None</code> | Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of `0` and `1`. If set to `1`, new order values will be assigned to all stages within the same pipeline. If deal stages with the same order exists, the stage with the highest `id` will be assigned with the lowest `order`<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[DealStagesRequestUpdateADealStage](activecampaign/models/deal_stages_request_update_a_deal_stage.py) \| [DealStagesRequestUpdateADealStageDict](activecampaign/models/deal_stages_request_update_a_deal_stage.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealStagesResponse](activecampaign/models/deal_stages_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateADealStageErrorBody](activecampaign/errors/update_a_deal_stage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_deal_task_type(id_: int, *, body: DealTasktypesRequestUpdateADealTaskType | DealTasktypesRequestUpdateADealTaskTypeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealTasktypesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing task type

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.update_a_deal_task_type(1)
    # TODO: Handle 'response' of type DealTasktypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateADealTaskTypeErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.update_a_deal_task_type(1)
    # TODO: Handle 'response' of type DealTasktypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateADealTaskTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Deal task type's id |
| <code>body</code> | <code>[DealTasktypesRequestUpdateADealTaskType](activecampaign/models/deal_tasktypes_request_update_a_deal_task_type.py) \| [DealTasktypesRequestUpdateADealTaskTypeDict](activecampaign/models/deal_tasktypes_request_update_a_deal_task_type.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealTasktypesResponse](activecampaign/models/deal_tasktypes_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateADealTaskTypeErrorBody](activecampaign/errors/update_a_deal_task_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_pipeline(id_: int, *, body: DealGroupsRequestUpdateAPipeline | DealGroupsRequestUpdateAPipelineDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DealGroupsResponseUpdateAPipeline</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing pipeline

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.update_a_pipeline(
        1,
        body=DealGroupsRequestUpdateAPipeline(
            deal_group=DealGroupDealGroupsRequest(
                title="Qualifications", currency="eur", allgroups=1, allusers=0, autoassign=1, users=["3"], groups=[]
            ),
        ),
    )
    # TODO: Handle 'response' of type DealGroupsResponseUpdateAPipeline
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAPipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.update_a_pipeline(
        1,
        body=DealGroupsRequestUpdateAPipeline(
            deal_group=DealGroupDealGroupsRequest(
                title="Qualifications", currency="eur", allgroups=1, allusers=0, autoassign=1, users=["3"], groups=[]
            ),
        ),
    )
    # TODO: Handle 'response' of type DealGroupsResponseUpdateAPipeline
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAPipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Pipeline's id |
| <code>body</code> | <code>[DealGroupsRequestUpdateAPipeline](activecampaign/models/deal_groups_request_update_a_pipeline.py) \| [DealGroupsRequestUpdateAPipelineDict](activecampaign/models/deal_groups_request_update_a_pipeline.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DealGroupsResponseUpdateAPipeline](activecampaign/models/deal_groups_response_update_a_pipeline.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateAPipelineErrorBody](activecampaign/errors/update_a_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_task(id_: int, *, body: DealTasksRequestUpdateTask | DealTasksRequestUpdateTaskDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deals.update_task(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.deals.update_task(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The ID of the task |
| <code>body</code> | <code>[DealTasksRequestUpdateTask](activecampaign/models/deal_tasks_request_update_task.py) \| [DealTasksRequestUpdateTaskDict](activecampaign/models/deal_tasks_request_update_task.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateTaskErrorBody](activecampaign/errors/update_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ecommerce

> Source: [Ecommerce](activecampaign/apis/ecommerce.py)

<details>
<summary><code>def create_customer(*, body: EcomCustomersRequest | EcomCustomersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EcomCustomersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new e-commerce customer resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.create_customer(
        body=EcomCustomersRequest(
            ecom_customer=EcomCustomer(
                connectionid="1", externalid="56789", email="alice@example.com", accepts_marketing="1"
            ),
        ),
    )
    # TODO: Handle 'response' of type EcomCustomersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomerErrorBody
```

**Async**

```python
try:
    response = await async_client.ecommerce.create_customer(
        body=EcomCustomersRequest(
            ecom_customer=EcomCustomer(
                connectionid="1", externalid="56789", email="alice@example.com", accepts_marketing="1"
            ),
        ),
    )
    # TODO: Handle 'response' of type EcomCustomersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EcomCustomersRequest](activecampaign/models/ecom_customers_request.py) \| [EcomCustomersRequestDict](activecampaign/models/ecom_customers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomCustomersResponse](activecampaign/models/ecom_customers_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateCustomerErrorBody](activecampaign/errors/create_customer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_order(*, body: EcomOrdersRequest | EcomOrdersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EcomOrdersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new e-commerce order resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.create_order()
    # TODO: Handle 'response' of type EcomOrdersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ecommerce.create_order()
    # TODO: Handle 'response' of type EcomOrdersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EcomOrdersRequest](activecampaign/models/ecom_orders_request.py) \| [EcomOrdersRequestDict](activecampaign/models/ecom_orders_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomOrdersResponse](activecampaign/models/ecom_orders_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_customer(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing e-commerce customer resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.delete_customer("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomerErrorBody
```

**Async**

```python
try:
    response = await async_client.ecommerce.delete_customer("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The id of the customer to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteCustomerErrorBody](activecampaign/errors/delete_customer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_order(ecom_order_id: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing e-commerce order resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.delete_order(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ecommerce.delete_order(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ecom_order_id</code> | <code>int</code> | The id of the order to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_customer(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> EcomCustomersResponseGetCustomer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing e-commerce customer resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.get_customer("some example string")
    # TODO: Handle 'response' of type EcomCustomersResponseGetCustomer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomerErrorBody
```

**Async**

```python
try:
    response = await async_client.ecommerce.get_customer("some example string")
    # TODO: Handle 'response' of type EcomCustomersResponseGetCustomer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The id of the customer to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomCustomersResponseGetCustomer](activecampaign/models/ecom_customers_response_get_customer.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCustomerErrorBody](activecampaign/errors/get_customer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_order(ecom_order_id: int, *, request_options: RequestOptionsOrDict | None = None) -> EcomOrdersResponseGetOrder</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing e-commerce order resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.get_order(1)
    # TODO: Handle 'response' of type EcomOrdersResponseGetOrder
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ecommerce.get_order(1)
    # TODO: Handle 'response' of type EcomOrdersResponseGetOrder
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ecom_order_id</code> | <code>int</code> | The id of the order to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomOrdersResponseGetOrder](activecampaign/models/ecom_orders_response_get_order.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_customers(*, filters_email: str | None = None, filters_externalid: str | None = None, filters_connectionid: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EcomCustomersResponseListAllCustomers</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all e-commerce customer resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.list_all_customers()
    # TODO: Handle 'response' of type EcomCustomersResponseListAllCustomers
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ecommerce.list_all_customers()
    # TODO: Handle 'response' of type EcomCustomersResponseListAllCustomers
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_email</code> | <code>str \| None</code> | Filter by the email address of a customer.<br>**Default**: <code>None</code> |
| <code>filters_externalid</code> | <code>str \| None</code> | Filter by the id of the customer in the external service.<br>**Default**: <code>None</code> |
| <code>filters_connectionid</code> | <code>str \| None</code> | Filter by the id of the connection object for the service where the customer originates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomCustomersResponseListAllCustomers](activecampaign/models/ecom_customers_response_list_all_customers.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_orders(*, filters_connectionid: int | None = None, filters_externalid: int | None = None, filters_externalcheckoutid: str | None = None, filters_email: str | None = None, filters_state: int | None = None, filters_customerid: str | None = None, filters_external_created_date: Date | None = None, orders_connectionid: int | None = None, orders_externalid: int | None = None, orders_externalcheckoutid: str | None = None, orders_email: str | None = None, orders_state: int | None = None, orders_customerid: str | None = None, orders_external_created_date: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all existing e-commerce order resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.list_all_orders()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllOrdersErrorBody
```

**Async**

```python
try:
    response = await async_client.ecommerce.list_all_orders()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllOrdersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_connectionid</code> | <code>int \| None</code> | Filter by the connection id. Must be greater than 0.<br>**Default**: <code>None</code> |
| <code>filters_externalid</code> | <code>int \| None</code> | Filter by the external id of the order.<br>**Default**: <code>None</code> |
| <code>filters_externalcheckoutid</code> | <code>str \| None</code> | Filter by the external checkout id<br>**Default**: <code>None</code> |
| <code>filters_email</code> | <code>str \| None</code> | Filter by the customer email address.<br>**Default**: <code>None</code> |
| <code>filters_state</code> | <code>int \| None</code> | Filter by the state of the order. 0 = Pending, 1 = Completed, 2 = Abandoned, 3 = Recovered, 4 = Waiting (Customer checked out but payment is not yet completed)<br>**Default**: <code>None</code> |
| <code>filters_customerid</code> | <code>str \| None</code> | Filter by the customer id<br>**Default**: <code>None</code> |
| <code>filters_external_created_date</code> | <code>Date \| None</code> | Filter by the external created date<br>**Default**: <code>None</code> |
| <code>orders_connectionid</code> | <code>int \| None</code> | Order by connection ID. Accepted values are ASC or DESC.<br>**Default**: <code>None</code> |
| <code>orders_externalid</code> | <code>int \| None</code> | Order by external ID. Accepted values are ASC or DESC.<br>**Default**: <code>None</code> |
| <code>orders_externalcheckoutid</code> | <code>str \| None</code> | Order by external checkout ID. Accepted values are ASC or DESC.<br>**Default**: <code>None</code> |
| <code>orders_email</code> | <code>str \| None</code> | Order by email. Accepted values are ASC or DESC.<br>**Default**: <code>None</code> |
| <code>orders_state</code> | <code>int \| None</code> | Order by state. Accepted values are ASC or DESC.<br>**Default**: <code>None</code> |
| <code>orders_customerid</code> | <code>str \| None</code> | Order by customer ID. Accepted values are ASC or DESC.<br>**Default**: <code>None</code> |
| <code>orders_external_created_date</code> | <code>Date \| None</code> | Order by external created date. Accepted values are ASC or DESC.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllOrdersErrorBody](activecampaign/errors/list_all_orders_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ecomorderproducts(*, request_options: RequestOptionsOrDict | None = None) -> EcomOrderProductsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.list_ecomorderproducts()
    # TODO: Handle 'response' of type EcomOrderProductsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEcomorderproductsErrorBody
```

**Async**

```python
try:
    response = await async_client.ecommerce.list_ecomorderproducts()
    # TODO: Handle 'response' of type EcomOrderProductsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEcomorderproductsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomOrderProductsResponse](activecampaign/models/ecom_order_products_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListEcomorderproductsErrorBody](activecampaign/errors/list_ecomorderproducts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_products_for_order(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> EcomOrdersOrderProductsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.list_products_for_order("some example string")
    # TODO: Handle 'response' of type EcomOrdersOrderProductsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProductsForOrderErrorBody
```

**Async**

```python
try:
    response = await async_client.ecommerce.list_products_for_order("some example string")
    # TODO: Handle 'response' of type EcomOrdersOrderProductsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProductsForOrderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the order whose products you'd like returned. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomOrdersOrderProductsResponse](activecampaign/models/ecom_orders_order_products_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListProductsForOrderErrorBody](activecampaign/errors/list_products_for_order_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_an_ecomorderproduct(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> EcomOrderProductsResponseRetrieveAnEcomorderproduct</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.retrieve_an_ecomorderproduct("some example string")
    # TODO: Handle 'response' of type EcomOrderProductsResponseRetrieveAnEcomorderproduct
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAnEcomorderproductErrorBody
```

**Async**

```python
try:
    response = await async_client.ecommerce.retrieve_an_ecomorderproduct("some example string")
    # TODO: Handle 'response' of type EcomOrderProductsResponseRetrieveAnEcomorderproduct
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAnEcomorderproductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the product you'd like returned. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomOrderProductsResponseRetrieveAnEcomorderproduct](activecampaign/models/ecom_order_products_response_retrieve_an_ecomorderproduct.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAnEcomorderproductErrorBody](activecampaign/errors/retrieve_an_ecomorderproduct_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404 | <code>[EcomOrderProducts404ErrorRetrieveAnEcomorderproduct](activecampaign/models/ecom_order_products404_error_retrieve_an_ecomorderproduct.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_customer(id_: str, *, body: EcomCustomersRequestUpdateCustomer | EcomCustomersRequestUpdateCustomerDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EcomCustomersResponseUpdateCustomer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing e-commerce customer resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.update_customer(
        "some example string",
        body=EcomCustomersRequestUpdateCustomer(ecom_customer=EcomCustomerEcomCustomersRequest(externalid="98765")),
    )
    # TODO: Handle 'response' of type EcomCustomersResponseUpdateCustomer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ecommerce.update_customer(
        "some example string",
        body=EcomCustomersRequestUpdateCustomer(ecom_customer=EcomCustomerEcomCustomersRequest(externalid="98765")),
    )
    # TODO: Handle 'response' of type EcomCustomersResponseUpdateCustomer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The id of the customer to update |
| <code>body</code> | <code>[EcomCustomersRequestUpdateCustomer](activecampaign/models/ecom_customers_request_update_customer.py) \| [EcomCustomersRequestUpdateCustomerDict](activecampaign/models/ecom_customers_request_update_customer.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomCustomersResponseUpdateCustomer](activecampaign/models/ecom_customers_response_update_customer.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_order(id_: str, *, body: EcomOrdersRequestUpdateOrder | EcomOrdersRequestUpdateOrderDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EcomOrdersResponseUpdateOrder</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing ecommerce order/cart resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.ecommerce.update_order("some example string")
    # TODO: Handle 'response' of type EcomOrdersResponseUpdateOrder
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.ecommerce.update_order("some example string")
    # TODO: Handle 'response' of type EcomOrdersResponseUpdateOrder
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the order to update |
| <code>body</code> | <code>[EcomOrdersRequestUpdateOrder](activecampaign/models/ecom_orders_request_update_order.py) \| [EcomOrdersRequestUpdateOrderDict](activecampaign/models/ecom_orders_request_update_order.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EcomOrdersResponseUpdateOrder](activecampaign/models/ecom_orders_response_update_order.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Event

> Source: [Event](activecampaign/apis/event.py)

<details>
<summary><code>def track_event(*, body: EventRequest | EventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EventResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Track an event using event tracking. Event Tracking must be toggled on in your ActiveCampaign account on "Website" -> "Site Tracking" (scroll down to Event tracking) in order for this call to work.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.event.track_event()
    # TODO: Handle 'response' of type EventResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TrackEventErrorBody
```

**Async**

```python
try:
    response = await async_client.event.track_event()
    # TODO: Handle 'response' of type EventResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TrackEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EventRequest](activecampaign/models/event_request.py) \| [EventRequestDict](activecampaign/models/event_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EventResponse](activecampaign/models/event_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[TrackEventErrorBody](activecampaign/errors/track_event_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventTrackingApi

> Source: [EventTrackingApi](activecampaign/apis/event_tracking_api.py)

<details>
<summary><code>def create_a_new_event_name_only(*, body: EventTrackingEventsRequest | EventTrackingEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EventTrackingEventsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new event tracking event (name only)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.event_tracking_api.create_a_new_event_name_only(
        body=EventTrackingEventsRequest(event_tracking_event=EventTrackingEvent(name="my new fab event"))
    )
    # TODO: Handle 'response' of type EventTrackingEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.event_tracking_api.create_a_new_event_name_only(
        body=EventTrackingEventsRequest(event_tracking_event=EventTrackingEvent(name="my new fab event"))
    )
    # TODO: Handle 'response' of type EventTrackingEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EventTrackingEventsRequest](activecampaign/models/event_tracking_events_request.py) \| [EventTrackingEventsRequestDict](activecampaign/models/event_tracking_events_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EventTrackingEventsResponse](activecampaign/models/event_tracking_events_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_disable_event_tracking(*, body: EventTrackingRequest | EventTrackingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enable or disable event tracking

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.event_tracking_api.enable_disable_event_tracking(
        body=EventTrackingRequest(event_tracking=EventTracking(enabled=True))
    )
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableDisableEventTrackingErrorBody
```

**Async**

```python
try:
    response = await async_client.event_tracking_api.enable_disable_event_tracking(
        body=EventTrackingRequest(event_tracking=EventTracking(enabled=True))
    )
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableDisableEventTrackingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EventTrackingRequest](activecampaign/models/event_tracking_request.py) \| [EventTrackingRequestDict](activecampaign/models/event_tracking_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[EnableDisableEventTrackingErrorBody](activecampaign/errors/enable_disable_event_tracking_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_event_types(*, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the names of tracked events

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.event_tracking_api.list_all_event_types()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllEventTypesErrorBody
```

**Async**

```python
try:
    response = await async_client.event_tracking_api.list_all_event_types()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllEventTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllEventTypesErrorBody](activecampaign/errors/list_all_event_types_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_event_name_only(event_name: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove an existing event tracking event (name only)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.event_tracking_api.remove_event_name_only("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveEventNameOnlyErrorBody
```

**Async**

```python
try:
    response = await async_client.event_tracking_api.remove_event_name_only("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveEventNameOnlyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_name</code> | <code>str</code> | Name of event to delete. Spaces in names are allowed, but must be encoded (for example, "my%20event"). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RemoveEventNameOnlyErrorBody](activecampaign/errors/remove_event_name_only_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_event_tracking_status(*, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get event tracking status (enabled or disabled)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.event_tracking_api.retrieve_event_tracking_status()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.event_tracking_api.retrieve_event_tracking_status()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Failures

> Source: [Failures](activecampaign/apis/failures.py)

<details>
<summary><code>def get_broadcast_failures(broadcast_id: int, *, start_date: Date | None = None, end_date: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> FailureDetailsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns grouping and counts of failures for the broadcast

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.failures.get_broadcast_failures(1)
    # TODO: Handle 'response' of type FailureDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.failures.get_broadcast_failures(1)
    # TODO: Handle 'response' of type FailureDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>broadcast_id</code> | <code>int</code> | Broadcast ID |
| <code>start_date</code> | <code>Date \| None</code> | Start date (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>Date \| None</code> | End date (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FailureDetailsResponse](activecampaign/models/failure_details_response.py)</code> -- Failure details retrieved successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Fields

> Source: [Fields](activecampaign/apis/fields.py)

<details>
<summary><code>def create_a_contact_custom_field(*, body: FieldsRequest | FieldsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> FieldsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.create_a_contact_custom_field()
    # TODO: Handle 'response' of type FieldsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAContactCustomFieldErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.create_a_contact_custom_field()
    # TODO: Handle 'response' of type FieldsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAContactCustomFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FieldsRequest](activecampaign/models/fields_request.py) \| [FieldsRequestDict](activecampaign/models/fields_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldsResponse](activecampaign/models/fields_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateAContactCustomFieldErrorBody](activecampaign/errors/create_a_contact_custom_field_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Fields403ErrorModel](activecampaign/models/fields403_error_model.py)</code> |
| 422 | <code>[FieldsResponseCreateAContactCustomFieldOneOf](activecampaign/models/unions/fields_response_create_a_contact_custom_field_one_of.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_custom_field_relationship_to_lists(*, body: FieldRelsRequest | FieldRelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> FieldRelsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.create_a_custom_field_relationship_to_lists(
        body=FieldRelsRequest(field_rel=FieldRelFieldRelsRequest(field=8, relid=2))
    )
    # TODO: Handle 'response' of type FieldRelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateACustomFieldRelationshipToListsErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.create_a_custom_field_relationship_to_lists(
        body=FieldRelsRequest(field_rel=FieldRelFieldRelsRequest(field=8, relid=2))
    )
    # TODO: Handle 'response' of type FieldRelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateACustomFieldRelationshipToListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FieldRelsRequest](activecampaign/models/field_rels_request.py) \| [FieldRelsRequestDict](activecampaign/models/field_rels_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldRelsResponse](activecampaign/models/field_rels_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateACustomFieldRelationshipToListsErrorBody](activecampaign/errors/create_a_custom_field_relationship_to_lists_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[FieldRels403ErrorModel](activecampaign/models/field_rels403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_custom_field_options(*, body: FieldOptionBulkRequest | FieldOptionBulkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> FieldOptionBulkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.create_custom_field_options()
    # TODO: Handle 'response' of type FieldOptionBulkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomFieldOptionsErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.create_custom_field_options()
    # TODO: Handle 'response' of type FieldOptionBulkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomFieldOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FieldOptionBulkRequest](activecampaign/models/field_option_bulk_request.py) \| [FieldOptionBulkRequestDict](activecampaign/models/field_option_bulk_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldOptionBulkResponse](activecampaign/models/field_option_bulk_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateCustomFieldOptionsErrorBody](activecampaign/errors/create_custom_field_options_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[FieldOptionBulk422ErrorCreateCustomFieldOptions](activecampaign/models/field_option_bulk422_error_create_custom_field_options.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_fieldvalue(*, body: FieldValuesRequest | FieldValuesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> FieldValuesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.create_fieldvalue(
        body=FieldValuesRequest(
            field_value=FieldValueActiveCampaignApiV3FieldsApi(contact="2", field="3", value="Blue"), use_defaults=True
        ),
    )
    # TODO: Handle 'response' of type FieldValuesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFieldvalueErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.create_fieldvalue(
        body=FieldValuesRequest(
            field_value=FieldValueActiveCampaignApiV3FieldsApi(contact="2", field="3", value="Blue"), use_defaults=True
        ),
    )
    # TODO: Handle 'response' of type FieldValuesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFieldvalueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FieldValuesRequest](activecampaign/models/field_values_request.py) \| [FieldValuesRequestDict](activecampaign/models/field_values_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldValuesResponse](activecampaign/models/field_values_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateFieldvalueErrorBody](activecampaign/errors/create_fieldvalue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[FieldValues403ErrorModel](activecampaign/models/field_values403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_custom_field_relationship_to_lists(field_rel_id: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.delete_a_custom_field_relationship_to_lists(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomFieldRelationshipToListsErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.delete_a_custom_field_relationship_to_lists(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteACustomFieldRelationshipToListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>field_rel_id</code> | <code>int</code> | Field relationship ID to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteACustomFieldRelationshipToListsErrorBody](activecampaign/errors/delete_a_custom_field_relationship_to_lists_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[FieldRels403ErrorModel](activecampaign/models/field_rels403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_field(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.delete_a_field(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAFieldErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.delete_a_field(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the field option to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAFieldErrorBody](activecampaign/errors/delete_a_field_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Fields404ErrorDeleteAField](activecampaign/models/fields404_error_delete_a_field.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_fieldvalue_1(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.delete_a_fieldvalue_1(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAFieldvalue1ErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.delete_a_fieldvalue_1(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAFieldvalue1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the fieldValue to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAFieldvalue1ErrorBody](activecampaign/errors/delete_a_fieldvalue1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[FieldValues403ErrorModel](activecampaign/models/field_values403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_custom_field_values(*, filters_fieldid: str | None = None, filters_val: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FieldValuesResponseListAllCustomFieldValues</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.list_all_custom_field_values()
    # TODO: Handle 'response' of type FieldValuesResponseListAllCustomFieldValues
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllCustomFieldValuesErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.list_all_custom_field_values()
    # TODO: Handle 'response' of type FieldValuesResponseListAllCustomFieldValues
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllCustomFieldValuesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_fieldid</code> | <code>str \| None</code> | ID of the field the value belongs to.<br>**Default**: <code>None</code> |
| <code>filters_val</code> | <code>str \| None</code> | Value of the custom field for a specific contact<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldValuesResponseListAllCustomFieldValues](activecampaign/models/field_values_response_list_all_custom_field_values.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllCustomFieldValuesErrorBody](activecampaign/errors/list_all_custom_field_values_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_custom_field_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> FieldsResponseRetrieveACustomFieldContact</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.retrieve_a_custom_field_contact(1)
    # TODO: Handle 'response' of type FieldsResponseRetrieveACustomFieldContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomFieldContactErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.retrieve_a_custom_field_contact(1)
    # TODO: Handle 'response' of type FieldsResponseRetrieveACustomFieldContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveACustomFieldContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the field to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldsResponseRetrieveACustomFieldContact](activecampaign/models/fields_response_retrieve_a_custom_field_contact.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveACustomFieldContactErrorBody](activecampaign/errors/retrieve_a_custom_field_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_fieldvalues(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FieldValuesResponseRetrieveAFieldvalues</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.retrieve_a_fieldvalues("some example string")
    # TODO: Handle 'response' of type FieldValuesResponseRetrieveAFieldvalues
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAFieldvaluesErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.retrieve_a_fieldvalues("some example string")
    # TODO: Handle 'response' of type FieldValuesResponseRetrieveAFieldvalues
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAFieldvaluesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the fieldValue to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldValuesResponseRetrieveAFieldvalues](activecampaign/models/field_values_response_retrieve_a_fieldvalues.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAFieldvaluesErrorBody](activecampaign/errors/retrieve_a_fieldvalues_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[FieldValues403ErrorModel](activecampaign/models/field_values403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_fields(*, limit: int | None = 100, filters_perstag: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FieldsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.retrieve_fields()
    # TODO: Handle 'response' of type FieldsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.fields.retrieve_fields()
    # TODO: Handle 'response' of type FieldsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | The number of fields returned per request.<br>**Default**: <code>100</code> |
| <code>filters_perstag</code> | <code>str \| None</code> | The custom field's persistant tag to filter by (Ex: CUSTOMER_GROUP)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldsResponse](activecampaign/models/fields_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_custom_field_value_for_contact(id_: str, *, body: FieldValuesRequestUpdateACustomFieldValueForContact | FieldValuesRequestUpdateACustomFieldValueForContactDict | None = None, request_options: RequestOptionsOrDict | None = None) -> FieldValuesResponseUpdateACustomFieldValueForContact</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.update_a_custom_field_value_for_contact(
        "some example string",
        body=FieldValuesRequestUpdateACustomFieldValueForContact(
            field_value=FieldValueFieldValuesRequest(contact="4", field="24", value="Blue"), use_defaults=True
        ),
    )
    # TODO: Handle 'response' of type FieldValuesResponseUpdateACustomFieldValueForContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomFieldValueForContactErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.update_a_custom_field_value_for_contact(
        "some example string",
        body=FieldValuesRequestUpdateACustomFieldValueForContact(
            field_value=FieldValueFieldValuesRequest(contact="4", field="24", value="Blue"), use_defaults=True
        ),
    )
    # TODO: Handle 'response' of type FieldValuesResponseUpdateACustomFieldValueForContact
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateACustomFieldValueForContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the fieldValue to update |
| <code>body</code> | <code>[FieldValuesRequestUpdateACustomFieldValueForContact](activecampaign/models/field_values_request_update_a_custom_field_value_for_contact.py) \| [FieldValuesRequestUpdateACustomFieldValueForContactDict](activecampaign/models/field_values_request_update_a_custom_field_value_for_contact.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldValuesResponseUpdateACustomFieldValueForContact](activecampaign/models/field_values_response_update_a_custom_field_value_for_contact.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateACustomFieldValueForContactErrorBody](activecampaign/errors/update_a_custom_field_value_for_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_field(id_: int, *, body: FieldsRequestUpdateAField | FieldsRequestUpdateAFieldDict | None = None, request_options: RequestOptionsOrDict | None = None) -> FieldsResponseUpdateAField</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.fields.update_a_field(1)
    # TODO: Handle 'response' of type FieldsResponseUpdateAField
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAFieldErrorBody
```

**Async**

```python
try:
    response = await async_client.fields.update_a_field(1)
    # TODO: Handle 'response' of type FieldsResponseUpdateAField
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the field to update |
| <code>body</code> | <code>[FieldsRequestUpdateAField](activecampaign/models/fields_request_update_a_field.py) \| [FieldsRequestUpdateAFieldDict](activecampaign/models/fields_request_update_a_field.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FieldsResponseUpdateAField](activecampaign/models/fields_response_update_a_field.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateAFieldErrorBody](activecampaign/errors/update_a_field_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Fields403ErrorModel](activecampaign/models/fields403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Files

> Source: [Files](activecampaign/apis/files.py)

<details>
<summary><code>def get_files_quota_status(*, request_options: RequestOptionsOrDict | None = None) -> QuotaStatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.files.get_files_quota_status()
    # TODO: Handle 'response' of type QuotaStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFilesQuotaStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.files.get_files_quota_status()
    # TODO: Handle 'response' of type QuotaStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFilesQuotaStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[QuotaStatusResponse](activecampaign/models/quota_status_response.py)</code> -- Storage quota status

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetFilesQuotaStatusErrorBody](activecampaign/errors/get_files_quota_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Flows

> Source: [Flows](activecampaign/apis/flows.py)

<details>
<summary><code>def create_a_flow_execution(id_: UUID, execute_for: FlowExecutionCreateRequestExecuteForEnumOrStr, contact_list: list[PatchedContactEdit | PatchedContactEditDict], *, has_priority: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> FlowExecutionEdit</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Flow Execution of a Flow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.create_a_flow_execution(
        UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"),
        FlowExecutionCreateRequestExecuteForEnum.LIST,
        [PatchedContactEdit()],
    )
    # TODO: Handle 'response' of type FlowExecutionEdit
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.flows.create_a_flow_execution(
        UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"),
        FlowExecutionCreateRequestExecuteForEnum.LIST,
        [PatchedContactEdit()],
    )
    # TODO: Handle 'response' of type FlowExecutionEdit
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | A Flow Id to create a Flow Execution. |
| <code>execute_for</code> | <code>[FlowExecutionCreateRequestExecuteForEnumOrStr](activecampaign/models/enums/flow_execution_create_request_execute_for_enum.py)</code> | * `LIST` - LIST |
| <code>contact_list</code> | <code>list&#91;[PatchedContactEdit](activecampaign/models/patched_contact_edit.py) \| [PatchedContactEditDict](activecampaign/models/patched_contact_edit.py)&#93;</code> | Value sent with the request. |
| <code>has_priority</code> | <code>bool \| None</code> | Specify as True if you want this execution to                 close any other running flows or conversations.<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FlowExecutionEdit](activecampaign/models/flow_execution_edit.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_flow_execution(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> FlowExecutionReadDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Flow Execution by Id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.get_flow_execution(UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"))
    # TODO: Handle 'response' of type FlowExecutionReadDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.flows.get_flow_execution(UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"))
    # TODO: Handle 'response' of type FlowExecutionReadDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | A Flow Execution Id to retrive. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FlowExecutionReadDetail](activecampaign/models/flow_execution_read_detail.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_flow_execution_contact(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> FlowExecutionContactReadDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Flow Execution Contact by Id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.get_flow_execution_contact(UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"))
    # TODO: Handle 'response' of type FlowExecutionContactReadDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.flows.get_flow_execution_contact(UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"))
    # TODO: Handle 'response' of type FlowExecutionContactReadDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | A Flow Execution Contact Id to Retrive. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FlowExecutionContactReadDetail](activecampaign/models/flow_execution_contact_read_detail.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_flow_execution(*, flow: UUID | None = None, flow_version: UUID | None = None, page: int | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedFlowExecutionListList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Flow Executions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.list_flow_execution(
        flow=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"), search="erik@hilos.io"
    )
    # TODO: Handle 'response' of type PaginatedFlowExecutionListList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.flows.list_flow_execution(
        flow=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"), search="erik@hilos.io"
    )
    # TODO: Handle 'response' of type PaginatedFlowExecutionListList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>flow</code> | <code>UUID \| None</code> | A Flow Id to filter the Flow Executions and only get those from that Flow.<br>**Default**: <code>None</code> |
| <code>flow_version</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | A page number within the paginated result set.<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | You can search with the `status`, `created_by__email` fields.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PaginatedFlowExecutionListList](activecampaign/models/paginated_flow_execution_list_list.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_flow_execution_contact(*, contact: UUID | None = None, execution_steps_step_id: UUID | None = None, flow: UUID | None = None, flow_execution: UUID | None = None, flow_version: UUID | None = None, id_: UUID | None = None, is_active: bool | None = None, page: int | None = None, page_size: int | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedFlowExecutionContactListSimpleList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Flow Execution Contacts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.flows.list_flow_execution_contact(
        contact=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"),
        flow=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"),
        flow_execution=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"),
        search="erik@hilos.io",
    )
    # TODO: Handle 'response' of type PaginatedFlowExecutionContactListSimpleList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.flows.list_flow_execution_contact(
        contact=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"),
        flow=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"),
        flow_execution=UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"),
        search="erik@hilos.io",
    )
    # TODO: Handle 'response' of type PaginatedFlowExecutionContactListSimpleList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact</code> | <code>UUID \| None</code> | A Contact Id to filter the Flow Execution Contacts and only get those from that Contact.<br>**Default**: <code>None</code> |
| <code>execution_steps_step_id</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>flow</code> | <code>UUID \| None</code> | A Flow Id to filter the Flow Execution Contacts and only get those from that Flow.<br>**Default**: <code>None</code> |
| <code>flow_execution</code> | <code>UUID \| None</code> | A Flow Execution Id to filter the Flow Execution Contacts and only get those from that Flow Execution.<br>**Default**: <code>None</code> |
| <code>flow_version</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>id_</code> | <code>UUID \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>is_active</code> | <code>bool \| None</code> | A boolean param to filter between active/in progress Flow Execution Contacs.<br><br> If the parameter is omitted it will respond with Flow Execution Contacts with any `status`.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | A page number within the paginated result set.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | Number of results to return per page.<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | You can search with the `contact__phone`, `contact__first_name`, `contact__last_name`, `contact__email` fields.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PaginatedFlowExecutionContactListSimpleList](activecampaign/models/paginated_flow_execution_contact_list_simple_list.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Forms

> Source: [Forms](activecampaign/apis/forms.py)

<details>
<summary><code>def delete_forms_id(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.forms.delete_forms_id(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.forms.delete_forms_id(1)
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | form id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def forms_1(*, request_options: RequestOptionsOrDict | None = None) -> FormsResponseForms1</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.forms.forms_1()
    # TODO: Handle 'response' of type FormsResponseForms1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Forms1ErrorBody
```

**Async**

```python
try:
    response = await async_client.forms.forms_1()
    # TODO: Handle 'response' of type FormsResponseForms1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Forms1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FormsResponseForms1](activecampaign/models/forms_response_forms1.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[Forms1ErrorBody](activecampaign/errors/forms1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_formoptin(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.forms.post_formoptin()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.forms.post_formoptin()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_forms(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.forms.post_forms()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.forms.post_forms()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_forms_id(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.forms.put_forms_id(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.forms.put_forms_id(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_forms(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FormsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.forms.retrieve_forms("some example string")
    # TODO: Handle 'response' of type FormsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveFormsErrorBody
```

**Async**

```python
try:
    response = await async_client.forms.retrieve_forms("some example string")
    # TODO: Handle 'response' of type FormsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveFormsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the form to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FormsResponse](activecampaign/models/forms_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveFormsErrorBody](activecampaign/errors/retrieve_forms_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Forms403ErrorRetrieveForms](activecampaign/models/forms403_error_retrieve_forms.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Groups

> Source: [Groups](activecampaign/apis/groups.py)

<details>
<summary><code>def add_custom_field_to_field_group(*, body: GroupMembersRequest | GroupMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GroupMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.add_custom_field_to_field_group()
    # TODO: Handle 'response' of type GroupMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddCustomFieldToFieldGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.add_custom_field_to_field_group()
    # TODO: Handle 'response' of type GroupMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddCustomFieldToFieldGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GroupMembersRequest](activecampaign/models/group_members_request.py) \| [GroupMembersRequestDict](activecampaign/models/group_members_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupMembersResponse](activecampaign/models/group_members_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[AddCustomFieldToFieldGroupErrorBody](activecampaign/errors/add_custom_field_to_field_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[GroupMembers403ErrorModel](activecampaign/models/group_members403_error_model.py)</code> |
| 404 | <code>[GroupMembers404ErrorModel](activecampaign/models/group_members404_error_model.py)</code> |
| 422 | <code>[GroupMembers422ErrorModel](activecampaign/models/group_members422_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_custom_field_group(*, group_definition_label: str | None = None, group_definition_ordernum: int | None = None, group_definition_group_type: int | None = None, body: GroupDefinitionsRequest | GroupDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GroupDefinitionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Custom Field Group

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.create_a_custom_field_group()
    # TODO: Handle 'response' of type GroupDefinitionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateACustomFieldGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.create_a_custom_field_group()
    # TODO: Handle 'response' of type GroupDefinitionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateACustomFieldGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_definition_label</code> | <code>str \| None</code> | Field Group Name<br>**Default**: <code>None</code> |
| <code>group_definition_ordernum</code> | <code>int \| None</code> | The order the custom field group will be shown<br>**Default**: <code>None</code> |
| <code>group_definition_group_type</code> | <code>int \| None</code> | The group type (see note)<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GroupDefinitionsRequest](activecampaign/models/group_definitions_request.py) \| [GroupDefinitionsRequestDict](activecampaign/models/group_definitions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupDefinitionsResponse](activecampaign/models/group_definitions_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateACustomFieldGroupErrorBody](activecampaign/errors/create_a_custom_field_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_new_group(*, body: GroupsRequest | GroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.create_a_new_group()
    # TODO: Handle 'response' of type GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.groups.create_a_new_group()
    # TODO: Handle 'response' of type GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GroupsRequest](activecampaign/models/groups_request.py) \| [GroupsRequestDict](activecampaign/models/groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupsResponse](activecampaign/models/groups_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_group_1(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.delete_a_group_1(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAGroup1ErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.delete_a_group_1(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAGroup1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the group to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAGroup1ErrorBody](activecampaign/errors/delete_a_group1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_custom_field_field_group(group_id: str, *, body: Any | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.delete_custom_field_field_group(
        "some example string", body={"groupMember": {"rel_id": "10", "ordernum": None, "group_id": "1"}}
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomFieldFieldGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.delete_custom_field_field_group(
        "some example string", body={"groupMember": {"rel_id": "10", "ordernum": None, "group_id": "1"}}
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomFieldFieldGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | Group ID |
| <code>body</code> | <code>Any \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteCustomFieldFieldGroupErrorBody](activecampaign/errors/delete_custom_field_field_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[GroupMembers404ErrorWithErrorsModel](activecampaign/models/group_members404_error_with_errors_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_all_custom_field_groups(*, request_options: RequestOptionsOrDict | None = None) -> GroupMembersResponseGetAllCustomFieldGroups</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.get_all_custom_field_groups()
    # TODO: Handle 'response' of type GroupMembersResponseGetAllCustomFieldGroups
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAllCustomFieldGroupsErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.get_all_custom_field_groups()
    # TODO: Handle 'response' of type GroupMembersResponseGetAllCustomFieldGroups
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAllCustomFieldGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupMembersResponseGetAllCustomFieldGroups](activecampaign/models/group_members_response_get_all_custom_field_groups.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAllCustomFieldGroupsErrorBody](activecampaign/errors/get_all_custom_field_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_custom_field_to_field_group(group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GroupMembersResponseGetCustomFieldToFieldGroup</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.get_custom_field_to_field_group("some example string")
    # TODO: Handle 'response' of type GroupMembersResponseGetCustomFieldToFieldGroup
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomFieldToFieldGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.get_custom_field_to_field_group("some example string")
    # TODO: Handle 'response' of type GroupMembersResponseGetCustomFieldToFieldGroup
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomFieldToFieldGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | Group ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupMembersResponseGetCustomFieldToFieldGroup](activecampaign/models/group_members_response_get_custom_field_to_field_group.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetCustomFieldToFieldGroupErrorBody](activecampaign/errors/get_custom_field_to_field_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[GroupMembers404ErrorWithErrorsModel](activecampaign/models/group_members404_error_with_errors_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_group_limits(*, request_options: RequestOptionsOrDict | None = None) -> GroupLimitsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.list_all_group_limits()
    # TODO: Handle 'response' of type GroupLimitsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.groups.list_all_group_limits()
    # TODO: Handle 'response' of type GroupLimitsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupLimitsResponse](activecampaign/models/group_limits_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_groups(*, request_options: RequestOptionsOrDict | None = None) -> GroupsResponseListAllGroups</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.list_all_groups()
    # TODO: Handle 'response' of type GroupsResponseListAllGroups
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.groups.list_all_groups()
    # TODO: Handle 'response' of type GroupsResponseListAllGroups
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupsResponseListAllGroups](activecampaign/models/groups_response_list_all_groups.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_group(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GroupsResponseRetrieveAGroup</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.retrieve_a_group("some example string")
    # TODO: Handle 'response' of type GroupsResponseRetrieveAGroup
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.retrieve_a_group("some example string")
    # TODO: Handle 'response' of type GroupsResponseRetrieveAGroup
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the group to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupsResponseRetrieveAGroup](activecampaign/models/groups_response_retrieve_a_group.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAGroupErrorBody](activecampaign/errors/retrieve_a_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Groups403ErrorModel](activecampaign/models/groups403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_group(id_: int, *, body: GroupsRequestUpdateAGroup | GroupsRequestUpdateAGroupDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.update_a_group(1)
    # TODO: Handle 'response' of type GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.update_a_group(1)
    # TODO: Handle 'response' of type GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the group to update |
| <code>body</code> | <code>[GroupsRequestUpdateAGroup](activecampaign/models/groups_request_update_a_group.py) \| [GroupsRequestUpdateAGroupDict](activecampaign/models/groups_request_update_a_group.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupsResponse](activecampaign/models/groups_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateAGroupErrorBody](activecampaign/errors/update_a_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Groups403ErrorModel](activecampaign/models/groups403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_custom_field_field_group(group_id: str, *, body: GroupMembersRequestUpdateCustomFieldFieldGroup | GroupMembersRequestUpdateCustomFieldFieldGroupDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GroupMembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.update_custom_field_field_group(
        "some example string", body=GroupMembersRequestUpdateCustomFieldFieldGroup()
    )
    # TODO: Handle 'response' of type GroupMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCustomFieldFieldGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.update_custom_field_field_group(
        "some example string", body=GroupMembersRequestUpdateCustomFieldFieldGroup()
    )
    # TODO: Handle 'response' of type GroupMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCustomFieldFieldGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | Field group ID (see notes) |
| <code>body</code> | <code>[GroupMembersRequestUpdateCustomFieldFieldGroup](activecampaign/models/group_members_request_update_custom_field_field_group.py) \| [GroupMembersRequestUpdateCustomFieldFieldGroupDict](activecampaign/models/group_members_request_update_custom_field_field_group.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupMembersResponse](activecampaign/models/group_members_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateCustomFieldFieldGroupErrorBody](activecampaign/errors/update_custom_field_field_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[GroupMembers403ErrorModel](activecampaign/models/group_members403_error_model.py)</code> |
| 404 | <code>[GroupMembers404ErrorModel](activecampaign/models/group_members404_error_model.py)</code> |
| 422 | <code>[GroupMembers422ErrorModel](activecampaign/models/group_members422_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InsightCards

> Source: [InsightCards](activecampaign/apis/insight_cards.py)

<details>
<summary><code>def get_insight_cards_get_list_latest(*, request_options: RequestOptionsOrDict | None = None) -> list[InsightCardResponse]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.insight_cards.get_insight_cards_get_list_latest()
    # TODO: Handle 'response' of type list[InsightCardResponse]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInsightCardsGetListLatestErrorBody
```

**Async**

```python
try:
    response = await async_client.insight_cards.get_insight_cards_get_list_latest()
    # TODO: Handle 'response' of type list[InsightCardResponse]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInsightCardsGetListLatestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[InsightCardResponse](activecampaign/models/insight_card_response.py)&#93;</code> -- Insight Cards list for the partner

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetInsightCardsGetListLatestErrorBody](activecampaign/errors/get_insight_cards_get_list_latest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_insight_cards_update_state(id_: str, body: UpdateStateInsightCardRequest | UpdateStateInsightCardRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> InsightCardResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.insight_cards.patch_insight_cards_update_state(
        "some example string",
        UpdateStateInsightCardRequest(
            insight="some example string",
            metadata=UpdateStateMetadataInsightCardRequest(
                conversation_id=UUID("00000000-0000-0000-0000-000000000000")
            ),
        ),
    )
    # TODO: Handle 'response' of type InsightCardResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchInsightCardsUpdateStateErrorBody
```

**Async**

```python
try:
    response = await async_client.insight_cards.patch_insight_cards_update_state(
        "some example string",
        UpdateStateInsightCardRequest(
            insight="some example string",
            metadata=UpdateStateMetadataInsightCardRequest(
                conversation_id=UUID("00000000-0000-0000-0000-000000000000")
            ),
        ),
    )
    # TODO: Handle 'response' of type InsightCardResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PatchInsightCardsUpdateStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[UpdateStateInsightCardRequest](activecampaign/models/update_state_insight_card_request.py) \| [UpdateStateInsightCardRequestDict](activecampaign/models/update_state_insight_card_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[InsightCardResponse](activecampaign/models/insight_card_response.py)</code> -- Insight Card state update successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PatchInsightCardsUpdateStateErrorBody](activecampaign/errors/patch_insight_cards_update_state_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Lists

> Source: [Lists](activecampaign/apis/lists.py)

<details>
<summary><code>def create_a_list_group_permission(*, body: ListGroupsRequest | ListGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListGroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lists.create_a_list_group_permission(
        body=ListGroupsRequest(list_group=ListGroup(listid=19, groupid=1))
    )
    # TODO: Handle 'response' of type ListGroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAListGroupPermissionErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.create_a_list_group_permission(
        body=ListGroupsRequest(list_group=ListGroup(listid=19, groupid=1))
    )
    # TODO: Handle 'response' of type ListGroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAListGroupPermissionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListGroupsRequest](activecampaign/models/list_groups_request.py) \| [ListGroupsRequestDict](activecampaign/models/list_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListGroupsResponse](activecampaign/models/list_groups_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateAListGroupPermissionErrorBody](activecampaign/errors/create_a_list_group_permission_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[ListGroups403ErrorCreateAListGroupPermission](activecampaign/models/list_groups403_error_create_a_list_group_permission.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_new_list(*, body: ListsRequest | ListsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lists.create_new_list()
    # TODO: Handle 'response' of type ListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNewListErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.create_new_list()
    # TODO: Handle 'response' of type ListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNewListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListsRequest](activecampaign/models/lists_request.py) \| [ListsRequestDict](activecampaign/models/lists_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListsResponse](activecampaign/models/lists_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateNewListErrorBody](activecampaign/errors/create_new_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 403 | <code>[Lists403ErrorModel](activecampaign/models/lists403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_list(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lists.delete_a_list(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAListErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.delete_a_list(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the list to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAListErrorBody](activecampaign/errors/delete_a_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Lists403ErrorDeleteAListModel](activecampaign/models/lists403_error_delete_a_list_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def exclusions_retrieve_a_list(*, filters_match_phrase: str | None = None, filters_lists: list[int] | None = None, orders_match_phrase: OrdersMatchPhraseOrStr | None = None, orders_lists: OrdersListsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ListsExclusionsResponseExclusionsRetrieveAList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lists.exclusions_retrieve_a_list()
    # TODO: Handle 'response' of type ListsExclusionsResponseExclusionsRetrieveAList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExclusionsRetrieveAListErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.exclusions_retrieve_a_list()
    # TODO: Handle 'response' of type ListsExclusionsResponseExclusionsRetrieveAList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExclusionsRetrieveAListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_match_phrase</code> | <code>str \| None</code> | Filters by the match phrase, for example `filters[matchPhrase]=.com`<br>**Default**: <code>None</code> |
| <code>filters_lists</code> | <code>list&#91;int&#93; \| None</code> | Filters by the list ID, for example `filters[lists][]=1`. You can filter by many list IDs<br>**Default**: <code>None</code> |
| <code>orders_match_phrase</code> | <code>[OrdersMatchPhraseOrStr](activecampaign/models/enums/orders_match_phrase.py) \| None</code> | Sort by the matchPhrase<br>**Default**: <code>None</code> |
| <code>orders_lists</code> | <code>[OrdersListsOrStr](activecampaign/models/enums/orders_lists.py) \| None</code> | Sort by lists IDs<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListsExclusionsResponseExclusionsRetrieveAList](activecampaign/models/lists_exclusions_response_exclusions_retrieve_a_list.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ExclusionsRetrieveAListErrorBody](activecampaign/errors/exclusions_retrieve_a_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[ListsExclusions422ErrorModel](activecampaign/models/lists_exclusions422_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def exclusions_retrieve_an_exclusion(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ListsExclusionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lists.exclusions_retrieve_an_exclusion("some example string")
    # TODO: Handle 'response' of type ListsExclusionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExclusionsRetrieveAnExclusionErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.exclusions_retrieve_an_exclusion("some example string")
    # TODO: Handle 'response' of type ListsExclusionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExclusionsRetrieveAnExclusionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the exclusion to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListsExclusionsResponse](activecampaign/models/lists_exclusions_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ExclusionsRetrieveAnExclusionErrorBody](activecampaign/errors/exclusions_retrieve_an_exclusion_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ListsExclusions404ErrorModel](activecampaign/models/lists_exclusions404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_list(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ListsResponseRetrieveAList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lists.retrieve_a_list("some example string")
    # TODO: Handle 'response' of type ListsResponseRetrieveAList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAListErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.retrieve_a_list("some example string")
    # TODO: Handle 'response' of type ListsResponseRetrieveAList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the lists to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListsResponseRetrieveAList](activecampaign/models/lists_response_retrieve_a_list.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAListErrorBody](activecampaign/errors/retrieve_a_list_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Lists403ErrorModel](activecampaign/models/lists403_error_model.py)</code> |
| 404 | <code>[Lists404ErrorRetrieveAList](activecampaign/models/lists404_error_retrieve_a_list.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_all_lists(*, filters_name: str | None = None, limit: int | None = None, filters_name_operator: str | None = None, orders_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListsResponseRetrieveAllLists</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lists.retrieve_all_lists()
    # TODO: Handle 'response' of type ListsResponseRetrieveAllLists
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAllListsErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.retrieve_all_lists()
    # TODO: Handle 'response' of type ListsResponseRetrieveAllLists
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAllListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_name</code> | <code>str \| None</code> | Filter by the name of the list<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Limit the number of returned results<br>**Default**: <code>None</code> |
| <code>filters_name_operator</code> | <code>str \| None</code> | Filters lists by list name according to the operator specified. (See supported operators below)<br>**Default**: <code>None</code> |
| <code>orders_name</code> | <code>str \| None</code> | Orders filtered results by weight, ascending order, or descending order. If weight is used, exact matches are returned first, followed by matches starting with what was filtered by, followed by the rest of the results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListsResponseRetrieveAllLists](activecampaign/models/lists_response_retrieve_all_lists.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAllListsErrorBody](activecampaign/errors/retrieve_all_lists_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Lists403ErrorModel](activecampaign/models/lists403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_an_exclusion(id_: int, *, body: ListsExclusionsRequest | ListsExclusionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListsExclusionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lists.update_an_exclusion(1)
    # TODO: Handle 'response' of type ListsExclusionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnExclusionErrorBody
```

**Async**

```python
try:
    response = await async_client.lists.update_an_exclusion(1)
    # TODO: Handle 'response' of type ListsExclusionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnExclusionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The Exclusion's ID |
| <code>body</code> | <code>[ListsExclusionsRequest](activecampaign/models/lists_exclusions_request.py) \| [ListsExclusionsRequestDict](activecampaign/models/lists_exclusions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListsExclusionsResponse](activecampaign/models/lists_exclusions_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateAnExclusionErrorBody](activecampaign/errors/update_an_exclusion_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[ListsExclusions403ErrorUpdateAnExclusion](activecampaign/models/lists_exclusions403_error_update_an_exclusion.py)</code> |
| 404 | <code>[ListsExclusions404ErrorModel](activecampaign/models/lists_exclusions404_error_model.py)</code> |
| 422 | <code>[ListsExclusions422ErrorModel](activecampaign/models/lists_exclusions422_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Locales

> Source: [Locales](activecampaign/apis/locales.py)

<details>
<summary><code>def get_locales_get_catalogs(*, request_options: RequestOptionsOrDict | None = None) -> LocaleCatalogsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the same catalogs ARC uses to validate the language and timezone fields on the child-account PUT endpoint, so dropdowns and write-side validation stay in sync.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.locales.get_locales_get_catalogs()
    # TODO: Handle 'response' of type LocaleCatalogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLocalesGetCatalogsErrorBody
```

**Async**

```python
try:
    response = await async_client.locales.get_locales_get_catalogs()
    # TODO: Handle 'response' of type LocaleCatalogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLocalesGetCatalogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[LocaleCatalogsResponse](activecampaign/models/locale_catalogs_response.py)</code> -- Supported language and timezone catalogs for the account-edit dropdowns.

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetLocalesGetCatalogsErrorBody](activecampaign/errors/get_locales_get_catalogs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 503 | <code>[ApiErrorResponse](activecampaign/models/api_error_response.py)</code> |
| 401 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MatchAll

> Source: [MatchAll](activecampaign/apis/match_all.py)

<details>
<summary><code>def create_match_all_request(body: RootDo | RootDoDict, *, sort: SortOrStr | None = Sort.ID, page: int | None = 1, page_size: int | None = 20, instant: InstantOrStr | None = Instant.MEMBER, request_options: RequestOptionsOrDict | None = None) -> MatchAllResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Find all Contact Id's that match the given Segment. The provided segment will be saved with a 24 hour TTL. A new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a result-set will be returned. Use the returned segmentId and runId to poll and check back later to see if the result-set is ready.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.match_all.create_match_all_request(RootDo())
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMatchAllRequestErrorBody
```

**Async**

```python
try:
    response = await async_client.match_all.create_match_all_request(RootDo())
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMatchAllRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RootDo](activecampaign/models/root_do.py) \| [RootDoDict](activecampaign/models/root_do.py)</code> | The request body. |
| <code>sort</code> | <code>[SortOrStr](activecampaign/models/enums/sort.py) \| None</code> | Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate, udate, account_name, score, score<score-id>, field<custom-field-id>. The score<score-id> option will sort off of the value of a particular score. The field<custom-field-id> option will sort off of the value of a particular custom field.<br>**Default**: <code>Sort.ID</code> |
| <code>page</code> | <code>int \| None</code> | Page Number<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | Page Size. Maximum: 10,000<br>**Default**: <code>20</code> |
| <code>instant</code> | <code>[InstantOrStr](activecampaign/models/enums/instant.py) \| None</code> | If present, API will return instantly with a runId without waiting for up to 4 seconds for the results to be ready. Useful if you want to kick off a match-all request but don't need the results immediately<br>**Default**: <code>Instant.MEMBER</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MatchAllResponseRootDo](activecampaign/models/match_all_response_root_do.py)</code> -- Segment match all request started and/or completed

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateMatchAllRequestErrorBody](activecampaign/errors/create_match_all_request_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorResponseRootDo](activecampaign/models/error_response_root_do.py)</code> |
| 401, 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_match_all_request_with_segment_id(segment_id: str, *, sort: SortOrStr | None = Sort.ID, page: int | None = 1, page_size: int | None = 20, instant: InstantOrStr | None = Instant.MEMBER, request_options: RequestOptionsOrDict | None = None) -> MatchAllResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a result-set will be returned and the response's `is_ready` attribute will be equal to `false`. Use the returned segmentId and runId to poll and check back later to see if the result-set is ready

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.match_all.create_match_all_request_with_segment_id("some example string")
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMatchAllRequestWithSegmentIdErrorBody
```

**Async**

```python
try:
    response = await async_client.match_all.create_match_all_request_with_segment_id("some example string")
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMatchAllRequestWithSegmentIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | A segment id |
| <code>sort</code> | <code>[SortOrStr](activecampaign/models/enums/sort.py) \| None</code> | Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate, udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a particular score.<br><br>Examples: "email", "-phone", "score2", "last_name,-first_name"<br>**Default**: <code>Sort.ID</code> |
| <code>page</code> | <code>int \| None</code> | Page Number<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | Page Size. Maximum: 10,000<br>**Default**: <code>20</code> |
| <code>instant</code> | <code>[InstantOrStr](activecampaign/models/enums/instant.py) \| None</code> | If present, API will return instantly with a runId without waiting for up to 4 seconds for the results to be ready. Useful if you want to kick off a match-all request but don't need the results immediately<br>**Default**: <code>Instant.MEMBER</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MatchAllResponseRootDo](activecampaign/models/match_all_response_root_do.py)</code> -- Segment match all request started and/or completed

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateMatchAllRequestWithSegmentIdErrorBody](activecampaign/errors/create_match_all_request_with_segment_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorResponseRootDo](activecampaign/models/error_response_root_do.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def find_contact_id_by_ac_playload(segment_id: str, body: AdditionalCriteriaRootDo | AdditionalCriteriaRootDoDict, *, sort: SortOrStr | None = Sort.ID, page: int | None = 1, page_size: int | None = 20, instant: InstantOrStr | None = Instant.MEMBER, request_options: RequestOptionsOrDict | None = None) -> MatchAllResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.match_all.find_contact_id_by_ac_playload("some example string", AdditionalCriteriaRootDo())
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FindContactIdByAcPlayloadErrorBody
```

**Async**

```python
try:
    response = await async_client.match_all.find_contact_id_by_ac_playload(
        "some example string", AdditionalCriteriaRootDo()
    )
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FindContactIdByAcPlayloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | segmentId |
| <code>body</code> | <code>[AdditionalCriteriaRootDo](activecampaign/models/additional_criteria_root_do.py) \| [AdditionalCriteriaRootDoDict](activecampaign/models/additional_criteria_root_do.py)</code> | The request body. |
| <code>sort</code> | <code>[SortOrStr](activecampaign/models/enums/sort.py) \| None</code> | Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate, udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a particular score.<br><br>Examples: "email", "-phone", "score2", "last_name,-first_name"<br>**Default**: <code>Sort.ID</code> |
| <code>page</code> | <code>int \| None</code> | Page Number<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | Page Size. Maximum: 10,000<br>**Default**: <code>20</code> |
| <code>instant</code> | <code>[InstantOrStr](activecampaign/models/enums/instant.py) \| None</code> | If present, response will return instantly without waiting for the results to be ready<br>**Default**: <code>Instant.MEMBER</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MatchAllResponseRootDo](activecampaign/models/match_all_response_root_do.py)</code> -- Segment and contact evaluation completed

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[FindContactIdByAcPlayloadErrorBody](activecampaign/errors/find_contact_id_by_ac_playload_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorResponseRootDo](activecampaign/models/error_response_root_do.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_result_set_by_id(segment_id: str, run_id: str, *, sort: SortOrStr | None = Sort.ID, page: int | None = 1, page_size: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> MatchAllResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

If the result-set is not ready yet, the response's `is_ready` attribute will be equal to `false`. The match-all request has errored out if the `is_ready` attribute is false and the `run_id_end` attribute contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

result-sets are cached and returned in the same `sort` order that's requested. If the `sort` param is not provided it defaults to `id`. You can specify a different `sort` order than the original request, however this will break the result's cache for this `runId` and re-kick-off a new search for results using the same `runId`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.match_all.get_result_set_by_id("some example string", "some example string")
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResultSetByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.match_all.get_result_set_by_id("some example string", "some example string")
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResultSetByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | segmentId |
| <code>run_id</code> | <code>str</code> | A run id |
| <code>sort</code> | <code>[SortOrStr](activecampaign/models/enums/sort.py) \| None</code> | Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate, udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a particular score.<br><br>Examples: "email", "-phone", "score2", "last_name,-first_name"<br>**Default**: <code>Sort.ID</code> |
| <code>page</code> | <code>int \| None</code> | Page Number<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | Page Size. Maximum: 10,000<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MatchAllResponseRootDo](activecampaign/models/match_all_response_root_do.py)</code> -- Segment match all request started and/or completed

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetResultSetByIdErrorBody](activecampaign/errors/get_result_set_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorResponseRootDo](activecampaign/models/error_response_root_do.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_result_set_by_run_id(segment_id: str, run_id: str, *, page: int | None = 1, page_size: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> MatchAllResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

If the result-set is not ready yet, the response's `is_ready` attribute will be equal to `false`. The match-all request has errored out if the `is_ready` attribute is false and the `run_id_end` attribute contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

Sorting is not supported for this endpoint. This endpoint can be used to pull results from a Match All or a Match Some request. The original sort value will be preserved and there is no risk kicking off a new request

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.match_all.get_result_set_by_run_id("some example string", "some example string")
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResultSetByRunIdErrorBody
```

**Async**

```python
try:
    response = await async_client.match_all.get_result_set_by_run_id("some example string", "some example string")
    # TODO: Handle 'response' of type MatchAllResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResultSetByRunIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | segmentId |
| <code>run_id</code> | <code>str</code> | A run id |
| <code>page</code> | <code>int \| None</code> | Page Number<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | Page Size. Maximum: 10,000<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MatchAllResponseRootDo](activecampaign/models/match_all_response_root_do.py)</code> -- Segment match all request started and/or completed

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetResultSetByRunIdErrorBody](activecampaign/errors/get_result_set_by_run_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorResponseRootDo](activecampaign/models/error_response_root_do.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MatchOne

> Source: [MatchOne](activecampaign/apis/match_one.py)

<details>
<summary><code>def create_match_one_request(segment_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None) -> MatchResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.match_one.create_match_one_request("1ab85f0e-3b5c-4a35-bc07-242c68a7d195", "1524")
    # TODO: Handle 'response' of type MatchResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMatchOneRequestErrorBody
```

**Async**

```python
try:
    response = await async_client.match_one.create_match_one_request("1ab85f0e-3b5c-4a35-bc07-242c68a7d195", "1524")
    # TODO: Handle 'response' of type MatchResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMatchOneRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | SegmentId |
| <code>contact_id</code> | <code>str</code> | ContactId |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MatchResponseRootDo](activecampaign/models/match_response_root_do.py)</code> -- Segment and Contact evaluation completed

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateMatchOneRequestErrorBody](activecampaign/errors/create_match_one_request_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorResponse400RootDo](activecampaign/models/error_response400_root_do.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| 404 | <code>[ErrorResponse404RootDo](activecampaign/models/error_response404_root_do.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def segment_match_check_by_external_id(segment_id: str, contact_id: float, external_id: str, *, request_options: RequestOptionsOrDict | None = None) -> MatchResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.match_one.segment_match_check_by_external_id("some example string", 1.5, "some example string")
    # TODO: Handle 'response' of type MatchResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SegmentMatchCheckByExternalIdErrorBody
```

**Async**

```python
try:
    response = await async_client.match_one.segment_match_check_by_external_id(
        "some example string", 1.5, "some example string"
    )
    # TODO: Handle 'response' of type MatchResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SegmentMatchCheckByExternalIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | SegmentId |
| <code>contact_id</code> | <code>float</code> | ContactId |
| <code>external_id</code> | <code>str</code> | externalId |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MatchResponseRootDo](activecampaign/models/match_response_root_do.py)</code> -- Segment, Contact & ExternalId evaluation completed

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[SegmentMatchCheckByExternalIdErrorBody](activecampaign/errors/segment_match_check_by_external_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorResponseRootDoSegmentsMatchOneApi](activecampaign/models/error_response_root_do_segments_match_one_api.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Messages

> Source: [Messages](activecampaign/apis/messages.py)

<details>
<summary><code>def create_a_new_message(*, body: MessagesRequest | MessagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> MessagesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messages.create_a_new_message()
    # TODO: Handle 'response' of type MessagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateANewMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.create_a_new_message()
    # TODO: Handle 'response' of type MessagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateANewMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MessagesRequest](activecampaign/models/messages_request.py) \| [MessagesRequestDict](activecampaign/models/messages_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MessagesResponse](activecampaign/models/messages_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateANewMessageErrorBody](activecampaign/errors/create_a_new_message_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_message(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messages.delete_a_message("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.delete_a_message("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the message to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteAMessageErrorBody](activecampaign/errors/delete_a_message_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_messages(*, request_options: RequestOptionsOrDict | None = None) -> MessagesResponseListAllMessages</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messages.list_all_messages()
    # TODO: Handle 'response' of type MessagesResponseListAllMessages
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllMessagesErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.list_all_messages()
    # TODO: Handle 'response' of type MessagesResponseListAllMessages
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllMessagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MessagesResponseListAllMessages](activecampaign/models/messages_response_list_all_messages.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllMessagesErrorBody](activecampaign/errors/list_all_messages_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_message(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> MessagesResponseRetrieveAMessage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messages.retrieve_a_message("some example string")
    # TODO: Handle 'response' of type MessagesResponseRetrieveAMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.retrieve_a_message("some example string")
    # TODO: Handle 'response' of type MessagesResponseRetrieveAMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the message to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MessagesResponseRetrieveAMessage](activecampaign/models/messages_response_retrieve_a_message.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAMessageErrorBody](activecampaign/errors/retrieve_a_message_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Messages404ErrorModel](activecampaign/models/messages404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_message(id_: str, *, body: MessagesRequestUpdateAMessage | MessagesRequestUpdateAMessageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> MessagesResponseUpdateAMessage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messages.update_a_message(
        "some example string",
        body=MessagesRequestUpdateAMessage(
            message=MessageMessagesRequest(
                fromname="John Doe",
                fromemail="noreply@example.com",
                reply2="hello@example.com",
                subject="You are subscribing to %LISTNAME%",
                preheader_text="Pre-header Text",
            ),
        ),
    )
    # TODO: Handle 'response' of type MessagesResponseUpdateAMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.messages.update_a_message(
        "some example string",
        body=MessagesRequestUpdateAMessage(
            message=MessageMessagesRequest(
                fromname="John Doe",
                fromemail="noreply@example.com",
                reply2="hello@example.com",
                subject="You are subscribing to %LISTNAME%",
                preheader_text="Pre-header Text",
            ),
        ),
    )
    # TODO: Handle 'response' of type MessagesResponseUpdateAMessage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the message to update |
| <code>body</code> | <code>[MessagesRequestUpdateAMessage](activecampaign/models/messages_request_update_a_message.py) \| [MessagesRequestUpdateAMessageDict](activecampaign/models/messages_request_update_a_message.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MessagesResponseUpdateAMessage](activecampaign/models/messages_response_update_a_message.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateAMessageErrorBody](activecampaign/errors/update_a_message_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Messages404ErrorModel](activecampaign/models/messages404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Metrics

> Source: [Metrics](activecampaign/apis/metrics.py)

<details>
<summary><code>def export_broadcast_metrics(body: SmsBroadcastsExportRequest | SmsBroadcastsExportRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Export broadcast performance metrics as CSV

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.metrics.export_broadcast_metrics(SmsBroadcastsExportRequest())
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.metrics.export_broadcast_metrics(SmsBroadcastsExportRequest())
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SmsBroadcastsExportRequest](activecampaign/models/sms_broadcasts_export_request.py) \| [SmsBroadcastsExportRequestDict](activecampaign/models/sms_broadcasts_export_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Export generated successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_broadcast_metrics(body: SmsBroadcastsMetricsRequest | SmsBroadcastsMetricsRequestDict, *, start_date: Date | None = None, end_date: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> BroadcastMetricsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns metrics for specified broadcast IDs

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.metrics.get_broadcast_metrics(SmsBroadcastsMetricsRequest())
    # TODO: Handle 'response' of type BroadcastMetricsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.metrics.get_broadcast_metrics(SmsBroadcastsMetricsRequest())
    # TODO: Handle 'response' of type BroadcastMetricsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SmsBroadcastsMetricsRequest](activecampaign/models/sms_broadcasts_metrics_request.py) \| [SmsBroadcastsMetricsRequestDict](activecampaign/models/sms_broadcasts_metrics_request.py)</code> | The request body. |
| <code>start_date</code> | <code>Date \| None</code> | Start date for metrics (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>Date \| None</code> | End date for metrics (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BroadcastMetricsResponse](activecampaign/models/broadcast_metrics_response.py)</code> -- Metrics retrieved successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_broadcast_snapshot(*, start_date: Date | None = None, end_date: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> SnapshotResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns snapshot data for all broadcasts

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.metrics.get_broadcast_snapshot()
    # TODO: Handle 'response' of type SnapshotResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.metrics.get_broadcast_snapshot()
    # TODO: Handle 'response' of type SnapshotResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_date</code> | <code>Date \| None</code> | Start date for snapshot (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>Date \| None</code> | End date for snapshot (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SnapshotResponse](activecampaign/models/snapshot_response.py)</code> -- Snapshot retrieved successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_broadcast_snapshot_by_ids(body: SmsBroadcastsMetricsSnapshotRequest | SmsBroadcastsMetricsSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> SnapshotResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns snapshot for specified broadcast IDs

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.metrics.get_broadcast_snapshot_by_ids(SmsBroadcastsMetricsSnapshotRequest())
    # TODO: Handle 'response' of type SnapshotResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.metrics.get_broadcast_snapshot_by_ids(SmsBroadcastsMetricsSnapshotRequest())
    # TODO: Handle 'response' of type SnapshotResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SmsBroadcastsMetricsSnapshotRequest](activecampaign/models/sms_broadcasts_metrics_snapshot_request.py) \| [SmsBroadcastsMetricsSnapshotRequestDict](activecampaign/models/sms_broadcasts_metrics_snapshot_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SnapshotResponse](activecampaign/models/snapshot_response.py)</code> -- Snapshot retrieved successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## MostRecentCountHistory

> Source: [MostRecentCountHistory](activecampaign/apis/most_recent_count_history.py)

<details>
<summary><code>def get_recent_count_history(segment_ids: str, *, request_options: RequestOptionsOrDict | None = None) -> SegmentCountHistoryResponseRootDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One result per segment will be returned. Pagination not supported. Maximum 100 segmentIds per request. SegmentIds in the request that doesn't exist, will simply be ignored

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.most_recent_count_history.get_recent_count_history("some example string")
    # TODO: Handle 'response' of type SegmentCountHistoryResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRecentCountHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.most_recent_count_history.get_recent_count_history("some example string")
    # TODO: Handle 'response' of type SegmentCountHistoryResponseRootDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRecentCountHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_ids</code> | <code>str</code> | A comma separated list of segmentId's. Example: id1,id2,id24,uuid-string,id5454 |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SegmentCountHistoryResponseRootDo](activecampaign/models/segment_count_history_response_root_do.py)</code> -- An array of segment count history results

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetRecentCountHistoryErrorBody](activecampaign/errors/get_recent_count_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorResponseRootDo](activecampaign/models/error_response_root_do.py)</code> |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Notes

> Source: [Notes](activecampaign/apis/notes.py)

<details>
<summary><code>def create_a_note(*, body: NotesRequest | NotesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> NotesResponseCreateANote</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.notes.create_a_note(
        body=NotesRequest(note=NoteNotesRequest(note="This is the text of the note", reltype="Subscriber", relid=2))
    )
    # TODO: Handle 'response' of type NotesResponseCreateANote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateANoteErrorBody
```

**Async**

```python
try:
    response = await async_client.notes.create_a_note(
        body=NotesRequest(note=NoteNotesRequest(note="This is the text of the note", reltype="Subscriber", relid=2))
    )
    # TODO: Handle 'response' of type NotesResponseCreateANote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateANoteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NotesRequest](activecampaign/models/notes_request.py) \| [NotesRequestDict](activecampaign/models/notes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[NotesResponseCreateANote](activecampaign/models/notes_response_create_a_note.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateANoteErrorBody](activecampaign/errors/create_a_note_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_note(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.notes.delete_note("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNoteErrorBody
```

**Async**

```python
try:
    response = await async_client.notes.delete_note("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNoteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the note to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteNoteErrorBody](activecampaign/errors/delete_note_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Notes403ErrorModel](activecampaign/models/notes403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_note(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> NotesResponseRetrieveANote</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.notes.retrieve_a_note("some example string")
    # TODO: Handle 'response' of type NotesResponseRetrieveANote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveANoteErrorBody
```

**Async**

```python
try:
    response = await async_client.notes.retrieve_a_note("some example string")
    # TODO: Handle 'response' of type NotesResponseRetrieveANote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveANoteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the note to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[NotesResponseRetrieveANote](activecampaign/models/notes_response_retrieve_a_note.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveANoteErrorBody](activecampaign/errors/retrieve_a_note_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_list_of_all_notes(*, request_options: RequestOptionsOrDict | None = None) -> NotesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.notes.retrieve_list_of_all_notes()
    # TODO: Handle 'response' of type NotesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.notes.retrieve_list_of_all_notes()
    # TODO: Handle 'response' of type NotesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[NotesResponse](activecampaign/models/notes_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_note(id_: str, *, body: NotesRequestUpdateANote | NotesRequestUpdateANoteDict | None = None, request_options: RequestOptionsOrDict | None = None) -> NotesResponseUpdateANote</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.notes.update_a_note(
        "some example string",
        body=NotesRequestUpdateANote(
            note=NoteNotesRequestUpdateANote(note="This is the text of the note", reltype="Subscriber", relid="2")
        ),
    )
    # TODO: Handle 'response' of type NotesResponseUpdateANote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateANoteErrorBody
```

**Async**

```python
try:
    response = await async_client.notes.update_a_note(
        "some example string",
        body=NotesRequestUpdateANote(
            note=NoteNotesRequestUpdateANote(note="This is the text of the note", reltype="Subscriber", relid="2")
        ),
    )
    # TODO: Handle 'response' of type NotesResponseUpdateANote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateANoteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the note to update |
| <code>body</code> | <code>[NotesRequestUpdateANote](activecampaign/models/notes_request_update_a_note.py) \| [NotesRequestUpdateANoteDict](activecampaign/models/notes_request_update_a_note.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[NotesResponseUpdateANote](activecampaign/models/notes_response_update_a_note.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateANoteErrorBody](activecampaign/errors/update_a_note_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Notes403ErrorModel](activecampaign/models/notes403_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Other

> Source: [Other](activecampaign/apis/other.py)

<details>
<summary><code>def add_domain_to_whitelist(*, body: PrismUrlWhitelistingsRequest | PrismUrlWhitelistingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a domain to the site tracking whitelist

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.add_domain_to_whitelist()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddDomainToWhitelistErrorBody
```

**Async**

```python
try:
    response = await async_client.other.add_domain_to_whitelist()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddDomainToWhitelistErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PrismUrlWhitelistingsRequest](activecampaign/models/prism_url_whitelistings_request.py) \| [PrismUrlWhitelistingsRequestDict](activecampaign/models/prism_url_whitelistings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- Created

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[AddDomainToWhitelistErrorBody](activecampaign/errors/add_domain_to_whitelist_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 409 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_connection(*, body: ConnectionsRequest | ConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ConnectionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new connection resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.create_connection(
        body=ConnectionsRequest(
            connection=ConnectionActiveCampaignApiV3OtherApi(
                service="fooCommerce",
                externalid="toystore123",
                name="Toystore, Inc.",
                logo_url="http://example.com/i/foo.png",
                link_url="http://example.com/foo/",
                list_id="1",
            ),
        ),
    )
    # TODO: Handle 'response' of type ConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.other.create_connection(
        body=ConnectionsRequest(
            connection=ConnectionActiveCampaignApiV3OtherApi(
                service="fooCommerce",
                externalid="toystore123",
                name="Toystore, Inc.",
                logo_url="http://example.com/i/foo.png",
                link_url="http://example.com/foo/",
                list_id="1",
            ),
        ),
    )
    # TODO: Handle 'response' of type ConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectionsRequest](activecampaign/models/connections_request.py) \| [ConnectionsRequestDict](activecampaign/models/connections_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConnectionsResponse](activecampaign/models/connections_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connection(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing connection resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.delete_connection("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.other.delete_connection("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The id of the connection to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteConnectionErrorBody](activecampaign/errors/delete_connection_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_single_record_using_external_id(schemd_id: str, external_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RecordsExternalResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.get_a_single_record_using_external_id("some example string", "some example string")
    # TODO: Handle 'response' of type RecordsExternalResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetASingleRecordUsingExternalIdErrorBody
```

**Async**

```python
try:
    response = await async_client.other.get_a_single_record_using_external_id(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type RecordsExternalResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetASingleRecordUsingExternalIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schemd_id</code> | <code>str</code> | ID of schema |
| <code>external_id</code> | <code>str</code> | External ID for record |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RecordsExternalResponse](activecampaign/models/records_external_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetASingleRecordUsingExternalIdErrorBody](activecampaign/errors/get_a_single_record_using_external_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RecordsExternal400ErrorGetASingleRecordUsingExternalId](activecampaign/models/records_external400_error_get_a_single_record_using_external_id.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connection(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ConnectionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing connection resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.get_connection("some example string")
    # TODO: Handle 'response' of type ConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.other.get_connection("some example string")
    # TODO: Handle 'response' of type ConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The id of the connection to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConnectionsResponse](activecampaign/models/connections_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetConnectionErrorBody](activecampaign/errors/get_connection_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_by_event_id(event_id: str, *, request_options: RequestOptionsOrDict | None = None) -> TrackingLogsContactResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the contact that was involved in an event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.get_contact_by_event_id("some example string")
    # TODO: Handle 'response' of type TrackingLogsContactResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.other.get_contact_by_event_id("some example string")
    # TODO: Handle 'response' of type TrackingLogsContactResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>str</code> | The Event's ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TrackingLogsContactResponse](activecampaign/models/tracking_logs_contact_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_editor_markup(message_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ContentEditorMarkupResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Editor Markup

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.get_editor_markup(1)
    # TODO: Handle 'response' of type ContentEditorMarkupResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEditorMarkupErrorBody
```

**Async**

```python
try:
    response = await async_client.other.get_editor_markup(1)
    # TODO: Handle 'response' of type ContentEditorMarkupResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEditorMarkupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>message_id</code> | <code>int</code> | required |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ContentEditorMarkupResponse](activecampaign/models/content_editor_markup_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetEditorMarkupErrorBody](activecampaign/errors/get_editor_markup_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ContentEditorMarkup404ErrorGetEditorMarkup](activecampaign/models/content_editor_markup404_error_get_editor_markup.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_connections(*, filters_service: str | None = None, filters_externalid: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ConnectionsResponseListAllConnections</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all existing connection resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.list_all_connections()
    # TODO: Handle 'response' of type ConnectionsResponseListAllConnections
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllConnectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.other.list_all_connections()
    # TODO: Handle 'response' of type ConnectionsResponseListAllConnections
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_service</code> | <code>str \| None</code> | Filter by the external service name.<br>**Default**: <code>None</code> |
| <code>filters_externalid</code> | <code>str \| None</code> | Filter by the external id associated with a connection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConnectionsResponseListAllConnections](activecampaign/models/connections_response_list_all_connections.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllConnectionsErrorBody](activecampaign/errors/list_all_connections_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_email_activities(*, filters_subscriberid: int | None = None, filters_deal_id: int | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.list_all_email_activities()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllEmailActivitiesErrorBody
```

**Async**

```python
try:
    response = await async_client.other.list_all_email_activities()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllEmailActivitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_subscriberid</code> | <code>int \| None</code> | Set this parameter to return only email activities belonging to a given subscriber.<br>**Default**: <code>None</code> |
| <code>filters_deal_id</code> | <code>int \| None</code> | Set this parameter to return only email activities belonging to a given deal.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllEmailActivitiesErrorBody](activecampaign/errors/list_all_email_activities_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_whitelisted_domains(*, request_options: RequestOptionsOrDict | None = None) -> PrismUrlWhitelistingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List of all whitelisted site tracking domains

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.list_all_whitelisted_domains()
    # TODO: Handle 'response' of type PrismUrlWhitelistingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.other.list_all_whitelisted_domains()
    # TODO: Handle 'response' of type PrismUrlWhitelistingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PrismUrlWhitelistingsResponse](activecampaign/models/prism_url_whitelistings_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contact_activities(*, contact: int | None = None, after: Date | None = None, include: str | None = "activities to include", orders_tstamp: str | None = None, emails: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

View your contact's recent activity. The activity is generated when a contact is retrieved via /api/3/contacts/[contactID]. This endpoint should be used after retrieving a contact to obtain the latest data. This is useful for searching for contacts that match certain criteria - such as being part of a certain list, or having a specific custom field value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.list_contact_activities()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactActivitiesErrorBody
```

**Async**

```python
try:
    response = await async_client.other.list_contact_activities()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactActivitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact</code> | <code>int \| None</code> | Required Contact ID<br>**Default**: <code>None</code> |
| <code>after</code> | <code>Date \| None</code> | Filter for activities after a specific DateTime<br>**Default**: <code>None</code> |
| <code>include</code> | <code>str \| None</code> | Activities to include: notes, notes.user, recipients, recipients.recipient, reference, reference.automation, reference.campaign, reference.campaign.campaignList, reference.campaign.campaignMessage, reference.campaignMessage, reference.contact, reference.contactList, reference.contactList.list, reference.deal, reference.deal.contact, reference.dealTasktype, reference.link, reference.list, reference.log, reference.log.campaign, reference.log.contact, reference.log.message, reference.message, reference.note, reference.sms, reference.sms.automation, user<br>**Default**: <code>"activities to include"</code> |
| <code>orders_tstamp</code> | <code>str \| None</code> | Order activities by tstamp<br>**Default**: <code>None</code> |
| <code>emails</code> | <code>bool \| None</code> | FALSE: Excludes email data fields under each activity. No specific connection to emails is mentioned in the JSON data.​ TRUE: Returns deal activities that include email data fields like "connection_email." Each deal activity specifies the addition of email connection information along with timestamps and relevant metadata.<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListContactActivitiesErrorBody](activecampaign/errors/list_contact_activities_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def local_events(*, body: LocaleventRequest | LocaleventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Published by TrackCmp. Creates an em_local_event row in production database.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.local_events()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type LocalEventsErrorBody
```

**Async**

```python
try:
    response = await async_client.other.local_events()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type LocalEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[LocaleventRequest](activecampaign/models/localevent_request.py) \| [LocaleventRequestDict](activecampaign/models/localevent_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[LocalEventsErrorBody](activecampaign/errors/local_events_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Localevent403ErrorLocalEvents](activecampaign/models/localevent403_error_local_events.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def personalization_tags(*, scope: str | None = None, campaign_id: int | None = None, request_options: RequestOptionsOrDict | None = None) -> list[StripoPersonalizationTagsResponse]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.personalization_tags()
    # TODO: Handle 'response' of type list[StripoPersonalizationTagsResponse]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PersonalizationTagsErrorBody
```

**Async**

```python
try:
    response = await async_client.other.personalization_tags()
    # TODO: Handle 'response' of type list[StripoPersonalizationTagsResponse]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PersonalizationTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scope</code> | <code>str \| None</code> | (optional) Comma separated values: contacts,accounts,deals,customobjects,message,messageVariables,social,surveymonkey,dropbox,ecom<br>**Default**: <code>None</code> |
| <code>campaign_id</code> | <code>int \| None</code> | (optional)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StripoPersonalizationTagsResponse](activecampaign/models/stripo_personalization_tags_response.py)&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[PersonalizationTagsErrorBody](activecampaign/errors/personalization_tags_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_domain_from_whitelist(*, domain_id: str = "", request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove a domain from the site tracking whitelist

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.remove_domain_from_whitelist(domain_id="")
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.other.remove_domain_from_whitelist(domain_id="")
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_id</code> | <code>str</code> | The id of the whitelisted domain. Can be retrieved using the GET /prism/urlWhitelistings endpoint<br>**Default**: <code>""</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 204

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_contacts_geo_ip_address(geo_address_id: int, *, request_options: RequestOptionsOrDict | None = None) -> GeoIpsGeoAddressResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.retrieve_a_contacts_geo_ip_address(1)
    # TODO: Handle 'response' of type GeoIpsGeoAddressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAContactsGeoIpAddressErrorBody
```

**Async**

```python
try:
    response = await async_client.other.retrieve_a_contacts_geo_ip_address(1)
    # TODO: Handle 'response' of type GeoIpsGeoAddressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAContactsGeoIpAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>geo_address_id</code> | <code>int</code> | ID of the contact |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GeoIpsGeoAddressResponse](activecampaign/models/geo_ips_geo_address_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAContactsGeoIpAddressErrorBody](activecampaign/errors/retrieve_a_contacts_geo_ip_address_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[GeoIpsGeoAddress404ErrorRetrieveAContactsGeoIpAddress](activecampaign/models/geo_ips_geo_address404_error_retrieve_a_contacts_geo_ip_address.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_config(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ConfigsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.set_config("some example string")
    # TODO: Handle 'response' of type ConfigsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.other.set_config("some example string")
    # TODO: Handle 'response' of type ConfigsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the config to edit |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConfigsResponse](activecampaign/models/configs_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[SetConfigErrorBody](activecampaign/errors/set_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Configs404ErrorSetConfig](activecampaign/models/configs404_error_set_config.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stripo_config(*, campaign_id: int | None = None, request_options: RequestOptionsOrDict | None = None) -> StripoConfigResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.stripo_config()
    # TODO: Handle 'response' of type StripoConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StripoConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.other.stripo_config()
    # TODO: Handle 'response' of type StripoConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StripoConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>campaign_id</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StripoConfigResponse](activecampaign/models/stripo_config_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[StripoConfigErrorBody](activecampaign/errors/stripo_config_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[StripoConfig422ErrorStripoConfig](activecampaign/models/stripo_config422_error_stripo_config.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connection(id_: str, *, body: ConnectionsRequestUpdateConnection | ConnectionsRequestUpdateConnectionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ConnectionsResponseUpdateConnection</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing connection resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.other.update_connection(
        "some example string",
        body=ConnectionsRequestUpdateConnection(
            connection=ConnectionConnectionsRequest(externalid="johndoe@example.com", name="Acme, Inc.")
        ),
    )
    # TODO: Handle 'response' of type ConnectionsResponseUpdateConnection
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.other.update_connection(
        "some example string",
        body=ConnectionsRequestUpdateConnection(
            connection=ConnectionConnectionsRequest(externalid="johndoe@example.com", name="Acme, Inc.")
        ),
    )
    # TODO: Handle 'response' of type ConnectionsResponseUpdateConnection
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The id of the connection to update |
| <code>body</code> | <code>[ConnectionsRequestUpdateConnection](activecampaign/models/connections_request_update_connection.py) \| [ConnectionsRequestUpdateConnectionDict](activecampaign/models/connections_request_update_connection.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ConnectionsResponseUpdateConnection](activecampaign/models/connections_response_update_connection.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateConnectionErrorBody](activecampaign/errors/update_connection_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Personalizations

> Source: [Personalizations](activecampaign/apis/personalizations.py)

<details>
<summary><code>def bulk_delete_variables(*, ids: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Bulk delete personalization variables

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.personalizations.bulk_delete_variables()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.personalizations.bulk_delete_variables()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ids</code> | <code>str \| None</code> | List of variables to be deleted, ie: 1,2,3<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_variable(*, body: PersonalizationsRequest | PersonalizationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PersonalizationsResponseCreateVariable</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a personalization variable

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.personalizations.create_variable()
    # TODO: Handle 'response' of type PersonalizationsResponseCreateVariable
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.personalizations.create_variable()
    # TODO: Handle 'response' of type PersonalizationsResponseCreateVariable
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PersonalizationsRequest](activecampaign/models/personalizations_request.py) \| [PersonalizationsRequestDict](activecampaign/models/personalizations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PersonalizationsResponseCreateVariable](activecampaign/models/personalizations_response_create_variable.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_variable(variable_id: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a personalization variable

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.personalizations.delete_variable(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVariableErrorBody
```

**Async**

```python
try:
    response = await async_client.personalizations.delete_variable(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVariableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>variable_id</code> | <code>int</code> | ID (int) of personalization/variable |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteVariableErrorBody](activecampaign/errors/delete_variable_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Personalizations400ErrorDeleteVariable](activecampaign/models/personalizations400_error_delete_variable.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def edit_variable(variable_id: int, *, body: PersonalizationsRequest | PersonalizationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PersonalizationsResponseEditVariable</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Edit a personalization variable

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.personalizations.edit_variable(1)
    # TODO: Handle 'response' of type PersonalizationsResponseEditVariable
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EditVariableErrorBody
```

**Async**

```python
try:
    response = await async_client.personalizations.edit_variable(1)
    # TODO: Handle 'response' of type PersonalizationsResponseEditVariable
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EditVariableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>variable_id</code> | <code>int</code> | ID (int) of personalization/variable |
| <code>body</code> | <code>[PersonalizationsRequest](activecampaign/models/personalizations_request.py) \| [PersonalizationsRequestDict](activecampaign/models/personalizations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PersonalizationsResponseEditVariable](activecampaign/models/personalizations_response_edit_variable.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[EditVariableErrorBody](activecampaign/errors/edit_variable_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Personalizations404ErrorModel](activecampaign/models/personalizations404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_personalization_id_lock(variable_id: str, *, request_options: RequestOptionsOrDict | None = None) -> PersonalizationsLockResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.personalizations.get_personalization_id_lock("some example string")
    # TODO: Handle 'response' of type PersonalizationsLockResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.personalizations.get_personalization_id_lock("some example string")
    # TODO: Handle 'response' of type PersonalizationsLockResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>variable_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PersonalizationsLockResponse](activecampaign/models/personalizations_lock_response.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_variables(*, orders_format: str | None = None, orders_tag: str | None = None, orders_name: str | None = None, orders_content: str | None = None, filter_name: str | None = None, filter_tag: str | None = None, filter_list_name: str | None = None, filter_content: str | None = None, filter_format: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> PersonalizationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a list of personalization variables

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.personalizations.list_variables()
    # TODO: Handle 'response' of type PersonalizationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVariablesErrorBody
```

**Async**

```python
try:
    response = await async_client.personalizations.list_variables()
    # TODO: Handle 'response' of type PersonalizationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVariablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>orders_format</code> | <code>str \| None</code> | Order variables by format (ASC/DESC)<br>**Default**: <code>None</code> |
| <code>orders_tag</code> | <code>str \| None</code> | Order variables by tag (ASC/DESC)<br>**Default**: <code>None</code> |
| <code>orders_name</code> | <code>str \| None</code> | Order variables by name (ASC/DESC)<br>**Default**: <code>None</code> |
| <code>orders_content</code> | <code>str \| None</code> | Order variables by content (ASC/DESC)<br>**Default**: <code>None</code> |
| <code>filter_name</code> | <code>str \| None</code> | Filter by variable name<br>**Default**: <code>None</code> |
| <code>filter_tag</code> | <code>str \| None</code> | Filter by variable tag<br>**Default**: <code>None</code> |
| <code>filter_list_name</code> | <code>str \| None</code> | Filter by name of list<br>**Default**: <code>None</code> |
| <code>filter_content</code> | <code>str \| None</code> | Contents of variable<br>**Default**: <code>None</code> |
| <code>filter_format</code> | <code>str \| None</code> | Filter by tag format (html, text)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Result limit (Default: 20)<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PersonalizationsResponse](activecampaign/models/personalizations_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListVariablesErrorBody](activecampaign/errors/list_variables_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_new_endpoint(variable_id: str, *, request_options: RequestOptionsOrDict | None = None) -> PersonalizationsUnlockResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.personalizations.patch_new_endpoint("some example string")
    # TODO: Handle 'response' of type PersonalizationsUnlockResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.personalizations.patch_new_endpoint("some example string")
    # TODO: Handle 'response' of type PersonalizationsUnlockResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>variable_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PersonalizationsUnlockResponse](activecampaign/models/personalizations_unlock_response.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_variable(variable_id: int, *, request_options: RequestOptionsOrDict | None = None) -> PersonalizationsResponseRetrieveVariable</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an individual personalization variable

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.personalizations.retrieve_variable(1)
    # TODO: Handle 'response' of type PersonalizationsResponseRetrieveVariable
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveVariableErrorBody
```

**Async**

```python
try:
    response = await async_client.personalizations.retrieve_variable(1)
    # TODO: Handle 'response' of type PersonalizationsResponseRetrieveVariable
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveVariableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>variable_id</code> | <code>int</code> | ID (int) of variable |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PersonalizationsResponseRetrieveVariable](activecampaign/models/personalizations_response_retrieve_variable.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveVariableErrorBody](activecampaign/errors/retrieve_variable_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Personalizations404ErrorModel](activecampaign/models/personalizations404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Recipients

> Source: [Recipients](activecampaign/apis/recipients.py)

<details>
<summary><code>def export_broadcast_recipients(broadcast_id: int, body: SmsBroadcastsRecipientsExportRequest | SmsBroadcastsRecipientsExportRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Export recipient data as CSV including full contact records

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipients.export_broadcast_recipients(1, SmsBroadcastsRecipientsExportRequest())
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.recipients.export_broadcast_recipients(1, SmsBroadcastsRecipientsExportRequest())
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>broadcast_id</code> | <code>int</code> | Broadcast ID |
| <code>body</code> | <code>[SmsBroadcastsRecipientsExportRequest](activecampaign/models/sms_broadcasts_recipients_export_request.py) \| [SmsBroadcastsRecipientsExportRequestDict](activecampaign/models/sms_broadcasts_recipients_export_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Export generated successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_broadcast_recipients(broadcast_id: int, *, start_date: Date | None = None, end_date: Date | None = None, filters_deliverability: list[FiltersDeliverabilityOrStr] | None = None, filters_engagement: list[FiltersEngagementOrStr] | None = None, search: str | None = None, order_field: OrderFieldOrStr | None = None, offset: int | None = 0, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> RecipientsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetch all contacts who were sent a specific broadcast

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recipients.get_broadcast_recipients(1)
    # TODO: Handle 'response' of type RecipientsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.recipients.get_broadcast_recipients(1)
    # TODO: Handle 'response' of type RecipientsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>broadcast_id</code> | <code>int</code> | Broadcast ID |
| <code>start_date</code> | <code>Date \| None</code> | Start date (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>Date \| None</code> | End date (YYYY-MM-DD)<br>**Default**: <code>None</code> |
| <code>filters_deliverability</code> | <code>list&#91;[FiltersDeliverabilityOrStr](activecampaign/models/enums/filters_deliverability.py)&#93; \| None</code> | Filter by deliverability status<br>**Default**: <code>None</code> |
| <code>filters_engagement</code> | <code>list&#91;[FiltersEngagementOrStr](activecampaign/models/enums/filters_engagement.py)&#93; \| None</code> | Filter by engagement type<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | Search contacts by name or phone<br>**Default**: <code>None</code> |
| <code>order_field</code> | <code>[OrderFieldOrStr](activecampaign/models/enums/order_field.py) \| None</code> | Order by field<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | Offset for pagination<br>**Default**: <code>0</code> |
| <code>limit</code> | <code>int \| None</code> | Number of items to return<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RecipientsResponse](activecampaign/models/recipients_response.py)</code> -- Recipients retrieved successfully

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## SavedResponses

> Source: [SavedResponses](activecampaign/apis/saved_responses.py)

<details>
<summary><code>def get_a_savedresponse(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> SavedResponsesResponseGetASavedresponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.saved_responses.get_a_savedresponse(1)
    # TODO: Handle 'response' of type SavedResponsesResponseGetASavedresponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetASavedresponseErrorBody
```

**Async**

```python
try:
    response = await async_client.saved_responses.get_a_savedresponse(1)
    # TODO: Handle 'response' of type SavedResponsesResponseGetASavedresponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetASavedresponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the saved Response to recieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SavedResponsesResponseGetASavedresponse](activecampaign/models/saved_responses_response_get_a_savedresponse.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetASavedresponseErrorBody](activecampaign/errors/get_a_savedresponse_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_saved_responses(*, request_options: RequestOptionsOrDict | None = None) -> SavedResponsesResponseListAllSavedResponses</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.saved_responses.list_all_saved_responses()
    # TODO: Handle 'response' of type SavedResponsesResponseListAllSavedResponses
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.saved_responses.list_all_saved_responses()
    # TODO: Handle 'response' of type SavedResponsesResponseListAllSavedResponses
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SavedResponsesResponseListAllSavedResponses](activecampaign/models/saved_responses_response_list_all_saved_responses.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_savedresponse(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.saved_responses.retrieve_a_savedresponse(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveASavedresponseErrorBody
```

**Async**

```python
try:
    response = await async_client.saved_responses.retrieve_a_savedresponse(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveASavedresponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the saved response to remove |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveASavedresponseErrorBody](activecampaign/errors/retrieve_a_savedresponse_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[SavedResponses404ErrorRetrieveASavedresponse](activecampaign/models/saved_responses404_error_retrieve_a_savedresponse.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def saved_responses(*, body: SavedResponsesRequest | SavedResponsesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SavedResponsesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.saved_responses.saved_responses(
        body=SavedResponsesRequest(
            saved_response=SavedResponse(title="Response Title", subject="Response Subject", body="Response Body")
        ),
    )
    # TODO: Handle 'response' of type SavedResponsesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SavedResponsesErrorBody
```

**Async**

```python
try:
    response = await async_client.saved_responses.saved_responses(
        body=SavedResponsesRequest(
            saved_response=SavedResponse(title="Response Title", subject="Response Subject", body="Response Body")
        ),
    )
    # TODO: Handle 'response' of type SavedResponsesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SavedResponsesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SavedResponsesRequest](activecampaign/models/saved_responses_request.py) \| [SavedResponsesRequestDict](activecampaign/models/saved_responses_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SavedResponsesResponse](activecampaign/models/saved_responses_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[SavedResponsesErrorBody](activecampaign/errors/saved_responses_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[SavedResponses422ErrorSavedResponses](activecampaign/models/saved_responses422_error_saved_responses.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_saved_response(id_: int, *, body: SavedResponsesRequestUpdateASavedResponse | SavedResponsesRequestUpdateASavedResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SavedResponsesResponseUpdateASavedResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.saved_responses.update_a_saved_response(
        1,
        body=SavedResponsesRequestUpdateASavedResponse(
            saved_response=SavedResponseSavedResponsesRequest(
                title="Response title", subject="Response subject", body="Response body"
            ),
        ),
    )
    # TODO: Handle 'response' of type SavedResponsesResponseUpdateASavedResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateASavedResponseErrorBody
```

**Async**

```python
try:
    response = await async_client.saved_responses.update_a_saved_response(
        1,
        body=SavedResponsesRequestUpdateASavedResponse(
            saved_response=SavedResponseSavedResponsesRequest(
                title="Response title", subject="Response subject", body="Response body"
            ),
        ),
    )
    # TODO: Handle 'response' of type SavedResponsesResponseUpdateASavedResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateASavedResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the saved response to update |
| <code>body</code> | <code>[SavedResponsesRequestUpdateASavedResponse](activecampaign/models/saved_responses_request_update_a_saved_response.py) \| [SavedResponsesRequestUpdateASavedResponseDict](activecampaign/models/saved_responses_request_update_a_saved_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SavedResponsesResponseUpdateASavedResponse](activecampaign/models/saved_responses_response_update_a_saved_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateASavedResponseErrorBody](activecampaign/errors/update_a_saved_response_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[SavedResponses422ErrorUpdateASavedResponseModel](activecampaign/models/saved_responses422_error_update_a_saved_response_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SavedSegmentSummaries

> Source: [SavedSegmentSummaries](activecampaign/apis/saved_segment_summaries.py)

<details>
<summary><code>def get_saved_segment_summaries(*, page: int | None = None, page_size: int | None = 20, sort: SortSegmentsSavedSegmentSummariesApiOrStr | None = SortSegmentsSavedSegmentSummariesApi.UPDATED_DATE2, search: str | None = None, request_options: RequestOptionsOrDict | None = None) -> SegmentSummaryRootDoWithData</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.saved_segment_summaries.get_saved_segment_summaries(page=1, page_size=10)
    # TODO: Handle 'response' of type SegmentSummaryRootDoWithData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSavedSegmentSummariesErrorBody
```

**Async**

```python
try:
    response = await async_client.saved_segment_summaries.get_saved_segment_summaries(page=1, page_size=10)
    # TODO: Handle 'response' of type SegmentSummaryRootDoWithData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSavedSegmentSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page</code> | <code>int \| None</code> | Page Number<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | Page Size<br>**Default**: <code>20</code> |
| <code>sort</code> | <code>[SortSegmentsSavedSegmentSummariesApiOrStr](activecampaign/models/enums/sort_segments_saved_segment_summaries_api.py) \| None</code> | Single sort value. Dash sign indicates descending order<br>**Default**: <code>SortSegmentsSavedSegmentSummariesApi.UPDATED_DATE2</code> |
| <code>search</code> | <code>str \| None</code> | Search for Saved Segments by name. Not case sensitive<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SegmentSummaryRootDoWithData](activecampaign/models/segment_summary_root_do_with_data.py)</code> -- Retrieved Saved Segment Summaries

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetSavedSegmentSummariesErrorBody](activecampaign/errors/get_saved_segment_summaries_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SegmentSummaryRootDo](activecampaign/models/segment_summary_root_do.py)</code> |
| 401, 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_saved_segment_summaries_by_id(segment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> SegmentSummaryRootDoWithData</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.saved_segment_summaries.get_saved_segment_summaries_by_id(
        "1ab85f0e-3b5c-4a35-bc07-242c68a7d195132"
    )
    # TODO: Handle 'response' of type SegmentSummaryRootDoWithData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSavedSegmentSummariesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.saved_segment_summaries.get_saved_segment_summaries_by_id(
        "1ab85f0e-3b5c-4a35-bc07-242c68a7d195132"
    )
    # TODO: Handle 'response' of type SegmentSummaryRootDoWithData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSavedSegmentSummariesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | SegmentId |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SegmentSummaryRootDoWithData](activecampaign/models/segment_summary_root_do_with_data.py)</code> -- Retrieve a Saved Segment's Summary

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetSavedSegmentSummariesByIdErrorBody](activecampaign/errors/get_saved_segment_summaries_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SegmentSummaryRootDo](activecampaign/models/segment_summary_root_do.py)</code> |
| 401, 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Scores

> Source: [Scores](activecampaign/apis/scores.py)

<details>
<summary><code>def list_all_scores(*, request_options: RequestOptionsOrDict | None = None) -> ScoresResponseListAllScores</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.scores.list_all_scores()
    # TODO: Handle 'response' of type ScoresResponseListAllScores
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.scores.list_all_scores()
    # TODO: Handle 'response' of type ScoresResponseListAllScores
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ScoresResponseListAllScores](activecampaign/models/scores_response_list_all_scores.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_score(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ScoresResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.scores.retrieve_a_score(1)
    # TODO: Handle 'response' of type ScoresResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAScoreErrorBody
```

**Async**

```python
try:
    response = await async_client.scores.retrieve_a_score(1)
    # TODO: Handle 'response' of type ScoresResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAScoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the score to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ScoresResponse](activecampaign/models/scores_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAScoreErrorBody](activecampaign/errors/retrieve_a_score_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Scores404ErrorRetrieveAScore](activecampaign/models/scores404_error_retrieve_a_score.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Segments

> Source: [Segments](activecampaign/apis/segments.py)

<details>
<summary><code>def create_segment(body: RootSuccessDo | RootSuccessDoDict, *, request_options: RequestOptionsOrDict | None = None) -> RootSuccessDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The Segment JSON structure is extremely flexible; Only segments that are supported by the segment-builder are guaranteed to work as expected. Specific Condition types only support a subset of FieldDO and AggregateDO options. Please refer to your account's /app/segments/segment-builder page to verify what Segment JSON configurations are possible.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.segments.create_segment(RootSuccessDo())
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSegmentErrorBody
```

**Async**

```python
try:
    response = await async_client.segments.create_segment(RootSuccessDo())
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RootSuccessDo](activecampaign/models/root_success_do.py) \| [RootSuccessDoDict](activecampaign/models/root_success_do.py)</code> | Segment Request Document Object |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RootSuccessDo](activecampaign/models/root_success_do.py)</code> -- Successfully saved the segment

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateSegmentErrorBody](activecampaign/errors/create_segment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RootErrorDo](activecampaign/models/root_error_do.py)</code> |
| 401, 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_segment(segment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RootSuccessDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.segments.delete_segment("1ab85f0e-3b5c-4a35-bc07-242c68a7d195132")
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSegmentErrorBody
```

**Async**

```python
try:
    response = await async_client.segments.delete_segment("1ab85f0e-3b5c-4a35-bc07-242c68a7d195132")
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | SegmentId |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RootSuccessDo](activecampaign/models/root_success_do.py)</code> -- Deleted the Segment. Response body is what the segment looked like prior to deletion

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteSegmentErrorBody](activecampaign/errors/delete_segment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_segment_historic(segment_id: str, timestamp: int, *, request_options: RequestOptionsOrDict | None = None) -> RootSuccessDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a Segment as it existed at the given point in time. Only segments with non-numeric SegmentIds are supported

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.segments.get_segment_historic("1ab85f0e-3b5c-4a35-bc07-242c68a7d195", 1752701788081)
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSegmentHistoricErrorBody
```

**Async**

```python
try:
    response = await async_client.segments.get_segment_historic("1ab85f0e-3b5c-4a35-bc07-242c68a7d195", 1752701788081)
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSegmentHistoricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | SegmentId |
| <code>timestamp</code> | <code>int</code> | UTC milliseconds from the epoch |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RootSuccessDo](activecampaign/models/root_success_do.py)</code> -- Retrieved Segment as it existed at the given point in time

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetSegmentHistoricErrorBody](activecampaign/errors/get_segment_historic_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_segment(segment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RootSuccessDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.segments.retrieve_segment("1ab85f0e-3b5c-4a35-bc07-242c68a7d195132")
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveSegmentErrorBody
```

**Async**

```python
try:
    response = await async_client.segments.retrieve_segment("1ab85f0e-3b5c-4a35-bc07-242c68a7d195132")
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | SegmentId |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RootSuccessDo](activecampaign/models/root_success_do.py)</code> -- Retrieved most recent version of the requested segment

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveSegmentErrorBody](activecampaign/errors/retrieve_segment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def segment_revert_to_history(segment_id: str, timestamp: int, *, request_options: RequestOptionsOrDict | None = None) -> RootSuccessDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revert a segment to how it looked at a specific point in time. Only segments with non-numeric SegmentIds are supported

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.segments.segment_revert_to_history("1ab85f0e-3b5c-4a35-bc07-242c68a7d195", 1752701788081)
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SegmentRevertToHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.segments.segment_revert_to_history(
        "1ab85f0e-3b5c-4a35-bc07-242c68a7d195", 1752701788081
    )
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SegmentRevertToHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | SegmentId |
| <code>timestamp</code> | <code>int</code> | UTC milliseconds from the epoch |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RootSuccessDo](activecampaign/models/root_success_do.py)</code> -- Segment successfully reverted

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[SegmentRevertToHistoryErrorBody](activecampaign/errors/segment_revert_to_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_segment(segment_id: str, body: RootSuccessDo | RootSuccessDoDict, *, request_options: RequestOptionsOrDict | None = None) -> RootSuccessDo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.segments.update_segment("some example string", RootSuccessDo())
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSegmentErrorBody
```

**Async**

```python
try:
    response = await async_client.segments.update_segment("some example string", RootSuccessDo())
    # TODO: Handle 'response' of type RootSuccessDo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>segment_id</code> | <code>str</code> | SegmentId |
| <code>body</code> | <code>[RootSuccessDo](activecampaign/models/root_success_do.py) \| [RootSuccessDoDict](activecampaign/models/root_success_do.py)</code> | Segment Request Document Object |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RootSuccessDo](activecampaign/models/root_success_do.py)</code> -- Successfully updated the Segment

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateSegmentErrorBody](activecampaign/errors/update_segment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404 | <code>[RawError](activecampaign/core/results.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SiteTrackingApi

> Source: [SiteTrackingApi](activecampaign/apis/site_tracking_api.py)

<details>
<summary><code>def enable_disable_site_tracking(*, body: SiteTrackingRequest | SiteTrackingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SiteTrackingResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enable or disable site tracking

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.site_tracking_api.enable_disable_site_tracking(
        body=SiteTrackingRequest(site_tracking=SiteTrackingSiteTrackingRequest(enabled=True))
    )
    # TODO: Handle 'response' of type SiteTrackingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableDisableSiteTrackingErrorBody
```

**Async**

```python
try:
    response = await async_client.site_tracking_api.enable_disable_site_tracking(
        body=SiteTrackingRequest(site_tracking=SiteTrackingSiteTrackingRequest(enabled=True))
    )
    # TODO: Handle 'response' of type SiteTrackingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableDisableSiteTrackingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SiteTrackingRequest](activecampaign/models/site_tracking_request.py) \| [SiteTrackingRequestDict](activecampaign/models/site_tracking_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SiteTrackingResponse](activecampaign/models/site_tracking_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[EnableDisableSiteTrackingErrorBody](activecampaign/errors/enable_disable_site_tracking_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_site_tracking_code(*, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get site tracking code

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.site_tracking_api.retrieve_site_tracking_code()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveSiteTrackingCodeErrorBody
```

**Async**

```python
try:
    response = await async_client.site_tracking_api.retrieve_site_tracking_code()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveSiteTrackingCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveSiteTrackingCodeErrorBody](activecampaign/errors/retrieve_site_tracking_code_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_site_tracking_status(*, request_options: RequestOptionsOrDict | None = None) -> SiteTrackingResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get site tracking status (enabled or disabled)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.site_tracking_api.retrieve_site_tracking_status()
    # TODO: Handle 'response' of type SiteTrackingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveSiteTrackingStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.site_tracking_api.retrieve_site_tracking_status()
    # TODO: Handle 'response' of type SiteTrackingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveSiteTrackingStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SiteTrackingResponse](activecampaign/models/site_tracking_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveSiteTrackingStatusErrorBody](activecampaign/errors/retrieve_site_tracking_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](activecampaign/apis/tags.py)

<details>
<summary><code>def create_a_new_tag(*, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TagsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.create_a_new_tag(
        body=TagsRequest(tag=TagActiveCampaignApiV3TagsApi(tag="My Tag", tag_type="contact", description="Description"))
    )
    # TODO: Handle 'response' of type TagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.tags.create_a_new_tag(
        body=TagsRequest(tag=TagActiveCampaignApiV3TagsApi(tag="My Tag", tag_type="contact", description="Description"))
    )
    # TODO: Handle 'response' of type TagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagsRequest](activecampaign/models/tags_request.py) \| [TagsRequestDict](activecampaign/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TagsResponse](activecampaign/models/tags_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_tag(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.delete_a_tag(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteATagErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.delete_a_tag(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteATagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the tag to remove |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteATagErrorBody](activecampaign/errors/delete_a_tag_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Tags404ErrorModel](activecampaign/models/tags404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_tag(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> TagsResponseRetrieveATag</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.retrieve_a_tag(1)
    # TODO: Handle 'response' of type TagsResponseRetrieveATag
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveATagErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.retrieve_a_tag(1)
    # TODO: Handle 'response' of type TagsResponseRetrieveATag
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveATagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the tag to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TagsResponseRetrieveATag](activecampaign/models/tags_response_retrieve_a_tag.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveATagErrorBody](activecampaign/errors/retrieve_a_tag_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Tags404ErrorModel](activecampaign/models/tags404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_all_tags(*, search: str | None = None, filters_search_operator: str | None = None, orders_search: OrdersSearchOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> TagsResponseRetrieveAllTags</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.retrieve_all_tags()
    # TODO: Handle 'response' of type TagsResponseRetrieveAllTags
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAllTagsErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.retrieve_all_tags()
    # TODO: Handle 'response' of type TagsResponseRetrieveAllTags
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveAllTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>search</code> | <code>str \| None</code> | Filter by name of tag(s); "contains" operator is assumed.<br>**Default**: <code>None</code> |
| <code>filters_search_operator</code> | <code>str \| None</code> | Filters tags by tag name according to the operator specified. Operators currently supported: `eq`, `neq`, `lt`, `lte`, `gt`, `gte`, `contains`, `starts_with`<br>**Default**: <code>None</code> |
| <code>orders_search</code> | <code>[OrdersSearchOrStr](activecampaign/models/enums/orders_search.py) \| None</code> | Orders filtered results by weight, ascending order, or descending order. If `weight` is used, exact matches are returned first, followed by matches starting with what was filtered by, followed by the rest of the results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TagsResponseRetrieveAllTags](activecampaign/models/tags_response_retrieve_all_tags.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveAllTagsErrorBody](activecampaign/errors/retrieve_all_tags_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_tag(id_: int, *, body: TagsRequestUpdateATag | TagsRequestUpdateATagDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TagsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.update_a_tag(
        1, body=TagsRequestUpdateATag(tag=TagTagsRequest(tag="My Tag", tag_type="contact", description="Description"))
    )
    # TODO: Handle 'response' of type TagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.tags.update_a_tag(
        1, body=TagsRequestUpdateATag(tag=TagTagsRequest(tag="My Tag", tag_type="contact", description="Description"))
    )
    # TODO: Handle 'response' of type TagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the tag to update |
| <code>body</code> | <code>[TagsRequestUpdateATag](activecampaign/models/tags_request_update_a_tag.py) \| [TagsRequestUpdateATagDict](activecampaign/models/tags_request_update_a_tag.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TagsResponse](activecampaign/models/tags_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Tasks

> Source: [Tasks](activecampaign/apis/tasks.py)

<details>
<summary><code>def create_a_task_outcome(*, body: TaskOutcomesRequest | TaskOutcomesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TaskOutcomesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new task outcome

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.create_a_task_outcome()
    # TODO: Handle 'response' of type TaskOutcomesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateATaskOutcomeErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.create_a_task_outcome()
    # TODO: Handle 'response' of type TaskOutcomesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateATaskOutcomeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TaskOutcomesRequest](activecampaign/models/task_outcomes_request.py) \| [TaskOutcomesRequestDict](activecampaign/models/task_outcomes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TaskOutcomesResponse](activecampaign/models/task_outcomes_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateATaskOutcomeErrorBody](activecampaign/errors/create_a_task_outcome_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[TaskOutcomes422ErrorCreateATaskOutcome](activecampaign/models/task_outcomes422_error_create_a_task_outcome.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_task_outcome_1(*, body: TasktypeOutcomeRelsRequest | TasktypeOutcomeRelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TasktypeOutcomeRelsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new task type

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.create_a_task_outcome_1()
    # TODO: Handle 'response' of type TasktypeOutcomeRelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateATaskOutcome1ErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.create_a_task_outcome_1()
    # TODO: Handle 'response' of type TasktypeOutcomeRelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateATaskOutcome1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TasktypeOutcomeRelsRequest](activecampaign/models/tasktype_outcome_rels_request.py) \| [TasktypeOutcomeRelsRequestDict](activecampaign/models/tasktype_outcome_rels_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TasktypeOutcomeRelsResponse](activecampaign/models/tasktype_outcome_rels_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateATaskOutcome1ErrorBody](activecampaign/errors/create_a_task_outcome1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 422 | <code>[TasktypeOutcomeRels422ErrorCreateATaskOutcome1](activecampaign/models/tasktype_outcome_rels422_error_create_a_task_outcome1.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_task_reminder(*, body: TaskNotificationsRequest | TaskNotificationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new task reminder

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.create_a_task_reminder()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateATaskReminderErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.create_a_task_reminder()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateATaskReminderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TaskNotificationsRequest](activecampaign/models/task_notifications_request.py) \| [TaskNotificationsRequestDict](activecampaign/models/task_notifications_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateATaskReminderErrorBody](activecampaign/errors/create_a_task_reminder_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>Any</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_task_outcome(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing task outcome

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.delete_a_task_outcome("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteATaskOutcomeErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.delete_a_task_outcome("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteATaskOutcomeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Task outcome's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteATaskOutcomeErrorBody](activecampaign/errors/delete_a_task_outcome_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[TaskOutccomes404ErrorDeleteATaskOutcome](activecampaign/models/task_outccomes404_error_delete_a_task_outcome.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_task_type_outcome_relation(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing task type - outcome relation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.delete_a_task_type_outcome_relation(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteATaskTypeOutcomeRelationErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.delete_a_task_type_outcome_relation(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteATaskTypeOutcomeRelationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Task type - outcome relation's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteATaskTypeOutcomeRelationErrorBody](activecampaign/errors/delete_a_task_type_outcome_relation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[TasktypeOutcomeRels404ErrorModel](activecampaign/models/tasktype_outcome_rels404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_task_outcomes(*, filters_sentiment: FiltersSentimentOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> TaskOutcomesResponseListAllTaskOutcomes</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all existing task outcomes

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.list_all_task_outcomes()
    # TODO: Handle 'response' of type TaskOutcomesResponseListAllTaskOutcomes
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllTaskOutcomesErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.list_all_task_outcomes()
    # TODO: Handle 'response' of type TaskOutcomesResponseListAllTaskOutcomes
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllTaskOutcomesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_sentiment</code> | <code>[FiltersSentimentOrStr](activecampaign/models/enums/filters_sentiment.py) \| None</code> | 1 is for Negative, 2 is for Neutral and 3 is for Positive<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TaskOutcomesResponseListAllTaskOutcomes](activecampaign/models/task_outcomes_response_list_all_task_outcomes.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllTaskOutcomesErrorBody](activecampaign/errors/list_all_task_outcomes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_task_type_outcome_relations(*, request_options: RequestOptionsOrDict | None = None) -> TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all existing task type - outcome relations

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.list_all_task_type_outcome_relations()
    # TODO: Handle 'response' of type TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllTaskTypeOutcomeRelationsErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.list_all_task_type_outcome_relations()
    # TODO: Handle 'response' of type TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllTaskTypeOutcomeRelationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations](activecampaign/models/tasktype_outcome_rels_response_list_all_task_type_outcome_relations.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllTaskTypeOutcomeRelationsErrorBody](activecampaign/errors/list_all_task_type_outcome_relations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_task_outcome(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> TaskOutcomesResponseRetrieveATaskOutcome</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing task outcome

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.retrieve_a_task_outcome(1)
    # TODO: Handle 'response' of type TaskOutcomesResponseRetrieveATaskOutcome
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveATaskOutcomeErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.retrieve_a_task_outcome(1)
    # TODO: Handle 'response' of type TaskOutcomesResponseRetrieveATaskOutcome
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveATaskOutcomeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Task outcome's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TaskOutcomesResponseRetrieveATaskOutcome](activecampaign/models/task_outcomes_response_retrieve_a_task_outcome.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveATaskOutcomeErrorBody](activecampaign/errors/retrieve_a_task_outcome_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[TaskOutcomes404ErrorRetrieveATaskOutcome](activecampaign/models/task_outcomes404_error_retrieve_a_task_outcome.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_task_type_outcome_relation(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing task type - outcome relation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.retrieve_a_task_type_outcome_relation(1)
    # TODO: Handle 'response' of type TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveATaskTypeOutcomeRelationErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.retrieve_a_task_type_outcome_relation(1)
    # TODO: Handle 'response' of type TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveATaskTypeOutcomeRelationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Task type - outcome relation's id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation](activecampaign/models/tasktype_outcome_rels_response_retrieve_a_task_type_outcome_relation.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveATaskTypeOutcomeRelationErrorBody](activecampaign/errors/retrieve_a_task_type_outcome_relation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[TasktypeOutcomeRels404ErrorModel](activecampaign/models/tasktype_outcome_rels404_error_model.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_task_outcome(id_: int, *, body: TaskOutccomesRequest | TaskOutccomesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TaskOutccomesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing task outcome

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.update_a_task_outcome(1)
    # TODO: Handle 'response' of type TaskOutccomesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateATaskOutcomeErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.update_a_task_outcome(1)
    # TODO: Handle 'response' of type TaskOutccomesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateATaskOutcomeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Task outcome's id |
| <code>body</code> | <code>[TaskOutccomesRequest](activecampaign/models/task_outccomes_request.py) \| [TaskOutccomesRequestDict](activecampaign/models/task_outccomes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TaskOutccomesResponse](activecampaign/models/task_outccomes_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateATaskOutcomeErrorBody](activecampaign/errors/update_a_task_outcome_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 422 | <code>[TaskOutccomes422ErrorUpdateATaskOutcome](activecampaign/models/task_outccomes422_error_update_a_task_outcome.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_task_outcome_1(id_: int, *, body: TasktypeOutcomeRelsRequestUpdateATaskOutcome1 | TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict | None = None, request_options: RequestOptionsOrDict | None = None) -> TasktypeOutcomeRelsResponseUpdateATaskOutcome1</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing task type

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tasks.update_a_task_outcome_1(1, body=TasktypeOutcomeRelsRequestUpdateATaskOutcome1())
    # TODO: Handle 'response' of type TasktypeOutcomeRelsResponseUpdateATaskOutcome1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateATaskOutcome1ErrorBody
```

**Async**

```python
try:
    response = await async_client.tasks.update_a_task_outcome_1(1, body=TasktypeOutcomeRelsRequestUpdateATaskOutcome1())
    # TODO: Handle 'response' of type TasktypeOutcomeRelsResponseUpdateATaskOutcome1
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateATaskOutcome1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Task type - outcome relation's id |
| <code>body</code> | <code>[TasktypeOutcomeRelsRequestUpdateATaskOutcome1](activecampaign/models/tasktype_outcome_rels_request_update_a_task_outcome1.py) \| [TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict](activecampaign/models/tasktype_outcome_rels_request_update_a_task_outcome1.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TasktypeOutcomeRelsResponseUpdateATaskOutcome1](activecampaign/models/tasktype_outcome_rels_response_update_a_task_outcome1.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateATaskOutcome1ErrorBody](activecampaign/errors/update_a_task_outcome1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 422 | <code>[TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf](activecampaign/models/unions/tasktype_outcome_rels_response_update_a_task_outcome1_one_of.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TemplateApi

> Source: [TemplateApi](activecampaign/apis/template_api.py)

<details>
<summary><code>def create_shareable_campaign_template_link(*, api_key: str | None = None, id_: int | None = None, request_options: RequestOptionsOrDict | None = None) -> TemplateShareResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a shareable link to a campaign template

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.template_api.create_shareable_campaign_template_link()
    # TODO: Handle 'response' of type TemplateShareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.template_api.create_shareable_campaign_template_link()
    # TODO: Handle 'response' of type TemplateShareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_key</code> | <code>str \| None</code> | ActiveCampaign Account API Key<br>**Default**: <code>None</code> |
| <code>id_</code> | <code>int \| None</code> | The id of the campaign template to be shared<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TemplateShareResponse](activecampaign/models/unions/template_share_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Templates

> Source: [Templates](activecampaign/apis/templates.py)

<details>
<summary><code>def delete_whats_app_template(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a WhatsApp Template by Id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.templates.delete_whats_app_template(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.templates.delete_whats_app_template(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_whats_app_template(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> WhatsAppTemplateRead</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a WhatsApp Template by Id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.templates.get_whats_app_template(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type WhatsAppTemplateRead
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.templates.get_whats_app_template(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type WhatsAppTemplateRead
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WhatsAppTemplateRead](activecampaign/models/whats_app_template_read.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_whats_app_templates(*, category: CategoryActivecampaignTemplatesApiOrStr | None = None, category_in: list[str] | None = None, channel: int | None = None, channel_in: list[int] | None = None, ordering: str | None = None, page: int | None = None, page_size: int | None = None, search: str | None = None, status: StatusActivecampaignTemplatesApiOrStr | None = None, status_in: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> PaginatedWhatsAppTemplateSimpleReadList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists WhatsApp Templates. You can search with the `name` and `status` fields using the `?seach=my-template-name` query parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.templates.list_whats_app_templates()
    # TODO: Handle 'response' of type PaginatedWhatsAppTemplateSimpleReadList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.templates.list_whats_app_templates()
    # TODO: Handle 'response' of type PaginatedWhatsAppTemplateSimpleReadList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>category</code> | <code>[CategoryActivecampaignTemplatesApiOrStr](activecampaign/models/enums/category_activecampaign_templates_api.py) \| None</code> | * `ACCOUNT_UPDATE` - Account Update<br>* `PAYMENT_UPDATE` - Payment Update<br>* `PERSONAL_FINANCE_UPDATE` - Personal Finance Update<br>* `SHIPPING_UPDATE` - Shipping Update<br>* `RESERVATION_UPDATE` - Reservation Update<br>* `ISSUE_RESOLUTION` - Issue Resolution<br>* `APPOINTMENT_UPDATE` - Appointment Update<br>* `TRANSPORTATION_UPDATE` - Transportation Update<br>* `TICKET_UPDATE` - Ticket Update<br>* `ALERT_UPDATE` - Alert Update<br>* `AUTO_REPLY` - Auto Reply<br>* `TRANSACTIONAL` - Transactional<br>* `MARKETING` - Marketing<br>* `OTP` - Otp<br>* `AUTHENTICATION` - Authentication<br>* `UTILITY` - Utility<br>**Default**: <code>None</code> |
| <code>category_in</code> | <code>list&#91;str&#93; \| None</code> | Multiple values may be separated by commas.<br>**Default**: <code>None</code> |
| <code>channel</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>channel_in</code> | <code>list&#91;int&#93; \| None</code> | Multiple values may be separated by commas.<br>**Default**: <code>None</code> |
| <code>ordering</code> | <code>str \| None</code> | Which field to use when ordering the results.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | A page number within the paginated result set.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | Number of results to return per page.<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | A search term.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusActivecampaignTemplatesApiOrStr](activecampaign/models/enums/status_activecampaign_templates_api.py) \| None</code> | * `draft` - Draft<br>* `approved` - Approved<br>* `in_appeal` - In Appeal<br>* `pending` - Pending<br>* `rejected` - Rejected<br>* `pending_deletion` - Pending Deletion<br>* `deleted` - Deleted<br>* `disabled` - Disabled<br>* `submitted` - Submitted<br>**Default**: <code>None</code> |
| <code>status_in</code> | <code>list&#91;str&#93; \| None</code> | Multiple values may be separated by commas.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PaginatedWhatsAppTemplateSimpleReadList](activecampaign/models/paginated_whats_app_template_simple_read_list.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_a_whats_app_template_message(id_: UUID, phone: str, *, variables: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> WhatsAppTemplateSendPublicResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a single WhatsApp message: select a template to use and call our endpoint with the recipient phone number and the variables the template needs. That's it!

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.templates.send_a_whats_app_template_message(
        UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"), "some example string"
    )
    # TODO: Handle 'response' of type WhatsAppTemplateSendPublicResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.templates.send_a_whats_app_template_message(
        UUID("a3ff7ee5-0c11-49e2-a0d6-7e316626f7b1"), "some example string"
    )
    # TODO: Handle 'response' of type WhatsAppTemplateSendPublicResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Template Id |
| <code>phone</code> | <code>str</code> | The phone number to send the WhatsApp Template to. |
| <code>variables</code> | <code>list&#91;str&#93; \| None</code> | An array of variables to be used in the WhatsApp Template. Variables are taken in order HEADER, BODY and BUTTONs. (e.g. position 0 corresponds to the HEADER (if it exists) or variable {{1}}, position 1 to variable {{2}} and so on.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WhatsAppTemplateSendPublicResponse](activecampaign/models/whats_app_template_send_public_response.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def channels_whatsapp_template_update(id_template: UUID, name: str, language: LanguageEnumOrStr, id_: UUID, category: CategoryEnumOrStr, channel: SimpleChannel | SimpleChannelDict, *, components: FileInput | None = None, status: WhatsAppTemplateStatusEnumOrStr | None = None, rejected_reason: str | None = None, is_deleted: bool | None = None, is_sample: bool | None = None, show_in_sandbox: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> WhatsAppTemplateRead</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a WhatsApp Template by Id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.templates.channels_whatsapp_template_update(
        UUID("00000000-0000-0000-0000-000000000000"),
        "some example string",
        LanguageEnum.AF,
        UUID("00000000-0000-0000-0000-000000000000"),
        CategoryEnum.ACCOUNT_UPDATE,
        SimpleChannel(id=1, channel_id="some example string"),
    )
    # TODO: Handle 'response' of type WhatsAppTemplateRead
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.templates.channels_whatsapp_template_update(
        UUID("00000000-0000-0000-0000-000000000000"),
        "some example string",
        LanguageEnum.AF,
        UUID("00000000-0000-0000-0000-000000000000"),
        CategoryEnum.ACCOUNT_UPDATE,
        SimpleChannel(id=1, channel_id="some example string"),
    )
    # TODO: Handle 'response' of type WhatsAppTemplateRead
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_template</code> | <code>UUID</code> | Value sent with the request. |
| <code>name</code> | <code>str</code> | Value sent with the request. |
| <code>language</code> | <code>[LanguageEnumOrStr](activecampaign/models/enums/language_enum.py)</code> | * `af` - Afrikaans<br>* `sq` - Albanian<br>* `ar` - Arabic<br>* `az` - Azerbaijani<br>* `bn` - Bengali<br>* `bg` - Bulgarian<br>* `ca` - Catalan<br>* `zh_CN` - Chinese (CHN)<br>* `zh_HK` - Chinese (HKG)<br>* `zh_TW` - Chinese (TAI)<br>* `hr` - Croatian<br>* `cs` - Czech<br>* `da` - Danish<br>* `nl` - Dutch<br>* `en` - English<br>* `en_GB` - English (UK)<br>* `en_US` - English (US)<br>* `et` - Estonian<br>* `fil` - Filipino<br>* `fi` - Finnish<br>* `fr` - French<br>* `ka` - Georgian<br>* `de` - German<br>* `el` - Greek<br>* `gu` - Gujarati<br>* `ha` - Hausa<br>* `he` - Hebrew<br>* `hi` - Hindi<br>* `hu` - Hungarian<br>* `id` - Indonesian<br>* `ga` - Irish<br>* `it` - Italian<br>* `ja` - Japanese<br>* `kn` - Kannada<br>* `kk` - Kazakh<br>* `rw_RW` - Kinyarwanda<br>* `ko` - Korean<br>* `ky_KG` - Kyrgyz (Kyrgyzstan)<br>* `lo` - Lao<br>* `lv` - Latvian<br>* `lt` - Lithuanian<br>* `mk` - Macedonian<br>* `ms` - Malay<br>* `ml` - Malayalam<br>* `mr` - Marathi<br>* `nb` - Norwegian<br>* `fa` - Persian<br>* `pl` - Polish<br>* `pt_BR` - Portuguese (BR)<br>* `pt_PT` - Portuguese (POR)<br>* `pa` - Punjabi<br>* `ro` - Romanian<br>* `ru` - Russian<br>* `sr` - Serbian<br>* `sk` - Slovak<br>* `sl` - Slovenian<br>* `es` - Spanish<br>* `es_AR` - Spanish (ARG)<br>* `es_ES` - Spanish (SPA)<br>* `es_MX` - Spanish (MEX)<br>* `sw` - Swahili<br>* `sv` - Swedish<br>* `ta` - Tamil<br>* `te` - Telugu<br>* `th` - Thai<br>* `tr` - Turkish<br>* `uk` - Ukrainian<br>* `ur` - Urdu<br>* `uz` - Uzbek<br>* `vi` - Vietnamese<br>* `zu` - Zulu |
| <code>id_</code> | <code>UUID</code> | The UUID of the WhatsApp Template to be sent. |
| <code>category</code> | <code>[CategoryEnumOrStr](activecampaign/models/enums/category_enum.py)</code> | * `ACCOUNT_UPDATE` - Account Update<br>* `PAYMENT_UPDATE` - Payment Update<br>* `PERSONAL_FINANCE_UPDATE` - Personal Finance Update<br>* `SHIPPING_UPDATE` - Shipping Update<br>* `RESERVATION_UPDATE` - Reservation Update<br>* `ISSUE_RESOLUTION` - Issue Resolution<br>* `APPOINTMENT_UPDATE` - Appointment Update<br>* `TRANSPORTATION_UPDATE` - Transportation Update<br>* `TICKET_UPDATE` - Ticket Update<br>* `ALERT_UPDATE` - Alert Update<br>* `AUTO_REPLY` - Auto Reply<br>* `TRANSACTIONAL` - Transactional<br>* `MARKETING` - Marketing<br>* `OTP` - Otp<br>* `AUTHENTICATION` - Authentication<br>* `UTILITY` - Utility |
| <code>channel</code> | <code>[SimpleChannel](activecampaign/models/simple_channel.py) \| [SimpleChannelDict](activecampaign/models/simple_channel.py)</code> | The ID of the WhatsApp Channel that the WhatsApp Template is for. |
| <code>components</code> | <code>FileInput \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[WhatsAppTemplateStatusEnumOrStr](activecampaign/models/enums/whats_app_template_status_enum.py) \| None</code> | * `draft` - Draft<br>* `approved` - Approved<br>* `in_appeal` - In Appeal<br>* `pending` - Pending<br>* `rejected` - Rejected<br>* `pending_deletion` - Pending Deletion<br>* `deleted` - Deleted<br>* `disabled` - Disabled<br>* `submitted` - Submitted<br>**Default**: <code>None</code> |
| <code>rejected_reason</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>is_deleted</code> | <code>bool \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>is_sample</code> | <code>bool \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>show_in_sandbox</code> | <code>bool \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WhatsAppTemplateRead](activecampaign/models/whats_app_template_read.py)</code>

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_a_template(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> TemplatesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.templates.retrieve_a_template(1)
    # TODO: Handle 'response' of type TemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveATemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.retrieve_a_template(1)
    # TODO: Handle 'response' of type TemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetrieveATemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the template to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TemplatesResponse](activecampaign/models/templates_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RetrieveATemplateErrorBody](activecampaign/errors/retrieve_a_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Templates404ErrorRetrieveATemplate](activecampaign/models/templates404_error_retrieve_a_template.py)</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Users

> Source: [Users](activecampaign/apis/users.py)

<details>
<summary><code>def create_user(*, body: UsersRequest | UsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UsersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new user

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.users.create_user(
        body=UsersRequest(
            user=User(
                username="jdoe",
                email="johndoe@example.com",
                first_name="John",
                last_name="Doe",
                group=4,
                password="myPa$$w0rd",
            ),
        ),
    )
    # TODO: Handle 'response' of type UsersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateUserErrorBody
```

**Async**

```python
try:
    response = await async_client.users.create_user(
        body=UsersRequest(
            user=User(
                username="jdoe",
                email="johndoe@example.com",
                first_name="John",
                last_name="Doe",
                group=4,
                password="myPa$$w0rd",
            ),
        ),
    )
    # TODO: Handle 'response' of type UsersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UsersRequest](activecampaign/models/users_request.py) \| [UsersRequestDict](activecampaign/models/users_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UsersResponse](activecampaign/models/users_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[CreateUserErrorBody](activecampaign/errors/create_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing user

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.users.delete_user(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteUserErrorBody
```

**Async**

```python
try:
    response = await async_client.users.delete_user(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the user you wish to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[DeleteUserErrorBody](activecampaign/errors/delete_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> UsersResponseGetUser</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing user

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.users.get_user(1)
    # TODO: Handle 'response' of type UsersResponseGetUser
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserErrorBody
```

**Async**

```python
try:
    response = await async_client.users.get_user(1)
    # TODO: Handle 'response' of type UsersResponseGetUser
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the user you want to view |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UsersResponseGetUser](activecampaign/models/users_response_get_user.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetUserErrorBody](activecampaign/errors/get_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_email(email: str, *, request_options: RequestOptionsOrDict | None = None) -> UsersEmailResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing user by looking up their email address

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.users.get_user_email("some example string")
    # TODO: Handle 'response' of type UsersEmailResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserEmailErrorBody
```

**Async**

```python
try:
    response = await async_client.users.get_user_email("some example string")
    # TODO: Handle 'response' of type UsersEmailResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserEmailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>email</code> | <code>str</code> | Email address of the user you want to view |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UsersEmailResponse](activecampaign/models/users_email_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetUserEmailErrorBody](activecampaign/errors/get_user_email_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_loggedin(*, request_options: RequestOptionsOrDict | None = None) -> UsersMeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve the logged-in user

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.users.get_user_loggedin()
    # TODO: Handle 'response' of type UsersMeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserLoggedinErrorBody
```

**Async**

```python
try:
    response = await async_client.users.get_user_loggedin()
    # TODO: Handle 'response' of type UsersMeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserLoggedinErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UsersMeResponse](activecampaign/models/users_me_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetUserLoggedinErrorBody](activecampaign/errors/get_user_loggedin_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_username(username: str, *, request_options: RequestOptionsOrDict | None = None) -> UsersUsernameResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing user by looking up their username

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.users.get_user_username("some example string")
    # TODO: Handle 'response' of type UsersUsernameResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserUsernameErrorBody
```

**Async**

```python
try:
    response = await async_client.users.get_user_username("some example string")
    # TODO: Handle 'response' of type UsersUsernameResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserUsernameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>username</code> | <code>str</code> | Username of the user you want to view |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UsersUsernameResponse](activecampaign/models/users_username_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetUserUsernameErrorBody](activecampaign/errors/get_user_username_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_users(*, request_options: RequestOptionsOrDict | None = None) -> UsersResponseListAllUsers</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all existing users

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.users.list_all_users()
    # TODO: Handle 'response' of type UsersResponseListAllUsers
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllUsersErrorBody
```

**Async**

```python
try:
    response = await async_client.users.list_all_users()
    # TODO: Handle 'response' of type UsersResponseListAllUsers
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UsersResponseListAllUsers](activecampaign/models/users_response_list_all_users.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[ListAllUsersErrorBody](activecampaign/errors/list_all_users_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user(id_: int, *, body: UsersRequestUpdateUser | UsersRequestUpdateUserDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UsersResponseUpdateUser</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing user

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.users.update_user(1)
    # TODO: Handle 'response' of type UsersResponseUpdateUser
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateUserErrorBody
```

**Async**

```python
try:
    response = await async_client.users.update_user(1)
    # TODO: Handle 'response' of type UsersResponseUpdateUser
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | ID of the user |
| <code>body</code> | <code>[UsersRequestUpdateUser](activecampaign/models/users_request_update_user.py) \| [UsersRequestUpdateUserDict](activecampaign/models/users_request_update_user.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UsersResponseUpdateUser](activecampaign/models/users_response_update_user.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateUserErrorBody](activecampaign/errors/update_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksApi

> Source: [WebhooksApi](activecampaign/apis/webhooks_api.py)

<details>
<summary><code>def create_webhook(*, body: WebhooksRequest | WebhooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> WebhooksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new webhook

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.create_webhook(
        body=WebhooksRequest(
            webhook=Webhook(
                name="My Hook",
                url="http://example.com/my-hook",
                events=["subscribe", "unsubscribe", "sent"],
                sources=["public", "system"],
            ),
        ),
    )
    # TODO: Handle 'response' of type WebhooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.webhooks_api.create_webhook(
        body=WebhooksRequest(
            webhook=Webhook(
                name="My Hook",
                url="http://example.com/my-hook",
                events=["subscribe", "unsubscribe", "sent"],
                sources=["public", "system"],
            ),
        ),
    )
    # TODO: Handle 'response' of type WebhooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WebhooksRequest](activecampaign/models/webhooks_request.py) \| [WebhooksRequestDict](activecampaign/models/webhooks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhooksResponse](activecampaign/models/webhooks_response.py)</code> -- 201

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing webhook

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.delete_webhook(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.webhooks_api.delete_webhook(1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The webhook id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_list_of_webhook_events(*, request_options: RequestOptionsOrDict | None = None) -> WebhookEventsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all available webhook events

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.get_a_list_of_webhook_events()
    # TODO: Handle 'response' of type WebhookEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.webhooks_api.get_a_list_of_webhook_events()
    # TODO: Handle 'response' of type WebhookEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhookEventsResponse](activecampaign/models/webhook_events_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_list_of_webhooks(*, filters_name: str | None = None, filters_url: str | None = None, filters_listid: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Any</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all existing webhooks

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.get_a_list_of_webhooks()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAListOfWebhooksErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.get_a_list_of_webhooks()
    # TODO: Handle 'response' of type Any
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAListOfWebhooksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filters_name</code> | <code>str \| None</code> | Filter by webhook name<br>**Default**: <code>None</code> |
| <code>filters_url</code> | <code>str \| None</code> | Filter by webhook url<br>**Default**: <code>None</code> |
| <code>filters_listid</code> | <code>str \| None</code> | Filter by webhook's associated list<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>Any</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[GetAListOfWebhooksErrorBody](activecampaign/errors/get_a_list_of_webhooks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_webhook(id_: int, *, request_options: RequestOptionsOrDict | None = None) -> WebhooksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve an existing webhook

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.get_webhook(1)
    # TODO: Handle 'response' of type WebhooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.webhooks_api.get_webhook(1)
    # TODO: Handle 'response' of type WebhooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhooksResponse](activecampaign/models/webhooks_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[RawError](activecampaign/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_webhook(id_: int, *, body: WebhooksRequestUpdateWebhook | WebhooksRequestUpdateWebhookDict | None = None, request_options: RequestOptionsOrDict | None = None) -> WebhooksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing webhook

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_api.update_webhook(
        1,
        body=WebhooksRequestUpdateWebhook(
            webhook=WebhookWebhooksRequest(
                name="My Hook",
                url="http://example.com/my-hook",
                events=["subscribe", "unsubscribe", "sent"],
                sources=["public", "system"],
            ),
        ),
    )
    # TODO: Handle 'response' of type WebhooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWebhookErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_api.update_webhook(
        1,
        body=WebhooksRequestUpdateWebhook(
            webhook=WebhookWebhooksRequest(
                name="My Hook",
                url="http://example.com/my-hook",
                events=["subscribe", "unsubscribe", "sent"],
                sources=["public", "system"],
            ),
        ),
    )
    # TODO: Handle 'response' of type WebhooksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | The webhook id |
| <code>body</code> | <code>[WebhooksRequestUpdateWebhook](activecampaign/models/webhooks_request_update_webhook.py) \| [WebhooksRequestUpdateWebhookDict](activecampaign/models/webhooks_request_update_webhook.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](activecampaign/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhooksResponse](activecampaign/models/webhooks_response.py)</code> -- 200

**OnError**: <code>[ApiError](activecampaign/core/exceptions.py)&#91;[UpdateWebhookErrorBody](activecampaign/errors/update_webhook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](activecampaign/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

