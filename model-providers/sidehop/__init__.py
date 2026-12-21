"""Sidehop model provider for Hermes Agent.

Hermes drives models served by Sidehop over the OpenAI-compatible API at
https://api.sidehop.com/v1 with a SIDEHOP_API_KEY. The model list comes live
from GET /v1/models (public, no key needed), minus the rows an agent cannot
use; fallback_models is the static list Hermes shows when that call fails.
"""

from __future__ import annotations

from providers import register_provider
from providers.base import ProviderProfile

# /v1/models rows an agent cannot drive: jev-1.14 is served on /v1/decisions,
# not chat completions; the others report tool_calls false, or support only
# automatic tool choice (no forced tool_choice).
_NON_AGENT_MODELS = frozenset(
    {
        "jev-1.14",
        "gemma-4-26b-a4b-uncensored",
        "venice-uncensored-1.2",
        "venice-uncensored-role-play",
        "glm-5.4",
        "qwen3.6-plus-uncensored",
        "glm-4.7-flash-heretic",
    }
)


class SidehopProfile(ProviderProfile):
    """Sidehop: the live model list without models an agent cannot drive."""

    def fetch_models(self, *, api_key=None, base_url=None, timeout: float = 8.0):
        ids = super().fetch_models(api_key=api_key, base_url=base_url, timeout=timeout)
        return None if ids is None else [m for m in ids if m not in _NON_AGENT_MODELS]


sidehop = SidehopProfile(
    name="sidehop",
    display_name="Sidehop",
    description="Sidehop: GLM, DeepSeek, Kimi, MiniMax, Qwen and uncensored models on one OpenAI-compatible API",
    signup_url="https://sidehop.com/signup/",
    env_vars=("SIDEHOP_API_KEY", "SIDEHOP_BASE_URL"),
    base_url="https://api.sidehop.com/v1",
    auth_type="api_key",
    default_aux_model="gpt-oss-20b",
    # [0] is the setup default; the live catalog at /v1/models lists the rest.
    fallback_models=(
        "glm-5.3",
        "deepseek-v4.1-flash",
        "deepseek-v4-pro",
        "kimi-k3.1-pro",
        "minimax-m3.1-flash",
        "gpt-oss-120b",
        "gpt-oss-20b",
        "deepseek-v4.1-flash-uncensored",
        "kimi-k3.1-pro-abliterated",
    ),
)

register_provider(sidehop)
