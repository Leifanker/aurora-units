"""Static catalog of categories and units."""
from __future__ import annotations

from typing import List

from .models import CategoryDefinition, UnitDefinition


def default_categories() -> List[CategoryDefinition]:
    return [
        CategoryDefinition(
            key="area",
            label="Areal",
            description="Overflateareal for kanaler, plater og varmevekslere.",
            units=[
                UnitDefinition("Kvadratmeter", "m²", "meter**2"),
                UnitDefinition("Kvadratcentimeter", "cm²", "centimeter**2"),
                UnitDefinition("Kvadratmillimeter", "mm²", "millimeter**2"),
                UnitDefinition("Kvadratfot", "ft²", "foot**2"),
                UnitDefinition("Kvadrattomme", "in²", "inch**2"),
            ],
        ),
        CategoryDefinition(
            key="pressure",
            label="Trykk",
            description="Absolutt og relativt trykk med vanlige prosessenheter.",
            units=[
                UnitDefinition("Bar", "bar", "bar"),
                UnitDefinition("Kilopascal", "kPa", "kilopascal"),
                UnitDefinition("Pascal", "Pa", "pascal"),
                UnitDefinition("Millibar", "mbar", "millibar"),
                UnitDefinition("Meter vannsøyle", "mVs", "meter_H2O"),
                UnitDefinition("Millimeter vannsøyle", "mmVs", "millimeter_H2O"),
                UnitDefinition("Teknisk atmosfære", "at", "technical_atmosphere"),
                UnitDefinition("Fot vannsøyle", "ftVs", "foot_H2O"),
                UnitDefinition("Tommer vannsøyle", "inVs", "inch_H2O"),
                UnitDefinition("Pund per kvadrattomme", "psi", "psi"),
                UnitDefinition("kgf per cm²", "kgf/cm²", "kilogram_force / centimeter**2"),
            ],
        ),
        CategoryDefinition(
            key="differential_pressure",
            label="Differansetrykk",
            description="Lavt trykkfall over filtre, ventiler og måleplater.",
            units=[
                UnitDefinition("Kilopascal", "kPa", "kilopascal"),
                UnitDefinition("Pascal", "Pa", "pascal"),
                UnitDefinition("Bar", "bar", "bar"),
                UnitDefinition("Millibar", "mbar", "millibar"),
                UnitDefinition("Meter vannsøyle", "mVs", "meter_H2O"),
                UnitDefinition("Millimeter vannsøyle", "mmVs", "millimeter_H2O"),
                UnitDefinition("Atmosfære", "atm", "atm"),
                UnitDefinition("Fot vannsøyle", "ftVs", "foot_H2O"),
                UnitDefinition("Tommer vannsøyle", "inVs", "inch_H2O"),
                UnitDefinition("Pund per kvadrattomme", "psi", "psi"),
                UnitDefinition("kgf per cm²", "kgf/cm²", "kilogram_force / centimeter**2"),
            ],
        ),
        CategoryDefinition(
            key="linear_pressure_drop",
            label="Lineært trykkfall",
            description="Trykkfall per lengdeenhet for rør og kanaler.",
            units=[
                UnitDefinition("Pa per meter", "Pa/m", "pascal / meter"),
                UnitDefinition("dPa per meter", "dPa/m", "decipascal / meter"),
                UnitDefinition("mmVs per meter", "mmVs/m", "millimeter_H2O / meter"),
                UnitDefinition("ftVs per 100 ft", "ftVs/100ft", "foot_H2O / (100 * foot)"),
                UnitDefinition("psi per 100 ft", "psi/100ft", "psi / (100 * foot)"),
            ],
        ),
        CategoryDefinition(
            key="flow",
            label="Volumstrøm",
            description="Typiske strømningsenheter for væske og luft.",
            units=[
                UnitDefinition("Liter per time", "L/h", "liter / hour"),
                UnitDefinition("Kubikkmeter per sekund", "m³/s", "meter**3 / second"),
                UnitDefinition("Kubikkmeter per time", "m³/h", "meter**3 / hour"),
                UnitDefinition("Liter per sekund", "L/s", "liter / second"),
                UnitDefinition("Liter per minutt", "L/min", "liter / minute"),
                UnitDefinition("US gallon per minutt", "USGPM", "gallon_us / minute"),
                UnitDefinition("US gallon per time", "USGPH", "gallon_us / hour"),
                UnitDefinition("UK gallon per minutt", "UKGPM", "gallon_imperial / minute"),
                UnitDefinition("Kubikkfot per minutt", "CFM", "cubic_foot / minute"),
            ],
        ),
        CategoryDefinition(
            key="velocity",
            label="Hastighet",
            description="Strømningshastighet i kanaler og rør.",
            units=[
                UnitDefinition("Meter per sekund", "m/s", "meter / second"),
                UnitDefinition("Fot per sekund", "ft/s", "foot / second"),
                UnitDefinition("Kilometer per time", "km/h", "kilometer / hour"),
            ],
        ),
        CategoryDefinition(
            key="temperature",
            label="Temperatur",
            description="Absolutte temperaturskalaer med nullpunktskorrigering.",
            units=[
                UnitDefinition("Celsius", "°C", "degC"),
                UnitDefinition("Fahrenheit", "°F", "degF"),
                UnitDefinition("Kelvin", "K", "kelvin"),
            ],
        ),
        CategoryDefinition(
            key="temperature_difference",
            label="Temperaturdifferanse",
            description="Delta T-verdier for varmeoverføring.",
            units=[
                UnitDefinition("Kelvin", "K", "kelvin"),
                UnitDefinition("Delta Celsius", "Δ°C", "delta_degC"),
                UnitDefinition("Delta Fahrenheit", "Δ°F", "delta_degF"),
            ],
        ),
        CategoryDefinition(
            key="power_1",
            label="Effekt (termisk/prosess)",
            description="Varmeeffekt for kjeler, kjølemaskiner og prosess.",
            units=[
                UnitDefinition("Watt", "W", "watt"),
                UnitDefinition("Kilowatt", "kW", "kilowatt"),
                UnitDefinition("Kalori per time", "cal/h", "calorie / hour"),
                UnitDefinition("Kilokalori per time", "kcal/h", "kilocalorie / hour"),
                UnitDefinition("BTU per time", "BTU/h", "BTU_IT / hour"),
                UnitDefinition("kBTU per time", "kBTU/h", "kilo * BTU_IT / hour"),
                UnitDefinition("Hestekrefter", "HP", "horsepower"),
                UnitDefinition("Ton kjøling", "ton", "ton_of_refrigeration"),
            ],
        ),
        CategoryDefinition(
            key="power_2",
            label="Effekt (elektrisk/mekanisk)",
            description="Generelle effektstørrelser for motorer og utstyr.",
            units=[
                UnitDefinition("Watt", "W", "watt"),
                UnitDefinition("Kilowatt", "kW", "kilowatt"),
                UnitDefinition("Milliwatt", "mW", "milliwatt"),
            ],
        ),
        CategoryDefinition(
            key="length",
            label="Lengde",
            description="Vanlige lengde-enheter i konstruksjon og prosessteknikk.",
            units=[
                UnitDefinition("Meter", "m", "meter"),
                UnitDefinition("Centimeter", "cm", "centimeter"),
                UnitDefinition("Millimeter", "mm", "millimeter"),
                UnitDefinition("Mikrometer", "µm", "micrometer"),
                UnitDefinition("Fot", "ft", "foot"),
                UnitDefinition("Tomme", "in", "inch"),
                UnitDefinition("Mil (tusendels tomme)", "mil", "mil"),
            ],
        ),
        CategoryDefinition(
            key="diameter",
            label="Diameter",
            description="Typiske dimensjoner for rør og kanaler.",
            units=[
                UnitDefinition("Millimeter", "mm", "millimeter"),
                UnitDefinition("Centimeter", "cm", "centimeter"),
                UnitDefinition("Tomme", "in", "inch"),
            ],
        ),
        CategoryDefinition(
            key="roughness",
            label="Ruhet",
            description="Overflateruhet brukt i friksjonsberegninger.",
            units=[
                UnitDefinition("Millimeter", "mm", "millimeter"),
                UnitDefinition("Mikrometer", "µm", "micrometer"),
                UnitDefinition("Fot", "ft", "foot"),
            ],
        ),
        CategoryDefinition(
            key="thickness",
            label="Tykkelse",
            description="Godstykkelse eller isolasjon.",
            units=[
                UnitDefinition("Millimeter", "mm", "millimeter"),
                UnitDefinition("Tomme", "in", "inch"),
            ],
        ),
        CategoryDefinition(
            key="density",
            label="Tetthet",
            description="Massetetthet for væsker og faste materialer.",
            units=[
                UnitDefinition("kg per m³", "kg/m³", "kilogram / meter**3"),
                UnitDefinition("lb per ft³", "lb/ft³", "pound / foot**3"),
                UnitDefinition("g per cm³", "g/cm³", "gram / centimeter**3"),
            ],
        ),
        CategoryDefinition(
            key="kinematic_viscosity",
            label="Kinematisk viskositet",
            description="ν for strømningsberegninger.",
            units=[
                UnitDefinition("m²/s", "m²/s", "meter**2 / second"),
                UnitDefinition("Centistoke", "cSt", "centistokes"),
            ],
        ),
        CategoryDefinition(
            key="dynamic_viscosity",
            label="Dynamisk viskositet",
            description="μ for væsker.",
            units=[
                UnitDefinition("Pascal-sekund", "Pa·s", "pascal * second"),
                UnitDefinition("Centipoise", "cP", "centipoise"),
                UnitDefinition("lbf·s per in²", "lbf·s/in²", "pound_force * second / inch**2"),
            ],
        ),
        CategoryDefinition(
            key="specific_heat_capacity",
            label="Spesifikk varmekapasitet",
            description="Varmeopptak per massenhet.",
            units=[
                UnitDefinition("kJ/kg·K", "kJ/kg·K", "kilojoule / kilogram / kelvin"),
                UnitDefinition("BTU/lb·°F", "BTU/lb·°F", "BTU_IT / pound / delta_degF"),
            ],
        ),
        CategoryDefinition(
            key="thermal_conductivity",
            label="Termisk ledningsevne",
            description="Materialenes λ-verdi.",
            units=[
                UnitDefinition("W/m·K", "W/m·K", "watt / meter / kelvin"),
                UnitDefinition("BTU/h·ft·°F", "BTU/h·ft·°F", "BTU_IT / hour / foot / delta_degF"),
            ],
        ),
        CategoryDefinition(
            key="heat_transfer_coefficient",
            label="Varmeovergangskoeffisient",
            description="U-verdier for konstruksjoner.",
            units=[
                UnitDefinition("W/m²·K", "W/m²·K", "watt / meter**2 / kelvin"),
                UnitDefinition("BTU/h·ft²·°F", "BTU/h·ft²·°F", "BTU_IT / hour / foot**2 / delta_degF"),
            ],
        ),
        CategoryDefinition(
            key="force",
            label="Kraft",
            description="Lineære krefter.",
            units=[
                UnitDefinition("Newton", "N", "newton"),
                UnitDefinition("Kilonewton", "kN", "kilonewton"),
                UnitDefinition("Pundkraft", "lbf", "pound_force"),
            ],
        ),
        CategoryDefinition(
            key="torque",
            label="Moment",
            description="Moment på aksler og bolter.",
            units=[
                UnitDefinition("Newton-meter", "N·m", "newton * meter"),
                UnitDefinition("Foot-pound", "ft·lbf", "foot * pound_force"),
            ],
        ),
        CategoryDefinition(
            key="time",
            label="Tid",
            description="Tidsintervaller.",
            units=[
                UnitDefinition("Sekund", "s", "second"),
                UnitDefinition("Minutt", "min", "minute"),
                UnitDefinition("Time", "h", "hour"),
                UnitDefinition("Dag", "d", "day"),
            ],
        ),
        CategoryDefinition(
            key="valve_coefficient",
            label="Ventil-koeffisient",
            description="Sammenhenger mellom Cv og Kv.",
            units=[
                UnitDefinition("Cv", "Cv", "cubic_foot / minute / psi**0.5"),
                UnitDefinition("Kv", "Kv", "cubic_meter / hour / bar**0.5"),
            ],
        ),
        CategoryDefinition(
            key="mass",
            label="Masse",
            description="Masseenheter.",
            units=[
                UnitDefinition("Kilogram", "kg", "kilogram"),
                UnitDefinition("Gram", "g", "gram"),
                UnitDefinition("Pund", "lb", "pound"),
                UnitDefinition("Unse", "oz", "ounce"),
                UnitDefinition("Tonn", "t", "ton"),
            ],
        ),
        CategoryDefinition(
            key="water_hardness",
            label="Vannhardhet",
            description="Omregning mellom ulike hardhetsangivelser.",
            units=[
                UnitDefinition("ppm (mg/L)", "ppm", "milligram / liter"),
                UnitDefinition("Grains per gallon", "gpg", "grain / gallon_us"),
                UnitDefinition("mmol/L", "mmol/L", "millimole / liter"),
            ],
        ),
        CategoryDefinition(
            key="energy",
            label="Energi",
            description="Arbeid eller varmeinnhold.",
            units=[
                UnitDefinition("Joule", "J", "joule"),
                UnitDefinition("Kilojoule", "kJ", "kilojoule"),
                UnitDefinition("Kilowattime", "kWh", "kilowatt * hour"),
                UnitDefinition("BTU", "BTU", "BTU_IT"),
            ],
        ),
        CategoryDefinition(
            key="sound_pressure_level",
            label="Lydtrykknivå",
            description="Logaritmiske lydnivåer.",
            units=[
                UnitDefinition("Desibel", "dB", "decibel"),
                UnitDefinition("Bel", "B", "bel"),
            ],
        ),
    ]
