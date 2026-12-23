from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(slots=True)
class Paper:
    """A paper record normalised across literature sources."""

    source: str
    source_id: str
    title: str
    authors: list[str]
    year: int | None = None
    abstract: str = ""
    url: str = ""
    doi: str | None = None
    venue: str | None = None
    citations: int | None = None
    categories: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
