"""Keep the experience figures on the profile README up to date.

Smartwaves is finished (Mar 2022 to Aug 2025). Clyde Ventures counts up every month.
When the current role ends, set CURRENT_END to its last month, for example (2027, 6).
"""
import re
import sys
from datetime import date
from urllib.parse import quote

SMARTWAVES = ((2022, 3), (2025, 8))
CURRENT_START = (2026, 11)
CURRENT_END = None


def months(start, end):
    """Months from start to end, counting both, the way LinkedIn does."""
    return (end[0] - start[0]) * 12 + end[1] - start[1] + 1


def words(n):
    y, m = divmod(n, 12)
    parts = []
    if y:
        parts.append(f"{y} year" + ("s" if y != 1 else ""))
    if m:
        parts.append(f"{m} month" + ("s" if m != 1 else ""))
    return " ".join(parts)


def short(n):
    y, m = divmod(n, 12)
    return " ".join(p for p in (f"{y}y" if y else "", f"{m}m" if m else "") if p)


def swap(text, pattern, new, where):
    text, n = re.subn(pattern, lambda _: new, text)
    if not n:
        sys.exit(f"Could not find the {where}; nothing was changed.")
    return text


def main(today):
    end = CURRENT_END or today
    current = months(CURRENT_START, end)
    total = months(*SMARTWAVES) + current

    readme = open("README.md", encoding="utf-8").read()
    tile = open("assets/s-years.svg", encoding="utf-8").read()
    span = r"(?:\d+ years?)?(?: ?\d+ months?)?"
    tiny = r"(?:\d+y)?(?: ?\d+m)?"

    readme = swap(readme, rf"with \*\*{span}\*\* of experience",
                  f"with **{words(total)}** of experience", "total in the introduction")
    readme = swap(readme, rf'alt="{tiny} Salesforce experience"',
                  f'alt="{short(total)} Salesforce experience"', "experience tile text")
    readme = swap(readme, rf"!\[Nov 2026 – Present: {span}\]",
                  f"![Nov 2026 – Present: {words(current)}]", "current role label")
    readme = swap(readme, r"(?<=badge/Nov%202026%20%E2%80%93%20Present-)[^-]+(?=-)",
                  quote(words(current)), "current role badge")
    tile = swap(tile, rf'aria-label="{tiny} Salesforce experience"',
                f'aria-label="{short(total)} Salesforce experience"', "tile label")
    tile = swap(tile, rf'(?<=font-weight="800">){tiny}(?=</text>)', short(total), "tile number")

    open("README.md", "w", encoding="utf-8").write(readme)
    open("assets/s-years.svg", "w", encoding="utf-8").write(tile)
    print(f"Current role: {words(current)}. Total: {words(total)}.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        y, m = sys.argv[1].split("-")
        main((int(y), int(m)))
    else:
        now = date.today()
        main((now.year, now.month))
