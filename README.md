# Aurora Unit Converter

A modern PySide6 desktop application for engineering-focused unit conversions with a premium, dark-themed interface.

## Features

- Sidebar-driven navigation across all requested engineering categories (area, pressure, flow, power, heat transfer, etc.) på norsk.
- Smart conversion engine powered by [`pint`](https://pint.readthedocs.io/) with custom definitions ready for HVAC/process work.
- Conversion history with timestamps, readable unit labels, and instant clearing.
- Settings dialog med persistert standardkategori, mørk/lys-plassholdere og favorittliste.
- Favorittmerking direkte i konverteringspanelet – stjerneknappen synker med sidepanelet og innstillinger.
- Full norsk Bokmål-lokalisering og Aurora-logo i sidepanelet for et mer helhetlig uttrykk.
- Thoughtful UI styling inspired by Tailwind's Midnight palette, with result highlight animations and rounded inputs.

## Category Coverage

Area · Pressure · Differential Pressure · Linear Pressure Drop · Flow · Velocity · Temperature · Temperature Difference · Power (thermal & mechanical) · Length · Diameter · Roughness · Thickness · Density · Kinematic Viscosity · Dynamic Viscosity · Specific Heat Capacity · Thermal Conductivity · Heat Transfer Coefficient · Force · Torque · Time · Valve Coefficient · Mass · Water Hardness · Energy · Sound Pressure Level.

## Getting Started

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python main.py
```

## Project Structure

```
core/           # Conversion logic, models, history, settings
resources/      # Icons and other static assets
ui/             # Qt widgets, styles, dialogs, main window
main.py         # Application entry point
```

## Architecture Notes

- `core/catalog.py`: declarative category + unit definitions, easy to extend.
- `core/conversion_engine.py`: Pint-backed conversion API with a single `convert()` entrypoint.
- `core/history.py`: bounded in-memory history log powering the UI table.
- `core/settings.py`: JSON persistence (stored under `%USERPROFILE%\\.aurora_unit_converter`).
- `ui/`: PySide6 widgets including the sidebar, conversion panel, history panel, settings dialog, and shared styles.

## Usage Tips

- Press **Enter** in the value field or click **Convert** to run a conversion; use **Swap** to flip units.
- The sidebar and top combo stay in sync, so you can navigate however you prefer.
- The history panel keeps the most recent ~100 conversions; hitting **Clear** also resets the backing log.
- Klikk på stjerneknappen ved siden av kategorien for å legge den til/fjerne den fra favoritter; favoritter legger seg øverst i sidepanelet.
- Open **Program → Innstillinger** to choose the default category, endre favoritter eller teste den kommende temavelgeren.
