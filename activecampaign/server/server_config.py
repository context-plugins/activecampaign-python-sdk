from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://{yourAccountName}.api-us1.com/api/3"
    your_account_name: str = "yourAccountName"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(
            base_url=self.base_url, path=path, variables=[param[str]("yourAccountName", self.your_account_name)]
        )


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    your_account_name: NotRequired[str]


class DefaultPartnersAiCustomizationDocumentsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://agency-partner-hub-web.global-aws-use1-p.app-us1.com/"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultPartnersAiCustomizationDocumentsApiConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultWhatsAppConversationsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://{youraccountname}.api-us1.com/api/3"
    youraccountname: str = "youraccountnameDefaultValue"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(
            base_url=self.base_url, path=path, variables=[param[str]("youraccountname", self.youraccountname)]
        )


class DefaultWhatsAppConversationsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    youraccountname: NotRequired[str]


class DefaultSegmentsCountHistoryApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://{yourAccountName}.api-us1.com"
    your_account_name: str = "yourAccountName"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(
            base_url=self.base_url, path=path, variables=[param[str]("yourAccountName", self.your_account_name)]
        )


class DefaultSegmentsCountHistoryApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    your_account_name: NotRequired[str]


class DefaultTrackcmpEventApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://trackcmp.net"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultTrackcmpEventApiConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultV2TemplateApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://{youraccountname}.api-us1.com/api/2"
    youraccountname: str = "youraccountname"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(
            base_url=self.base_url, path=path, variables=[param[str]("youraccountname", self.youraccountname)]
        )


class DefaultV2TemplateApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    youraccountname: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_partners_ai_customization_documents_api: DefaultPartnersAiCustomizationDocumentsApiConfig = Field(
        default_factory=DefaultPartnersAiCustomizationDocumentsApiConfig
    )
    default_whats_app_conversations_api: DefaultWhatsAppConversationsApiConfig = Field(
        default_factory=DefaultWhatsAppConversationsApiConfig
    )
    default_segments_count_history_api: DefaultSegmentsCountHistoryApiConfig = Field(
        default_factory=DefaultSegmentsCountHistoryApiConfig
    )
    default_trackcmp_event_api: DefaultTrackcmpEventApiConfig = Field(default_factory=DefaultTrackcmpEventApiConfig)
    default_v2_template_api: DefaultV2TemplateApiConfig = Field(default_factory=DefaultV2TemplateApiConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_partners_ai_customization_documents_api: NotRequired[DefaultPartnersAiCustomizationDocumentsApiConfigDict]
    default_whats_app_conversations_api: NotRequired[DefaultWhatsAppConversationsApiConfigDict]
    default_segments_count_history_api: NotRequired[DefaultSegmentsCountHistoryApiConfigDict]
    default_trackcmp_event_api: NotRequired[DefaultTrackcmpEventApiConfigDict]
    default_v2_template_api: NotRequired[DefaultV2TemplateApiConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
