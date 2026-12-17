# Intelligent OCR for Administrative Documents

Extraction of handwritten reference numbers and stamped dates from scanned administrative documents.

## Project status
Initial scaffold — Sprint 0.

## Scope
- Import PDF and image documents
- Preprocess scanned pages
- Detect handwritten reference-number and stamp regions
- Recognize handwritten references and stamped dates
- Validate, review, store, search and export extracted metadata

## Repository structure
See `src/`, `tests/`, `docs/`, `configs/` and `scripts/`.

## Quick start (Ubuntu 24.04 / WSL)

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
python3 --version  # Python 3.11 or 3.12
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -e ".[dev,api]"
cp .env.example .env
pytest
```

For the initial phase, install only the core and development dependencies.
OCR / deep-learning dependencies will be added after the baseline benchmark, to avoid unnecessary GPU/CUDA and package-version conflicts.

## Run the API (health endpoint)
```bash
uvicorn app.main:app --reload
```

## Data policy
Do not commit administrative documents, scans, personal data, model weights, secrets, or local databases.
Keep real documents in an access-controlled location and use anonymized samples for development where permitted.

## Development workflow
- `main`: stable version
- `develop`: integration branch (create when needed)
- `feature/<short-description>`: feature work
- Conventional Commits: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`

## License
To be decided before publishing the repository.
