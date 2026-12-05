"""Offline request policy; optional explicit Bedrock adapter."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    models: frozenset[str]
    guardrail_id: str
    guardrail_version: str
    max_tokens: int = 512

def request(config, model, prompt, tokens):
    if model not in config.models or not 1 <= tokens <= config.max_tokens:
        raise ValueError("model or token budget denied")
    if not config.guardrail_id or not config.guardrail_version or not prompt.strip():
        raise ValueError("missing required configuration or prompt")
    return {"modelId": model, "messages": [{"role": "user", "content": [{"text": prompt}]}],
            "inferenceConfig": {"maxTokens": tokens},
            "guardrailConfig": {"guardrailIdentifier": config.guardrail_id, "guardrailVersion": config.guardrail_version}}

def invoke(client, config, model, prompt, tokens):
    return client.converse(**request(config, model, prompt, tokens))
