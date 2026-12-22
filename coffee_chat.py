"""Coffee chat matcher: finds out which fellow you're getting coffee with.

Run it with:  python3 coffee_chat.py
"""

import os
import random
import sys
from pathlib import Path

# Add yourself at the END of this list. Keep the same format as the other lines,
# including the comma at the end.
FELLOWS = [
    {"name": "Ada Lovelace", "fun_fact": "wrote the first computer program"},
    {"name": "Grace Hopper", "fun_fact": "kept a clock that ran backwards"},
]


def load_env():
    """Read KEY=value lines from .env into environment variables.

    Real projects usually use the python-dotenv package for this.
    """
    env_file = Path(__file__).parent / ".env"
    if not env_file.exists():
        sys.exit("No .env file found. Create one with: cp .env.example .env")

    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip().strip("\"'")


def make_groups(fellows, secret):
    """Shuffle everyone into pairs. The same secret always gives the same pairs."""
    shuffled = sorted(fellows, key=lambda fellow: fellow["name"])
    random.Random(secret).shuffle(shuffled)

    groups = [shuffled[i:i + 2] for i in range(0, len(shuffled), 2)]
    # With an odd number of people, the last person joins another pair.
    if len(groups) > 1 and len(groups[-1]) == 1:
        leftover = groups.pop()
        groups[-1] += leftover
    return groups


def main():
    load_env()
    my_name = os.environ.get("MY_NAME", "")
    secret = os.environ.get("TEAM_SECRET", "")

    if secret in ("", "ask-your-instructor"):
        sys.exit("TEAM_SECRET isn't set. Ask your instructor, then add it to .env")
    if my_name not in [fellow["name"] for fellow in FELLOWS]:
        sys.exit(f"'{my_name}' isn't in FELLOWS. Does MY_NAME in .env match the list?")

    print(f"Hi {my_name}! There are {len(FELLOWS)} fellows on the list.")
    for group in make_groups(FELLOWS, secret):
        if my_name in [fellow["name"] for fellow in group]:
            for fellow in group:
                if fellow["name"] != my_name:
                    print(f"You're getting coffee with {fellow['name']}, "
                          f"who {fellow['fun_fact']}.")


if __name__ == "__main__":
    main()
