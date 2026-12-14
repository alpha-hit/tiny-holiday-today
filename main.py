#!/usr/bin/env python3
"""Name a Tiny Holiday for Today: one invented holiday in 140 chars.

Brief: a name plus a one-line way to celebrate it, all inside 140
characters. Charm and originality weigh most, then a memorable name,
a celebration you could actually do today, and no filler.

Three original candidates drafted in-session:
1. CHOSEN: "Pocket-Lint Census Day: empty one coat pocket, name its
   three oldest residents, and parade the stray button round the
   table." A census of pocket lint is a fresh, visual ritual; naming
   residents and parading a button is doable today in two minutes,
   warm without sentimentality, and every word earns its place.
2. REJECTED: "Borrowed-Pen Return Day: reunite one stolen pen with
   its owner, no questions asked, and leave a second pen as
   interest." Cute, but it needs a known owner nearby today, so the
   celebration is less reliably doable than emptying your own pocket.
3. REJECTED: "Unopened-Mail Amnesty Day: open the oldest envelope,
   forgive whatever is inside, and toast it with the good jam."
   Warm, yet unopened mail can be a bill, which dims the charm, and
   amnesty-day phrasing is a well-worn shape in this field.

Stdlib only, deterministic: no clock, network, or randomness. The
same file always writes the same entry to entry.txt.
"""

import hashlib
import os

MAX_CHARS = 140
PINNED_CHARS = 124
PINNED_BYTES = 125  # entry plus its trailing newline
PINNED_SHA256 = (
    "1cc9a88a3f02fffb16742b2696dc1a3f4bfa124d91871fb94bbe3ab8dffdc326"
)

HOLIDAY_NAME = "Pocket-Lint Census Day"
CELEBRATION = (
    "empty one coat pocket, name its three oldest residents, "
    "and parade the stray button round the table"
)


def build_entry():
    """Assemble name plus celebration as one line."""
    return HOLIDAY_NAME + ": " + CELEBRATION + "."


def check_entry(entry):
    """Verify the entry against the brief before writing it."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit"
            % (len(entry), MAX_CHARS)
        )
    name, sep, rest = entry.partition(": ")
    if not sep or not name.endswith("Day"):
        raise ValueError("entry must open with a holiday name and colon")
    if not rest.endswith(".") or rest.count(".") != 1:
        raise ValueError("celebration must be one sentence")
    # The ritual must stay concrete and doable today: a real pocket,
    # a counted census, and a parade anyone can stage on a table.
    for beat in ("coat pocket", "three oldest residents",
                 "stray button", "parade", "table"):
        if beat not in entry:
            raise ValueError("entry is missing the beat %r" % beat)
    # Keep clear of the crowded shapes: socks, houseplants, browser
    # tabs and generic kindness days fill this field already.
    lowered = entry.lower()
    for stale in ("sock", "houseplant", "plant", "tab ", "kindness",
                  "national", "appreciation"):
        if stale in lowered:
            raise ValueError("entry uses the crowded shape %r" % stale)
    return entry


def main():
    entry = check_entry(build_entry())
    print(entry)
    print("chars: %d / %d" % (len(entry), MAX_CHARS))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    payload = (entry + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    # Read back byte-for-byte so a truncated write cannot pass.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise ValueError("entry.txt read-back does not match the entry")
    if len(entry) != PINNED_CHARS or len(payload) != PINNED_BYTES:
        raise ValueError("entry size drifted from the pinned size")
    if hashlib.sha256(payload).hexdigest() != PINNED_SHA256:
        raise ValueError("entry digest drifted from the pinned digest")
    print("wrote %s (%d bytes, sha256 %s)"
          % (path, len(payload), hashlib.sha256(payload).hexdigest()))


if __name__ == "__main__":
    main()
