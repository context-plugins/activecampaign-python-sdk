from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_partners_ai_customization_documents_api(self, path: str) -> UrlTemplate:
        return self.config.default_partners_ai_customization_documents_api.resolve(path)

    def default_whats_app_conversations_api(self, path: str) -> UrlTemplate:
        return self.config.default_whats_app_conversations_api.resolve(path)

    def default_segments_count_history_api(self, path: str) -> UrlTemplate:
        return self.config.default_segments_count_history_api.resolve(path)

    def default_trackcmp_event_api(self, path: str) -> UrlTemplate:
        return self.config.default_trackcmp_event_api.resolve(path)

    def default_v2_template_api(self, path: str) -> UrlTemplate:
        return self.config.default_v2_template_api.resolve(path)
