#!/usr/bin/env python
"""Interactive runner for the solo trip planner.

`crewai run` does not prompt for a crew's {placeholder} inputs, so this script
asks for them, then kicks off the crew.

Usage:  uv run run.py
"""

from pathlib import Path

from crewai.project.crew_loader import load_crew

CREW_FILE = Path(__file__).parent / "crew.jsonc"

# (key, prompt, default) — default is used if you just press Enter.
QUESTIONS = [
    ("destination", "Where to?", None),
    ("days", "How many days?", "3"),
    ("interests", "Your interests (e.g. beaches, food, history)", None),
    ("budget", "Budget style (budget / mid-range / splurge)", "budget"),
    ("travel_month", "Travel month", None),
    ("transport", "Transport (rental-bike / rental-car / own-car / public-transport)", "public-transport"),
]


def ask(prompt: str, default: str | None) -> str:
    label = f"{prompt} [{default}]: " if default else f"{prompt}: "
    while True:
        answer = input(label).strip()
        if answer:
            return answer
        if default is not None:
            return default
        print("  This one is required.")


def main() -> None:
    print("\n🧳  Solo Trip Planner\n")
    inputs = {key: ask(prompt, default) for key, prompt, default in QUESTIONS}

    crew, default_inputs = load_crew(CREW_FILE)
    result = crew.kickoff(inputs={**default_inputs, **inputs})

    # With "stream": true the crew returns a lazy stream — iterating runs it
    # and prints tokens live. Without streaming, kickoff already ran.
    if hasattr(result, "get_full_text"):
        for chunk in result:
            print(chunk, end="", flush=True)

    print("\n\n✅  Done. Itinerary saved to report.md\n")


if __name__ == "__main__":
    main()
