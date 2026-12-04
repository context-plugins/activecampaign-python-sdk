from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncFileInput,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    FileInput,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    form_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.retrieve_a_template_error import RetrieveATemplateErrorBody, retrieve_a_template_error_mapper
from ..models.enums.category_activecampaign_templates_api import CategoryActivecampaignTemplatesApiOrStr
from ..models.enums.category_enum import CategoryEnumOrStr
from ..models.enums.language_enum import LanguageEnumOrStr
from ..models.enums.status_activecampaign_templates_api import StatusActivecampaignTemplatesApiOrStr
from ..models.enums.whats_app_template_status_enum import WhatsAppTemplateStatusEnumOrStr
from ..models.paginated_whats_app_template_simple_read_list import PaginatedWhatsAppTemplateSimpleReadList
from ..models.simple_channel import SimpleChannel, SimpleChannelDict
from ..models.templates_response import TemplatesResponse
from ..models.whats_app_template_read import WhatsAppTemplateRead
from ..models.whats_app_template_send_public_response import WhatsAppTemplateSendPublicResponse
from ..server.server import Server


class Templates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TemplatesWithRawResponse(client, server, auth)

    def delete_whats_app_template(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Deletes a WhatsApp Template by Id.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No response body

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_whats_app_template(id_, request_options=request_options))

    def get_whats_app_template(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> WhatsAppTemplateRead:
        """Gets a WhatsApp Template by Id.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``WhatsAppTemplateRead`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_whats_app_template(id_, request_options=request_options))

    def list_whats_app_templates(
        self,
        *,
        category: CategoryActivecampaignTemplatesApiOrStr | None = None,
        category_in: list[str] | None = None,
        channel: int | None = None,
        channel_in: list[int] | None = None,
        ordering: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        status: StatusActivecampaignTemplatesApiOrStr | None = None,
        status_in: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedWhatsAppTemplateSimpleReadList:
        """Lists WhatsApp Templates. You can search with the ``name`` and ``status`` fields using the
        ``?seach=my-template-name`` query parameter.

        Args:
            category: * ``ACCOUNT_UPDATE`` - Account Update * ``PAYMENT_UPDATE`` - Payment Update *
                ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update * ``SHIPPING_UPDATE`` - Shipping Update *
                ``RESERVATION_UPDATE`` - Reservation Update * ``ISSUE_RESOLUTION`` - Issue Resolution *
                ``APPOINTMENT_UPDATE`` - Appointment Update * ``TRANSPORTATION_UPDATE`` - Transportation Update *
                ``TICKET_UPDATE`` - Ticket Update * ``ALERT_UPDATE`` - Alert Update * ``AUTO_REPLY`` - Auto Reply *
                ``TRANSACTIONAL`` - Transactional * ``MARKETING`` - Marketing * ``OTP`` - Otp * ``AUTHENTICATION`` -
                Authentication * ``UTILITY`` - Utility
            category_in: Multiple values may be separated by commas.
            channel: Value sent with the request.
            channel_in: Multiple values may be separated by commas.
            ordering: Which field to use when ordering the results.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: A search term.
            status: * ``draft`` - Draft * ``approved`` - Approved * ``in_appeal`` - In Appeal * ``pending`` - Pending *
                ``rejected`` - Rejected * ``pending_deletion`` - Pending Deletion * ``deleted`` - Deleted * ``disabled``
                - Disabled * ``submitted`` - Submitted
            status_in: Multiple values may be separated by commas.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PaginatedWhatsAppTemplateSimpleReadList`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_whats_app_templates(
                category=category,
                category_in=category_in,
                channel=channel,
                channel_in=channel_in,
                ordering=ordering,
                page=page,
                page_size=page_size,
                search=search,
                status=status,
                status_in=status_in,
                request_options=request_options,
            ),
        )

    def send_a_whats_app_template_message(
        self,
        id_: UUID,
        phone: str,
        *,
        variables: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WhatsAppTemplateSendPublicResponse:
        """Send a single WhatsApp message: select a template to use and call our endpoint with the recipient phone
        number and the variables the template needs. That's it!

        Args:
            id_: Template Id
            phone: The phone number to send the WhatsApp Template to.
            variables: An array of variables to be used in the WhatsApp Template. Variables are taken in order HEADER,
                BODY and BUTTONs. (e.g. position 0 corresponds to the HEADER (if it exists) or variable {{1}}, position
                1 to variable {{2}} and so on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``WhatsAppTemplateSendPublicResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.send_a_whats_app_template_message(
                id_, phone, variables=variables, request_options=request_options
            ),
        )

    def channels_whatsapp_template_update(
        self,
        id_template: UUID,
        name: str,
        language: LanguageEnumOrStr,
        id_: UUID,
        category: CategoryEnumOrStr,
        channel: SimpleChannel | SimpleChannelDict,
        *,
        components: FileInput | None = None,
        status: WhatsAppTemplateStatusEnumOrStr | None = None,
        rejected_reason: str | None = None,
        is_deleted: bool | None = None,
        is_sample: bool | None = None,
        show_in_sandbox: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WhatsAppTemplateRead:
        """Update a WhatsApp Template by Id.

        Args:
            id_template: Value sent with the request.
            name: Value sent with the request.
            language: * ``af`` - Afrikaans * ``sq`` - Albanian * ``ar`` - Arabic * ``az`` - Azerbaijani * ``bn`` -
                Bengali * ``bg`` - Bulgarian * ``ca`` - Catalan * ``zh_CN`` - Chinese (CHN) * ``zh_HK`` - Chinese (HKG)
                * ``zh_TW`` - Chinese (TAI) * ``hr`` - Croatian * ``cs`` - Czech * ``da`` - Danish * ``nl`` - Dutch *
                ``en`` - English * ``en_GB`` - English (UK) * ``en_US`` - English (US) * ``et`` - Estonian * ``fil`` -
                Filipino * ``fi`` - Finnish * ``fr`` - French * ``ka`` - Georgian * ``de`` - German * ``el`` - Greek *
                ``gu`` - Gujarati * ``ha`` - Hausa * ``he`` - Hebrew * ``hi`` - Hindi * ``hu`` - Hungarian * ``id`` -
                Indonesian * ``ga`` - Irish * ``it`` - Italian * ``ja`` - Japanese * ``kn`` - Kannada * ``kk`` - Kazakh
                * ``rw_RW`` - Kinyarwanda * ``ko`` - Korean * ``ky_KG`` - Kyrgyz (Kyrgyzstan) * ``lo`` - Lao * ``lv`` -
                Latvian * ``lt`` - Lithuanian * ``mk`` - Macedonian * ``ms`` - Malay * ``ml`` - Malayalam * ``mr`` -
                Marathi * ``nb`` - Norwegian * ``fa`` - Persian * ``pl`` - Polish * ``pt_BR`` - Portuguese (BR) *
                ``pt_PT`` - Portuguese (POR) * ``pa`` - Punjabi * ``ro`` - Romanian * ``ru`` - Russian * ``sr`` -
                Serbian * ``sk`` - Slovak * ``sl`` - Slovenian * ``es`` - Spanish * ``es_AR`` - Spanish (ARG) *
                ``es_ES`` - Spanish (SPA) * ``es_MX`` - Spanish (MEX) * ``sw`` - Swahili * ``sv`` - Swedish * ``ta`` -
                Tamil * ``te`` - Telugu * ``th`` - Thai * ``tr`` - Turkish * ``uk`` - Ukrainian * ``ur`` - Urdu * ``uz``
                - Uzbek * ``vi`` - Vietnamese * ``zu`` - Zulu
            id_: The UUID of the WhatsApp Template to be sent.
            category: * ``ACCOUNT_UPDATE`` - Account Update * ``PAYMENT_UPDATE`` - Payment Update *
                ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update * ``SHIPPING_UPDATE`` - Shipping Update *
                ``RESERVATION_UPDATE`` - Reservation Update * ``ISSUE_RESOLUTION`` - Issue Resolution *
                ``APPOINTMENT_UPDATE`` - Appointment Update * ``TRANSPORTATION_UPDATE`` - Transportation Update *
                ``TICKET_UPDATE`` - Ticket Update * ``ALERT_UPDATE`` - Alert Update * ``AUTO_REPLY`` - Auto Reply *
                ``TRANSACTIONAL`` - Transactional * ``MARKETING`` - Marketing * ``OTP`` - Otp * ``AUTHENTICATION`` -
                Authentication * ``UTILITY`` - Utility
            channel: The ID of the WhatsApp Channel that the WhatsApp Template is for.
            components: Value sent with the request.
            status: * ``draft`` - Draft * ``approved`` - Approved * ``in_appeal`` - In Appeal * ``pending`` - Pending *
                ``rejected`` - Rejected * ``pending_deletion`` - Pending Deletion * ``deleted`` - Deleted * ``disabled``
                - Disabled * ``submitted`` - Submitted
            rejected_reason: Value sent with the request.
            is_deleted: Value sent with the request.
            is_sample: Value sent with the request.
            show_in_sandbox: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``WhatsAppTemplateRead`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.channels_whatsapp_template_update(
                id_template,
                name,
                language,
                id_,
                category,
                channel,
                components=components,
                status=status,
                rejected_reason=rejected_reason,
                is_deleted=is_deleted,
                is_sample=is_sample,
                show_in_sandbox=show_in_sandbox,
                request_options=request_options,
            ),
        )

    def retrieve_a_template(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> TemplatesResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the template to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Templates404ErrorRetrieveATemplate | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_template(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> TemplatesWithRawResponse:
        return self._with_raw_response


class AsyncTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTemplatesWithRawResponse(client, server, auth)

    async def delete_whats_app_template(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a WhatsApp Template by Id.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No response body

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_whats_app_template(id_, request_options=request_options))

    async def get_whats_app_template(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WhatsAppTemplateRead:
        """Gets a WhatsApp Template by Id.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``WhatsAppTemplateRead`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_whats_app_template(id_, request_options=request_options))

    async def list_whats_app_templates(
        self,
        *,
        category: CategoryActivecampaignTemplatesApiOrStr | None = None,
        category_in: list[str] | None = None,
        channel: int | None = None,
        channel_in: list[int] | None = None,
        ordering: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        status: StatusActivecampaignTemplatesApiOrStr | None = None,
        status_in: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedWhatsAppTemplateSimpleReadList:
        """Lists WhatsApp Templates. You can search with the ``name`` and ``status`` fields using the
        ``?seach=my-template-name`` query parameter.

        Args:
            category: * ``ACCOUNT_UPDATE`` - Account Update * ``PAYMENT_UPDATE`` - Payment Update *
                ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update * ``SHIPPING_UPDATE`` - Shipping Update *
                ``RESERVATION_UPDATE`` - Reservation Update * ``ISSUE_RESOLUTION`` - Issue Resolution *
                ``APPOINTMENT_UPDATE`` - Appointment Update * ``TRANSPORTATION_UPDATE`` - Transportation Update *
                ``TICKET_UPDATE`` - Ticket Update * ``ALERT_UPDATE`` - Alert Update * ``AUTO_REPLY`` - Auto Reply *
                ``TRANSACTIONAL`` - Transactional * ``MARKETING`` - Marketing * ``OTP`` - Otp * ``AUTHENTICATION`` -
                Authentication * ``UTILITY`` - Utility
            category_in: Multiple values may be separated by commas.
            channel: Value sent with the request.
            channel_in: Multiple values may be separated by commas.
            ordering: Which field to use when ordering the results.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: A search term.
            status: * ``draft`` - Draft * ``approved`` - Approved * ``in_appeal`` - In Appeal * ``pending`` - Pending *
                ``rejected`` - Rejected * ``pending_deletion`` - Pending Deletion * ``deleted`` - Deleted * ``disabled``
                - Disabled * ``submitted`` - Submitted
            status_in: Multiple values may be separated by commas.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PaginatedWhatsAppTemplateSimpleReadList`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_whats_app_templates(
                category=category,
                category_in=category_in,
                channel=channel,
                channel_in=channel_in,
                ordering=ordering,
                page=page,
                page_size=page_size,
                search=search,
                status=status,
                status_in=status_in,
                request_options=request_options,
            ),
        )

    async def send_a_whats_app_template_message(
        self,
        id_: UUID,
        phone: str,
        *,
        variables: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WhatsAppTemplateSendPublicResponse:
        """Send a single WhatsApp message: select a template to use and call our endpoint with the recipient phone
        number and the variables the template needs. That's it!

        Args:
            id_: Template Id
            phone: The phone number to send the WhatsApp Template to.
            variables: An array of variables to be used in the WhatsApp Template. Variables are taken in order HEADER,
                BODY and BUTTONs. (e.g. position 0 corresponds to the HEADER (if it exists) or variable {{1}}, position
                1 to variable {{2}} and so on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``WhatsAppTemplateSendPublicResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.send_a_whats_app_template_message(
                id_, phone, variables=variables, request_options=request_options
            ),
        )

    async def channels_whatsapp_template_update(
        self,
        id_template: UUID,
        name: str,
        language: LanguageEnumOrStr,
        id_: UUID,
        category: CategoryEnumOrStr,
        channel: SimpleChannel | SimpleChannelDict,
        *,
        components: AsyncFileInput | None = None,
        status: WhatsAppTemplateStatusEnumOrStr | None = None,
        rejected_reason: str | None = None,
        is_deleted: bool | None = None,
        is_sample: bool | None = None,
        show_in_sandbox: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WhatsAppTemplateRead:
        """Update a WhatsApp Template by Id.

        Args:
            id_template: Value sent with the request.
            name: Value sent with the request.
            language: * ``af`` - Afrikaans * ``sq`` - Albanian * ``ar`` - Arabic * ``az`` - Azerbaijani * ``bn`` -
                Bengali * ``bg`` - Bulgarian * ``ca`` - Catalan * ``zh_CN`` - Chinese (CHN) * ``zh_HK`` - Chinese (HKG)
                * ``zh_TW`` - Chinese (TAI) * ``hr`` - Croatian * ``cs`` - Czech * ``da`` - Danish * ``nl`` - Dutch *
                ``en`` - English * ``en_GB`` - English (UK) * ``en_US`` - English (US) * ``et`` - Estonian * ``fil`` -
                Filipino * ``fi`` - Finnish * ``fr`` - French * ``ka`` - Georgian * ``de`` - German * ``el`` - Greek *
                ``gu`` - Gujarati * ``ha`` - Hausa * ``he`` - Hebrew * ``hi`` - Hindi * ``hu`` - Hungarian * ``id`` -
                Indonesian * ``ga`` - Irish * ``it`` - Italian * ``ja`` - Japanese * ``kn`` - Kannada * ``kk`` - Kazakh
                * ``rw_RW`` - Kinyarwanda * ``ko`` - Korean * ``ky_KG`` - Kyrgyz (Kyrgyzstan) * ``lo`` - Lao * ``lv`` -
                Latvian * ``lt`` - Lithuanian * ``mk`` - Macedonian * ``ms`` - Malay * ``ml`` - Malayalam * ``mr`` -
                Marathi * ``nb`` - Norwegian * ``fa`` - Persian * ``pl`` - Polish * ``pt_BR`` - Portuguese (BR) *
                ``pt_PT`` - Portuguese (POR) * ``pa`` - Punjabi * ``ro`` - Romanian * ``ru`` - Russian * ``sr`` -
                Serbian * ``sk`` - Slovak * ``sl`` - Slovenian * ``es`` - Spanish * ``es_AR`` - Spanish (ARG) *
                ``es_ES`` - Spanish (SPA) * ``es_MX`` - Spanish (MEX) * ``sw`` - Swahili * ``sv`` - Swedish * ``ta`` -
                Tamil * ``te`` - Telugu * ``th`` - Thai * ``tr`` - Turkish * ``uk`` - Ukrainian * ``ur`` - Urdu * ``uz``
                - Uzbek * ``vi`` - Vietnamese * ``zu`` - Zulu
            id_: The UUID of the WhatsApp Template to be sent.
            category: * ``ACCOUNT_UPDATE`` - Account Update * ``PAYMENT_UPDATE`` - Payment Update *
                ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update * ``SHIPPING_UPDATE`` - Shipping Update *
                ``RESERVATION_UPDATE`` - Reservation Update * ``ISSUE_RESOLUTION`` - Issue Resolution *
                ``APPOINTMENT_UPDATE`` - Appointment Update * ``TRANSPORTATION_UPDATE`` - Transportation Update *
                ``TICKET_UPDATE`` - Ticket Update * ``ALERT_UPDATE`` - Alert Update * ``AUTO_REPLY`` - Auto Reply *
                ``TRANSACTIONAL`` - Transactional * ``MARKETING`` - Marketing * ``OTP`` - Otp * ``AUTHENTICATION`` -
                Authentication * ``UTILITY`` - Utility
            channel: The ID of the WhatsApp Channel that the WhatsApp Template is for.
            components: Value sent with the request.
            status: * ``draft`` - Draft * ``approved`` - Approved * ``in_appeal`` - In Appeal * ``pending`` - Pending *
                ``rejected`` - Rejected * ``pending_deletion`` - Pending Deletion * ``deleted`` - Deleted * ``disabled``
                - Disabled * ``submitted`` - Submitted
            rejected_reason: Value sent with the request.
            is_deleted: Value sent with the request.
            is_sample: Value sent with the request.
            show_in_sandbox: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``WhatsAppTemplateRead`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.channels_whatsapp_template_update(
                id_template,
                name,
                language,
                id_,
                category,
                channel,
                components=components,
                status=status,
                rejected_reason=rejected_reason,
                is_deleted=is_deleted,
                is_sample=is_sample,
                show_in_sandbox=show_in_sandbox,
                request_options=request_options,
            ),
        )

    async def retrieve_a_template(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TemplatesResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the template to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Templates404ErrorRetrieveATemplate | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_template(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTemplatesWithRawResponse:
        return self._with_raw_response


class TemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_whats_app_template(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Deletes a WhatsApp Template by Id.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template/{id}"
            ),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.token_auth,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_whats_app_template(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WhatsAppTemplateRead, RawError]:
        """Gets a WhatsApp Template by Id.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template/{id}"
            ),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[WhatsAppTemplateRead],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_whats_app_templates(
        self,
        *,
        category: CategoryActivecampaignTemplatesApiOrStr | None = None,
        category_in: list[str] | None = None,
        channel: int | None = None,
        channel_in: list[int] | None = None,
        ordering: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        status: StatusActivecampaignTemplatesApiOrStr | None = None,
        status_in: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedWhatsAppTemplateSimpleReadList, RawError]:
        """Lists WhatsApp Templates. You can search with the ``name`` and ``status`` fields using the
        ``?seach=my-template-name`` query parameter.

        Args:
            category: * ``ACCOUNT_UPDATE`` - Account Update * ``PAYMENT_UPDATE`` - Payment Update *
                ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update * ``SHIPPING_UPDATE`` - Shipping Update *
                ``RESERVATION_UPDATE`` - Reservation Update * ``ISSUE_RESOLUTION`` - Issue Resolution *
                ``APPOINTMENT_UPDATE`` - Appointment Update * ``TRANSPORTATION_UPDATE`` - Transportation Update *
                ``TICKET_UPDATE`` - Ticket Update * ``ALERT_UPDATE`` - Alert Update * ``AUTO_REPLY`` - Auto Reply *
                ``TRANSACTIONAL`` - Transactional * ``MARKETING`` - Marketing * ``OTP`` - Otp * ``AUTHENTICATION`` -
                Authentication * ``UTILITY`` - Utility
            category_in: Multiple values may be separated by commas.
            channel: Value sent with the request.
            channel_in: Multiple values may be separated by commas.
            ordering: Which field to use when ordering the results.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: A search term.
            status: * ``draft`` - Draft * ``approved`` - Approved * ``in_appeal`` - In Appeal * ``pending`` - Pending *
                ``rejected`` - Rejected * ``pending_deletion`` - Pending Deletion * ``deleted`` - Deleted * ``disabled``
                - Disabled * ``submitted`` - Submitted
            status_in: Multiple values may be separated by commas.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template"
            ),
            query_params=[
                param[CategoryActivecampaignTemplatesApiOrStr | None]("category", category),
                param[list[str] | None]("category__in", category_in, style="csv"),
                param[int | None]("channel", channel),
                param[list[int] | None]("channel__in", channel_in, style="csv"),
                param[str | None]("ordering", ordering),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[str | None]("search", search),
                param[StatusActivecampaignTemplatesApiOrStr | None]("status", status),
                param[list[str] | None]("status__in", status_in, style="csv"),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[PaginatedWhatsAppTemplateSimpleReadList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def send_a_whats_app_template_message(
        self,
        id_: UUID,
        phone: str,
        *,
        variables: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WhatsAppTemplateSendPublicResponse, RawError]:
        """Send a single WhatsApp message: select a template to use and call our endpoint with the recipient phone
        number and the variables the template needs. That's it!

        Args:
            id_: Template Id
            phone: The phone number to send the WhatsApp Template to.
            variables: An array of variables to be used in the WhatsApp Template. Variables are taken in order HEADER,
                BODY and BUTTONs. (e.g. position 0 corresponds to the HEADER (if it exists) or variable {{1}}, position
                1 to variable {{2}} and so on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template/{id}/send"
            ),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str]("phone", phone), param[list[str] | None]("variables", variables)),
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[WhatsAppTemplateSendPublicResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def channels_whatsapp_template_update(
        self,
        id_template: UUID,
        name: str,
        language: LanguageEnumOrStr,
        id_: UUID,
        category: CategoryEnumOrStr,
        channel: SimpleChannel | SimpleChannelDict,
        *,
        components: FileInput | None = None,
        status: WhatsAppTemplateStatusEnumOrStr | None = None,
        rejected_reason: str | None = None,
        is_deleted: bool | None = None,
        is_sample: bool | None = None,
        show_in_sandbox: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WhatsAppTemplateRead, RawError]:
        """Update a WhatsApp Template by Id.

        Args:
            id_template: Value sent with the request.
            name: Value sent with the request.
            language: * ``af`` - Afrikaans * ``sq`` - Albanian * ``ar`` - Arabic * ``az`` - Azerbaijani * ``bn`` -
                Bengali * ``bg`` - Bulgarian * ``ca`` - Catalan * ``zh_CN`` - Chinese (CHN) * ``zh_HK`` - Chinese (HKG)
                * ``zh_TW`` - Chinese (TAI) * ``hr`` - Croatian * ``cs`` - Czech * ``da`` - Danish * ``nl`` - Dutch *
                ``en`` - English * ``en_GB`` - English (UK) * ``en_US`` - English (US) * ``et`` - Estonian * ``fil`` -
                Filipino * ``fi`` - Finnish * ``fr`` - French * ``ka`` - Georgian * ``de`` - German * ``el`` - Greek *
                ``gu`` - Gujarati * ``ha`` - Hausa * ``he`` - Hebrew * ``hi`` - Hindi * ``hu`` - Hungarian * ``id`` -
                Indonesian * ``ga`` - Irish * ``it`` - Italian * ``ja`` - Japanese * ``kn`` - Kannada * ``kk`` - Kazakh
                * ``rw_RW`` - Kinyarwanda * ``ko`` - Korean * ``ky_KG`` - Kyrgyz (Kyrgyzstan) * ``lo`` - Lao * ``lv`` -
                Latvian * ``lt`` - Lithuanian * ``mk`` - Macedonian * ``ms`` - Malay * ``ml`` - Malayalam * ``mr`` -
                Marathi * ``nb`` - Norwegian * ``fa`` - Persian * ``pl`` - Polish * ``pt_BR`` - Portuguese (BR) *
                ``pt_PT`` - Portuguese (POR) * ``pa`` - Punjabi * ``ro`` - Romanian * ``ru`` - Russian * ``sr`` -
                Serbian * ``sk`` - Slovak * ``sl`` - Slovenian * ``es`` - Spanish * ``es_AR`` - Spanish (ARG) *
                ``es_ES`` - Spanish (SPA) * ``es_MX`` - Spanish (MEX) * ``sw`` - Swahili * ``sv`` - Swedish * ``ta`` -
                Tamil * ``te`` - Telugu * ``th`` - Thai * ``tr`` - Turkish * ``uk`` - Ukrainian * ``ur`` - Urdu * ``uz``
                - Uzbek * ``vi`` - Vietnamese * ``zu`` - Zulu
            id_: The UUID of the WhatsApp Template to be sent.
            category: * ``ACCOUNT_UPDATE`` - Account Update * ``PAYMENT_UPDATE`` - Payment Update *
                ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update * ``SHIPPING_UPDATE`` - Shipping Update *
                ``RESERVATION_UPDATE`` - Reservation Update * ``ISSUE_RESOLUTION`` - Issue Resolution *
                ``APPOINTMENT_UPDATE`` - Appointment Update * ``TRANSPORTATION_UPDATE`` - Transportation Update *
                ``TICKET_UPDATE`` - Ticket Update * ``ALERT_UPDATE`` - Alert Update * ``AUTO_REPLY`` - Auto Reply *
                ``TRANSACTIONAL`` - Transactional * ``MARKETING`` - Marketing * ``OTP`` - Otp * ``AUTHENTICATION`` -
                Authentication * ``UTILITY`` - Utility
            channel: The ID of the WhatsApp Channel that the WhatsApp Template is for.
            components: Value sent with the request.
            status: * ``draft`` - Draft * ``approved`` - Approved * ``in_appeal`` - In Appeal * ``pending`` - Pending *
                ``rejected`` - Rejected * ``pending_deletion`` - Pending Deletion * ``deleted`` - Deleted * ``disabled``
                - Disabled * ``submitted`` - Submitted
            rejected_reason: Value sent with the request.
            is_deleted: Value sent with the request.
            is_sample: Value sent with the request.
            show_in_sandbox: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template/{id}"
            ),
            path_params=[param[UUID]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("name", name),
                param[LanguageEnumOrStr]("language", language),
                param[UUID]("id", id_),
                param[CategoryEnumOrStr]("category", category),
                param[SimpleChannel | SimpleChannelDict]("channel", channel),
                param[FileInput | None]("components", components),
                param[WhatsAppTemplateStatusEnumOrStr | None]("status", status),
                param[str | None]("rejected_reason", rejected_reason),
                param[bool | None]("is_deleted", is_deleted),
                param[bool | None]("is_sample", is_sample),
                param[bool | None]("show_in_sandbox", show_in_sandbox),
            ),
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[WhatsAppTemplateRead],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_a_template(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TemplatesResponse, RetrieveATemplateErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the template to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/templates/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TemplatesResponse],
            error_mapper=retrieve_a_template_error_mapper,
            request_options=request_options,
        )


class AsyncTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_whats_app_template(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Deletes a WhatsApp Template by Id.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template/{id}"
            ),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.token_auth,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_whats_app_template(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WhatsAppTemplateRead, RawError]:
        """Gets a WhatsApp Template by Id.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template/{id}"
            ),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[WhatsAppTemplateRead],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_whats_app_templates(
        self,
        *,
        category: CategoryActivecampaignTemplatesApiOrStr | None = None,
        category_in: list[str] | None = None,
        channel: int | None = None,
        channel_in: list[int] | None = None,
        ordering: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        status: StatusActivecampaignTemplatesApiOrStr | None = None,
        status_in: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedWhatsAppTemplateSimpleReadList, RawError]:
        """Lists WhatsApp Templates. You can search with the ``name`` and ``status`` fields using the
        ``?seach=my-template-name`` query parameter.

        Args:
            category: * ``ACCOUNT_UPDATE`` - Account Update * ``PAYMENT_UPDATE`` - Payment Update *
                ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update * ``SHIPPING_UPDATE`` - Shipping Update *
                ``RESERVATION_UPDATE`` - Reservation Update * ``ISSUE_RESOLUTION`` - Issue Resolution *
                ``APPOINTMENT_UPDATE`` - Appointment Update * ``TRANSPORTATION_UPDATE`` - Transportation Update *
                ``TICKET_UPDATE`` - Ticket Update * ``ALERT_UPDATE`` - Alert Update * ``AUTO_REPLY`` - Auto Reply *
                ``TRANSACTIONAL`` - Transactional * ``MARKETING`` - Marketing * ``OTP`` - Otp * ``AUTHENTICATION`` -
                Authentication * ``UTILITY`` - Utility
            category_in: Multiple values may be separated by commas.
            channel: Value sent with the request.
            channel_in: Multiple values may be separated by commas.
            ordering: Which field to use when ordering the results.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: A search term.
            status: * ``draft`` - Draft * ``approved`` - Approved * ``in_appeal`` - In Appeal * ``pending`` - Pending *
                ``rejected`` - Rejected * ``pending_deletion`` - Pending Deletion * ``deleted`` - Deleted * ``disabled``
                - Disabled * ``submitted`` - Submitted
            status_in: Multiple values may be separated by commas.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template"
            ),
            query_params=[
                param[CategoryActivecampaignTemplatesApiOrStr | None]("category", category),
                param[list[str] | None]("category__in", category_in, style="csv"),
                param[int | None]("channel", channel),
                param[list[int] | None]("channel__in", channel_in, style="csv"),
                param[str | None]("ordering", ordering),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[str | None]("search", search),
                param[StatusActivecampaignTemplatesApiOrStr | None]("status", status),
                param[list[str] | None]("status__in", status_in, style="csv"),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[PaginatedWhatsAppTemplateSimpleReadList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def send_a_whats_app_template_message(
        self,
        id_: UUID,
        phone: str,
        *,
        variables: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WhatsAppTemplateSendPublicResponse, RawError]:
        """Send a single WhatsApp message: select a template to use and call our endpoint with the recipient phone
        number and the variables the template needs. That's it!

        Args:
            id_: Template Id
            phone: The phone number to send the WhatsApp Template to.
            variables: An array of variables to be used in the WhatsApp Template. Variables are taken in order HEADER,
                BODY and BUTTONs. (e.g. position 0 corresponds to the HEADER (if it exists) or variable {{1}}, position
                1 to variable {{2}} and so on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template/{id}/send"
            ),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str]("phone", phone), param[list[str] | None]("variables", variables)),
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[WhatsAppTemplateSendPublicResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def channels_whatsapp_template_update(
        self,
        id_template: UUID,
        name: str,
        language: LanguageEnumOrStr,
        id_: UUID,
        category: CategoryEnumOrStr,
        channel: SimpleChannel | SimpleChannelDict,
        *,
        components: AsyncFileInput | None = None,
        status: WhatsAppTemplateStatusEnumOrStr | None = None,
        rejected_reason: str | None = None,
        is_deleted: bool | None = None,
        is_sample: bool | None = None,
        show_in_sandbox: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WhatsAppTemplateRead, RawError]:
        """Update a WhatsApp Template by Id.

        Args:
            id_template: Value sent with the request.
            name: Value sent with the request.
            language: * ``af`` - Afrikaans * ``sq`` - Albanian * ``ar`` - Arabic * ``az`` - Azerbaijani * ``bn`` -
                Bengali * ``bg`` - Bulgarian * ``ca`` - Catalan * ``zh_CN`` - Chinese (CHN) * ``zh_HK`` - Chinese (HKG)
                * ``zh_TW`` - Chinese (TAI) * ``hr`` - Croatian * ``cs`` - Czech * ``da`` - Danish * ``nl`` - Dutch *
                ``en`` - English * ``en_GB`` - English (UK) * ``en_US`` - English (US) * ``et`` - Estonian * ``fil`` -
                Filipino * ``fi`` - Finnish * ``fr`` - French * ``ka`` - Georgian * ``de`` - German * ``el`` - Greek *
                ``gu`` - Gujarati * ``ha`` - Hausa * ``he`` - Hebrew * ``hi`` - Hindi * ``hu`` - Hungarian * ``id`` -
                Indonesian * ``ga`` - Irish * ``it`` - Italian * ``ja`` - Japanese * ``kn`` - Kannada * ``kk`` - Kazakh
                * ``rw_RW`` - Kinyarwanda * ``ko`` - Korean * ``ky_KG`` - Kyrgyz (Kyrgyzstan) * ``lo`` - Lao * ``lv`` -
                Latvian * ``lt`` - Lithuanian * ``mk`` - Macedonian * ``ms`` - Malay * ``ml`` - Malayalam * ``mr`` -
                Marathi * ``nb`` - Norwegian * ``fa`` - Persian * ``pl`` - Polish * ``pt_BR`` - Portuguese (BR) *
                ``pt_PT`` - Portuguese (POR) * ``pa`` - Punjabi * ``ro`` - Romanian * ``ru`` - Russian * ``sr`` -
                Serbian * ``sk`` - Slovak * ``sl`` - Slovenian * ``es`` - Spanish * ``es_AR`` - Spanish (ARG) *
                ``es_ES`` - Spanish (SPA) * ``es_MX`` - Spanish (MEX) * ``sw`` - Swahili * ``sv`` - Swedish * ``ta`` -
                Tamil * ``te`` - Telugu * ``th`` - Thai * ``tr`` - Turkish * ``uk`` - Ukrainian * ``ur`` - Urdu * ``uz``
                - Uzbek * ``vi`` - Vietnamese * ``zu`` - Zulu
            id_: The UUID of the WhatsApp Template to be sent.
            category: * ``ACCOUNT_UPDATE`` - Account Update * ``PAYMENT_UPDATE`` - Payment Update *
                ``PERSONAL_FINANCE_UPDATE`` - Personal Finance Update * ``SHIPPING_UPDATE`` - Shipping Update *
                ``RESERVATION_UPDATE`` - Reservation Update * ``ISSUE_RESOLUTION`` - Issue Resolution *
                ``APPOINTMENT_UPDATE`` - Appointment Update * ``TRANSPORTATION_UPDATE`` - Transportation Update *
                ``TICKET_UPDATE`` - Ticket Update * ``ALERT_UPDATE`` - Alert Update * ``AUTO_REPLY`` - Auto Reply *
                ``TRANSACTIONAL`` - Transactional * ``MARKETING`` - Marketing * ``OTP`` - Otp * ``AUTHENTICATION`` -
                Authentication * ``UTILITY`` - Utility
            channel: The ID of the WhatsApp Channel that the WhatsApp Template is for.
            components: Value sent with the request.
            status: * ``draft`` - Draft * ``approved`` - Approved * ``in_appeal`` - In Appeal * ``pending`` - Pending *
                ``rejected`` - Rejected * ``pending_deletion`` - Pending Deletion * ``deleted`` - Deleted * ``disabled``
                - Disabled * ``submitted`` - Submitted
            rejected_reason: Value sent with the request.
            is_deleted: Value sent with the request.
            is_sample: Value sent with the request.
            show_in_sandbox: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/channels/whatsapp/template/{id}"
            ),
            path_params=[param[UUID]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("name", name),
                param[LanguageEnumOrStr]("language", language),
                param[UUID]("id", id_),
                param[CategoryEnumOrStr]("category", category),
                param[SimpleChannel | SimpleChannelDict]("channel", channel),
                param[FileInput | None]("components", components),
                param[WhatsAppTemplateStatusEnumOrStr | None]("status", status),
                param[str | None]("rejected_reason", rejected_reason),
                param[bool | None]("is_deleted", is_deleted),
                param[bool | None]("is_sample", is_sample),
                param[bool | None]("show_in_sandbox", show_in_sandbox),
            ),
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[WhatsAppTemplateRead],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_a_template(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TemplatesResponse, RetrieveATemplateErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the template to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/templates/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TemplatesResponse],
            error_mapper=retrieve_a_template_error_mapper,
            request_options=request_options,
        )
