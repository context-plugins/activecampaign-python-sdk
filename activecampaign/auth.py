from __future__ import annotations

from dataclasses import dataclass

from .core import AsyncAuthScheme, AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AuthSchemes:
    sec0: AuthScheme
    api_token: AuthScheme
    partner_api_key: AuthScheme
    partner_jwt_bearer_auth: AuthScheme
    token_auth: AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AsyncAuthSchemes:
    sec0: AsyncAuthScheme
    api_token: AsyncAuthScheme
    partner_api_key: AsyncAuthScheme
    partner_jwt_bearer_auth: AsyncAuthScheme
    token_auth: AsyncAuthScheme
