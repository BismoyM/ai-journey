"""Minimal visual interface for future Tutor Engine versions."""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class VisualRequest:
    concept_id: str
    output_path: str
    description: str


class VisualProvider(Protocol):
    def create(self, request: VisualRequest) -> str:
        """Create a visual and return its path."""
