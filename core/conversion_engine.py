"""Conversion engine powered by Pint."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable

from pint import UnitRegistry
from pint.errors import DimensionalityError, DefinitionSyntaxError

from .models import CategoryDefinition, CategoryMap


@dataclass
class ConversionResult:
    """Represent a successful conversion."""

    value: float
    magnitude: float
    units: str


class ConversionEngine:
    """Encapsulate unit conversions per category using Pint."""

    def __init__(self, categories: Iterable[CategoryDefinition]):
        self._ureg = UnitRegistry(autoconvert_offset_to_baseunit=True)
        self._categories: CategoryMap = {c.key: c for c in categories}
        self._load_custom_units()

    def _load_custom_units(self) -> None:
        """Register any custom engineering units not in the default registry."""
        definitions = [
            "meter_H2O = 9806.65 * pascal = mH2O",
            "millimeter_H2O = 9.80665 * pascal = mmH2O",
            "foot_H2O = 2989.06692 * pascal = ftH2O",
        ]
        for definition in definitions:
            try:
                self._ureg.define(definition)
            except (DefinitionSyntaxError, ValueError):
                continue

    @property
    def categories(self) -> CategoryMap:
        return self._categories

    def convert(self, category_key: str, from_unit: str, to_unit: str, value: float) -> ConversionResult:
        if category_key not in self._categories:
            raise KeyError(f"Unknown category: {category_key}")

        try:
            quantity = value * self._ureg(from_unit)
            target = quantity.to(to_unit)
        except DimensionalityError as exc:
            raise ValueError("Incompatible units") from exc

        return ConversionResult(value=value, magnitude=target.magnitude, units=str(target.units))

    def describe_formula(self, from_unit: str, to_unit: str) -> tuple[float, float]:
        """Return (scale, offset) for affine conversion: result = scale * value + offset."""

        try:
            zero_conv = (0 * self._ureg(from_unit)).to(to_unit).magnitude
            one_conv = (1 * self._ureg(from_unit)).to(to_unit).magnitude
        except DimensionalityError as exc:
            raise ValueError("Incompatible units") from exc

        scale = one_conv - zero_conv
        offset = zero_conv
        return scale, offset
