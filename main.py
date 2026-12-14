"""A pocket-sized festival for an otherwise ordinary date.

The idea arrived while watching steam curl off a morning mug: most
days never get a banner or a parade, yet they still hold small
moments worth marking. So this entry invents one.
"""

from pathlib import Path

# The submission itself: a name, a colon, then a doable ritual.
LINE = (
    "First-Sip Festival: lift your cup, thank the quiet minute "
    "before the day gets loud, and take one slow, happy sip."
)

MAX_LEN = 140


def validate(text):
    """Tidy the line and confirm it fits the brief.

    Rules checked here: something must actually be written, the
    whole thing stays within the character ceiling, and a colon
    separates the holiday's name from its celebration.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("nothing written yet")
    if len(cleaned) > MAX_LEN:
        raise ValueError(f"{len(cleaned)} characters; ceiling is {MAX_LEN}")
    if ":" not in cleaned:
        raise ValueError("name the holiday, add a colon, then the ritual")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("keep it to a single line")
    return cleaned


def save(text):
    """Write the line where the grader looks, with a local fallback."""
    for target in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main():
    line = validate(LINE)
    where = save(line)
    print(line)
    print(f"length {len(line)} of {MAX_LEN} max; saved to {where}")


if __name__ == "__main__":
    main()
