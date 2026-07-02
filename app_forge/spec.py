"""Data structures for an app specification produced by Claude."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class AppSpec:
    name: str
    slug: str
    description: str
    input_label: str
    output_label: str
    task_prompt_template: str  # must contain "{input}"

    @staticmethod
    def from_dict(data: dict) -> "AppSpec":
        template = data["task_prompt_template"]
        if "{input}" not in template:
            template = template.rstrip() + "\n\nUser input: {input}"
        return AppSpec(
            name=data["name"],
            slug=data["slug"],
            description=data["description"],
            input_label=data.get("input_label", "Input"),
            output_label=data.get("output_label", "Result"),
            task_prompt_template=template,
        )
