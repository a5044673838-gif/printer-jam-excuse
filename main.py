"""printer-jam-excuse: one line, in the printer's own voice.

The joke is built as a tiny grievance with a paper trail. It opens on a
specific, petty, verifiable neglect -- a blinking orange light ignored for
three weeks -- so the machine sounds like it kept receipts, not like it
randomly broke. Then it names the exact moment and the exact damage:
11:58, page 40, tray 2, the signature page. Every number makes the grudge
feel deliberate, and the timing puts the jam two minutes before the
deadline, which is where printers actually live.

The punchline sits in the back half: the jam was not a malfunction, it was
a performance review. That reframes the whole line -- the printer is not
apologising, it is filing its own evaluation of the human who ignored it.

Structure of this program is deliberately boring: one constant, one
self-check that enforces the competition gate (a single English line,
1-160 characters including the trailing newline, first-person voice,
concrete details present), and one write to /output/entry.txt. Boring is
the point -- the entry is the funny part, the code just has to be exact
and reproducible byte for byte on every run.
"""

import os

ENTRY = (
    "You ignored my blinking orange light for three weeks, so at 11:58 "
    "I ate page 40 from tray 2 \u2014 the signature page; consider it my "
    "performance review."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

# The printer must sound like a specific machine with a grudge, so the
# voice markers and the petty, checkable details are named constants --
# if an edit ever drops one, the program refuses to write a blander line.
FIRST_PERSON_MARKERS = ("I ate", "my")
CONCRETE_DETAILS = (
    "orange light",
    "three weeks",
    "11:58",
    "page 40",
    "tray 2",
    "signature page",
    "performance review",
)


def check_entry(entry):
    """Enforce the gate before anything is written.

    The limit counts the trailing newline, because that is what lands in
    /output/entry.txt; a 160-character line plus newline would be 161
    characters of file and would fail. One line only, no padding, first
    person, and every concrete detail intact.
    """
    total = len(entry) + 1  # entry line + trailing newline
    assert 1 <= total <= MAX_CHARS, f"entry is {total} chars, limit 160"
    assert "\n" not in entry and "\r" not in entry, "exactly one line"
    assert entry == entry.strip(), "no leading or trailing whitespace"
    assert not entry.startswith(('"', "'")), "no quotation marks around it"
    for marker in FIRST_PERSON_MARKERS:
        assert marker in entry, f"missing first-person marker: {marker}"
    for detail in CONCRETE_DETAILS:
        assert detail in entry, f"missing concrete detail: {detail}"


def main():
    """Write the checked entry, and nothing else, to /output/entry.txt."""
    check_entry(ENTRY)
    # /output may not exist yet in a fresh judging container.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="\n" pins the line ending on every platform, so the file is
    # the same 149 characters (148 + newline) on run one and run one
    # hundred -- no title, no quotes, no explanation, just the excuse.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
