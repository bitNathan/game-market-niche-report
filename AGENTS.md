# Agents

Collects itch.io game feeds for market and niche reporting.

## Layout
- `gameReport/__main__.py`: fetches each endpoint and appends JSONL
- `gameReport/itch_endpoints.py`: URL lists; `ENDPOINTS` is what runs
- `gameReport/parse_xml.py`: XML to dict
- `config.toml`: defines config and output path
- `scripts/schedule.py`: installs the local cron job, settings in `scripts/cron.toml`
- `.github/workflows/daily-report.yml`: daily run and data commit
- `docs/DESIGN.md`: proposed design and open decisions, not current behavior

## Commands
- Run: `python -m gameReport` (from the repo root; makes live requests and appends data)
- Lint: `flake8`

## Rules
- Required for every change: `flake8` must pass with no errors
- Keep a delay between requests to itch.io and follow its robots.txt
- Don't hand-edit files in `data/`
- No tests yet
