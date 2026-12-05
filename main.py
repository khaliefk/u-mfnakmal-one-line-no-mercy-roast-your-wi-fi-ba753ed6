"""One Line, No Mercy: Roast Your Wi-Fi.

Writes one roast line (at most 180 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is not available.
Standard library only, fully deterministic.
"""

from pathlib import Path

# Candidate lines, each scored against the judge brief before picking:
# roast the Wi-Fi's betrayal, land a precise burn, find a surprise,
# stay sharp in one breath, and leave a line worth repeating.
CANDIDATES = [
    "My Wi-Fi has full bars and the speed of a January gym membership: paid for, proudly displayed, and somehow never doing any work.",
    "My Wi-Fi only works in one corner of the flat, so my router is less a network than a houseplant with blinking lights and abandonment issues.",
    "I restart my router so often it should pay rent: it lives here, does nothing, and only behaves when threatened with unplugging.",
    "My router has two modes: full bars with no internet, and no bars the moment my boss joins the call.",
    "My Wi-Fi is so slow the buffering wheel has watched my family grow up.",
    "My Wi-Fi buffers at 144p, drops Zoom at 'you are on mute', and calls that full bars: less a connection than a hostage negotiator.",
    "Full bars, buffering at 144p, dead at 'can you hear me?' My router gaslights me on a monthly plan.",
]

FINAL = "Full bars, buffering at 144p, dead at 'can you hear me?' My router gaslights me on a monthly plan."


def check(line):
    assert line.strip(), "line must not be blank"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert 1 <= len(line) <= 180, "line must be 1 to 180 characters"


def main():
    for candidate in CANDIDATES:
        check(candidate)
    check(FINAL)

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(FINAL, encoding="utf-8")
    except OSError:
        out = Path("entry.txt")
        out.write_text(FINAL, encoding="utf-8")
    print(f"wrote {len(FINAL)} chars to {out}: {FINAL}")


if __name__ == "__main__":
    main()
