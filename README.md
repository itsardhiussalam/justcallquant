
# JustCallQuant

Quantitative research and market data engineering toolkit.

JustCallQuant is a Python-based research engine designed to collect,
validate, process, and analyze financial market data.

## Current Scope

- Asset universe: US stocks
- Trading approach: Swing and position
- Primary data granularity: Daily OHLCV
- Initial data source: Free data providers
- Initial storage formats: CSV and Parquet

## Core Capabilities

- Market data acquisition
- Data validation and cleaning
- Data transformation
- Technical and statistical analysis
- Quantitative research
- Backtesting and machine learning experiments

## Technology Stack

- Python 3.13
- uv
- Pandas and NumPy (planned)
- PyArrow (planned)
- pytest

## Project Structure

- `src/`: Main Python package
- `tests/`: Automated tests
- `docs/`: Technical and research documentation
- `data/`: Local datasets

## Development Setup

```powershell
uv sync --dev
uv run python --version
uv run pytest
```

## Project Status

Currently in the foundation and data engineering preparation phase.
