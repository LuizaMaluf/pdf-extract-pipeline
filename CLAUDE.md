# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**pdf-aovivo** is a Python tool for extracting tables from PDFs and loading them into a PostgreSQL database. It uses `camelot-py` with `stream` flavor for table detection, with per-client configuration files.

## Commands

This project uses **Poetry** for dependency management:

```bash
# Install dependencies
poetry install

# Run a script
poetry run python pdf_aovivo/pdf_viz.py
poetry run python pdf_aovivo/start.py

# Run tests
poetry run pytest
```

No linting or formatting tools are configured yet.

## Architecture

```
pdf_aovivo/
├── start.py              # PDFTableExtractor class — main extraction + DB persistence logic
├── pdf_viz.py            # Scratch/exploration script for testing camelot params visually
├── configs/
│   ├── rules/regras.py   # Per-client extraction configs (table_area, columns, flavor, pages)
│   └── tools/postgre.py  # RDSPostgreSQLManager — psycopg2 + SQLAlchemy connection wrapper
└── files/
    ├── pdf/<client>/     # Input PDFs organized by client name (e.g. redrex/, jornada/)
    └── csv/              # Output CSVs written by save_csv()
```

### Key Design Patterns

- **Per-client configs** in `configs/rules/regras.py` are plain dicts with keys: `name`, `table_area`, `columns`, `flavor`, `page`, `strip_text`, `password`. These are passed into `PDFTableExtractor` and forwarded directly to `camelot.read_pdf()`.
- **Camelot `stream` flavor** is used for borderless tables. `table_areas` and `columns` are coordinate strings (e.g. `"65, 558, 500, 298"`) that must be tuned per PDF using `pdf_viz.py` with `camelot.plot(..., kind="contour")`.
- **`RDSPostgreSQLManager`** reads DB credentials from env vars `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`. The `.alchemy()` method returns a SQLAlchemy engine for use with `df.to_sql()`.
- PDF files are stored under `pdf_aovivo/files/pdf/<client_name>/` and accessed via absolute path constructed in `PDFTableExtractor.__init__`.

### Required Environment Variables

```
DB_NAME
DB_USER
DB_PASSWORD
DB_HOST
```

`DB_PORT` defaults to `5432`.
