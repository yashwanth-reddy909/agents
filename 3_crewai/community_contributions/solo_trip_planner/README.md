# solo-trip-planner

A simple 2-agent solo-trip planner using crewAI (JSON-first config).

- **Researcher & Safety Scout** — sights, transport logistics, weather, budget, solo-safety (web-grounded via Tavily).
- **Itinerary Planner** — turns the research into a paced, day-by-day plan.

## Setup

Set in `.env`: `OPENAI_API_KEY`, `TAVILY_API_KEY`, `MODEL=openai/gpt-4o` or any other model.

## Running

```bash
uv run run.py
```

Prompts for inputs: `destination`, `days`, `interests`, `budget`, `travel_month`,
`transport` (`rental-bike | rental-car | own-car | public-transport`), then writes the
itinerary to `report.md`.

> Use `run.py`, not `crewai run` — this crewAI version does not prompt for a crew's
> inputs, so the script collects them and kicks off the crew.

> Moved the project folder? The `.venv` breaks (venvs hardcode absolute paths).
> Rebuild it: `rm -rf .venv && uv sync`.

## Project Structure

- `agents/` - Agent definitions (JSONC)
- `crew.jsonc` - Crew definition with tasks and configuration
- `tools/` - Custom tools (Python)
- `knowledge/` - Knowledge files for agents

> **Note:** `custom:<name>` tool references execute `tools/<name>.py` as local
> Python code when the crew loads. Only run crew projects from sources you
> trust.
