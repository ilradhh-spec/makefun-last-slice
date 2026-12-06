#!/usr/bin/env python3
"""Last Slice, One Line

An entry for the make.fun competition
"Last Slice, One Line"
(u-adzinsyariif-last-slice-one-line-12be72c5).

Running this program prints one line about the last slice of
pizza. Everyone has performed the ritual: the polite refusals were
never about hunger. The line names the real currency of the moment —
being offered the slice is the prize; eating it is almost an
embarrassment. One clean antithesis, proverb-shaped. Final polish:
"the one it was offered to" tightens the parallel — the slice stays
the subject of both halves, wanted by nobody, offered to everybody.
"""

LINE = (
    "Nobody wants the last slice — everybody just wants to be the "
    "one it was offered to."
)


def the_line() -> str:
    """Return the entry's one line."""
    return LINE


def main() -> None:
    print(the_line())


if __name__ == "__main__":
    main()
