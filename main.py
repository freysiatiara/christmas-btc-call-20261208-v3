"""Christmas Day Bitcoin Call v3 - make.fun program/v1 entrypoint.

Writes one short Bitcoin outlook (1-800 UTF-8 chars) to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.
"""

import os

# Entry contract: the forecast must state one point call, one range and one
# confidence figure, so a truncated or mistyped ENTRY fails loudly instead
# of silently submitting an incomplete call.
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 800
REQUIRED_CALL = "Christmas Day 2026: $43,000"
REQUIRED_RANGE = "range $38,000-$50,000"
REQUIRED_CONFIDENCE = "64% confidence"

ENTRY = (
    "The bounce is the tell. Bitcoin crashed to $40,875 on 5 Dec, its lowest "
    "since January 2024, on the AI-encryption scare, then snapped back 18% to "
    "about $47,850 on 8 Dec with no institutional buying: spot ETFs lost "
    "$767.5m on 7 Dec alone, 16,468 BTC, BlackRock's IBIT shedding 11,179 BTC, "
    "after a record $1.8bn weekly outflow, $1.54bn of it IBIT. The price sits "
    "almost exactly on the long-term-holder cost basis of about $47,800, so "
    "rallies toward $50,000 meet holders selling to exit near cost. A rally "
    "with no flows is short-covering, not a reversal. The Fed meets 8-9 Dec "
    "with a 25bp hike priced near 95%. Christmas Day 2026: $43,000, range "
    "$38,000-$50,000, 64% confidence. Wrong if the Fed holds on 9 Dec or ETF "
    "inflows exceed $300m on two straight days."
)


def _check_length(text):
    """Guard the entry size window before any content inspection runs."""
    size = len(text)
    if size < MIN_ENTRY_LEN or size > MAX_ENTRY_LEN:
        raise ValueError(
            "entry length %d outside allowed window %d-%d"
            % (size, MIN_ENTRY_LEN, MAX_ENTRY_LEN)
        )
    if text.strip() == "":
        raise ValueError("entry carries no visible characters at all")


def _check_required(text):
    """Confirm the point call, the range and the confidence figure exist."""
    wanted = (REQUIRED_CALL, REQUIRED_RANGE, REQUIRED_CONFIDENCE)
    for fragment in wanted:
        if fragment not in text:
            raise ValueError("entry omits a mandated fragment: %r" % fragment)


def validate_entry(text):
    """Run every contract guard in order; raise on the first failure found."""
    _check_length(text)
    _check_required(text)


def write_entry(text, out_path):
    """Persist the validated forecast bytes to the requested output path."""
    # Resolve the destination folder first so a nested path never fails here.
    # Encode once here so the byte length, not the character count, is guarded.
    payload = text.encode("utf-8")
    if len(payload) == 0:
        raise ValueError("encoded entry payload is empty; refusing to write")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    try:
        handle = open(out_path, "wb")
    except OSError as exc:
        raise OSError("cannot open entry output %r: %s" % (out_path, exc)) from exc
    with handle:
        handle.write(payload)
    os.chmod(out_path, 0o644)


def main():
    forecast = ENTRY
    validate_entry(forecast)
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_entry(forecast, destination)


if __name__ == "__main__":
    main()
