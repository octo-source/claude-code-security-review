"""
Constants and configuration values for ClaudeCode.
"""

import os

# API Configuration
ANTHROPIC_PROVIDER = 'anthropic'
BEDROCK_PROVIDER = 'bedrock'
DEFAULT_ANTHROPIC_MODEL = 'claude-opus-4-1-20250805'
DEFAULT_BEDROCK_OPUS_MODEL = 'us.anthropic.claude-opus-4-8'
DEFAULT_BEDROCK_SONNET_MODEL = 'us.anthropic.claude-sonnet-4-6'
DEFAULT_BEDROCK_MODEL_FAMILY = 'opus'


def get_claude_provider() -> str:
    """Return the configured Claude provider."""
    provider = os.environ.get('CLAUDE_PROVIDER', ANTHROPIC_PROVIDER).strip().lower()
    return BEDROCK_PROVIDER if provider == BEDROCK_PROVIDER else ANTHROPIC_PROVIDER


def is_bedrock_provider() -> bool:
    """Return whether AWS Bedrock is the configured Claude provider."""
    return get_claude_provider() == BEDROCK_PROVIDER


def get_default_claude_model() -> str:
    """Return the Claude model for the active provider."""
    configured_model = os.environ.get('CLAUDE_MODEL')
    if configured_model:
        return configured_model

    if is_bedrock_provider():
        return get_default_bedrock_model()

    return DEFAULT_ANTHROPIC_MODEL


def get_default_bedrock_model_family() -> str:
    """Return the configured default Bedrock model family."""
    model_family = os.environ.get(
        'BEDROCK_DEFAULT_MODEL',
        DEFAULT_BEDROCK_MODEL_FAMILY
    ).strip().lower()
    if model_family in ('opus', 'sonnet'):
        return model_family
    return DEFAULT_BEDROCK_MODEL_FAMILY


def get_default_bedrock_model() -> str:
    """Return the configured Bedrock model for the selected default family."""
    if get_default_bedrock_model_family() == 'sonnet':
        return (
            os.environ.get('ANTHROPIC_DEFAULT_SONNET_MODEL')
            or DEFAULT_BEDROCK_SONNET_MODEL
        )

    return (
        os.environ.get('ANTHROPIC_DEFAULT_OPUS_MODEL')
        or DEFAULT_BEDROCK_OPUS_MODEL
    )


def has_bedrock_credentials() -> bool:
    """Return whether the environment has an AWS credential source for Bedrock."""
    if os.environ.get('AWS_ACCESS_KEY_ID') and os.environ.get('AWS_SECRET_ACCESS_KEY'):
        return True

    credential_env_vars = (
        'AWS_PROFILE',
        'AWS_WEB_IDENTITY_TOKEN_FILE',
        'AWS_CONTAINER_CREDENTIALS_RELATIVE_URI',
        'AWS_CONTAINER_CREDENTIALS_FULL_URI',
        'AWS_BEARER_TOKEN_BEDROCK',
    )
    return any(os.environ.get(name) for name in credential_env_vars)


DEFAULT_CLAUDE_MODEL = get_default_claude_model()
DEFAULT_TIMEOUT_SECONDS = 180  # 3 minutes
DEFAULT_MAX_RETRIES = 3
RATE_LIMIT_BACKOFF_MAX = 30  # Maximum backoff time for rate limits

# Token Limits
PROMPT_TOKEN_LIMIT = 16384  # 16k tokens max for claude-opus-4

# Exit Codes
EXIT_SUCCESS = 0
EXIT_GENERAL_ERROR = 1
EXIT_CONFIGURATION_ERROR = 2

# Subprocess Configuration
SUBPROCESS_TIMEOUT = 1200  # 20 minutes for Claude Code execution
