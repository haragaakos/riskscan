# riskscan

LLM-assisted vulnerability and end-of-life triage for dependency lists.

```
riskscan requirements.txt
dpkg -l | riskscan --stdin --ecosystem Debian
```

> Status: work in progress (phase 1).

## How it works

1. Deterministic parsers read `requirements.txt`, `package.json` or `dpkg -l`.
2. The model calls tools (`query_osv`, `get_eol`) to fetch real data.
3. The model submits its result via `submit_report`, validated against a Pydantic schema.
   Vulnerability IDs not returned by a tool are rejected.
4. The CLI renders the report, or raw JSON with `--json`.

Data sources: [OSV.dev](https://osv.dev), [endoflife.date](https://endoflife.date).

## Development

```
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
pytest && ruff check .
```

## Limitations

_To be filled in: cost per run, unsupported ecosystems, known failure modes._
