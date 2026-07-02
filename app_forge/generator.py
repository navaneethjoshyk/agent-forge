"""Calls Claude to turn a one-line app idea into an AppSpec."""
from __future__ import annotations

import json
import os
import re

from anthropic import Anthropic

from .spec import AppSpec

META_SYSTEM_PROMPT = """You are an expert at designing tiny single-purpose AI web apps: \
one input, one Claude call, one output. Given a one-line app idea, design it.

Respond with ONLY a single JSON object (no markdown fences, no commentary) with this shape:

{
  "name": "Human readable app name",
  "slug": "kebab-case-slug",
  "description": "One sentence description of what the app does.",
  "input_label": "Short label for the input field, e.g. 'Bullet points'",
  "output_label": "Short label for the output field, e.g. 'Haiku'",
  "task_prompt_template": "The exact prompt the backend should send to Claude for each \
request. MUST contain the literal placeholder {input} exactly where the user's input \
should be inserted. Should be self-contained instructions producing only the desired \
output, no preamble."
}

Keep the app scoped to exactly one input -> one Claude call -> one output."""


def _extract_json(text: str) -> dict:
    text = text.strip()
    text = re.sub(r"^```(json)?", "", text).strip()
    text = re.sub(r"```$", "", text).strip()
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError(f"Could not find JSON object in model output:\n{text}")
    return json.loads(text[start : end + 1])


def generate_app_spec(idea: str, model: str = "claude-sonnet-5") -> AppSpec:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Export it before running app-forge."
        )

    client = Anthropic(api_key=api_key)
    response = client.messages.create(
        model=model,
        max_tokens=2048,
        system=META_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"App idea: {idea}"}],
    )

    text = "".join(block.text for block in response.content if block.type == "text")
    data = _extract_json(text)
    return AppSpec.from_dict(data)
