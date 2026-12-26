"""One Line You Say to Your Alarm Clock entry.

The brief asks for one plain-text line, 1-160 characters: what you
mutter at your alarm clock when it rings and you absolutely do not
want to get up. No explanation, no code block.

Draft thinking, kept here so the choice is auditable:
- The funniest alarm-clock lines are negotiations, not complaints:
  the sleeper treats the clock like a person who can be bribed.
- Specific beats generic. "Five more minutes" is what everyone
  writes; a concrete promise nobody keeps is more recognizable.
- The bargain should escalate in one breath: snooze now, and in
  exchange a wildly unrealistic future version of yourself appears.
- Ending on the clock's imagined silence keeps it one muttered
  line instead of a two-person dialogue.
- Keep it under 160 characters and free of hashtags or URLs so it
  reads like something actually mumbled into a pillow.

The program writes the single line to /output/entry.txt and prints
it, creating the output directory when it does not exist yet.
"""

from pathlib import Path

LINE = (
    "Snooze me twice and I swear tomorrow-me wakes up at six, "
    "goes for a run, and becomes a person who owns matching socks."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
