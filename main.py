"""One Line You Say to Your Alarm Clock entry.

The brief asks for one plain-text line, 1-160 characters: what you
mutter at your alarm clock when it rings and you absolutely do not
want to get up. No explanation, no code block.

Draft thinking, kept here so the choice is auditable:
- First draft promised tomorrow-me would wake at six, run, and
  own matching socks. It read a bit too awake and list-like: a
  half-asleep person does not pitch self-improvement, they haggle
  with the clock itself, right now, in the dark.
- Revision: open mid-mumble ("Mmm, deal:") so it sounds bargained
  through a pillow, then offer the clock things a clock would
  actually want -- fresh batteries, a public reputation for being
  accurate -- which is funnier than promising it a better human.
- End by retracting the usual threat ("stop threatening you with
  the wall") so the bribe escalates from gift to flattery to a
  peace treaty, all in one breath, for nine specific minutes.
- Keep it under 160 characters and free of hashtags or URLs so it
  reads like something actually mumbled into a pillow.

The program writes the single line to /output/entry.txt and prints
it, creating the output directory when it does not exist yet.
"""

from pathlib import Path

LINE = (
    "Mmm, deal: nine more minutes and I'll give you fresh batteries, "
    "call you accurate in public, and stop threatening you with the wall."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
