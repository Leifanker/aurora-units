"""Domain models for categories and unit metadata."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class UnitDefinition:
    """Describe a single unit within a category."""

    name: str
    symbol: str
    pint_unit: str
    description: str = ""


@dataclass
class CategoryDefinition:
    """Describe a conversion category with its units and UX metadata."""

    key: str
    label: str
    description: str
    units: List[UnitDefinition] = field(default_factory=list)


CategoryMap = Dict[str, CategoryDefinition]
