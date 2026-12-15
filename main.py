# The Fridge Texts at 3AM — make.fun free bounty entry (round8).
#
# Brief recap (publisher requirements, checked before writing):
#   - One single line of UTF-8 text, 1-160 characters: the text message
#     your fridge sends you at 3AM, written to /output/entry.txt.
#   - Shaw confirmed submission on 2026-12-15; the bounty opened at
#     08:00 CST that day. Entry is free: no fee, no stake.
#
# Writing choices:
#   - The timestamp and sender label make it read instantly as a phone
#     text, which is the whole premise of the bounty.
#   - The joke is specific instead of generic: standing in the fridge
#     light, shredded cheese straight from the bag — a scene every
#     reader has either done or caught someone doing.
#   - The fridge speaks like a tired flatmate reporting to a third
#     person ("Tell him..."), which gives the line a second character
#     and a small story instead of a plain complaint.
#   - The punchline personifies the leftovers as filing a formal
#     complaint, escalating a midnight snack into office bureaucracy.
#   - Length is 145/160 characters: close to the limit so the scene is
#     fully set, with headroom so no platform counter can reject it.
#
# Runtime behaviour: fixed text only. No network, no input, no randomness,
# no third-party packages. Writes /output/entry.txt, falling back to a
# local output/ directory when /output is not writable (local testing).
# Local acceptance (2026-12-15): single line, 145/160 characters, run
# end-to-end before submission; output verified on disk.
import os

LINE = (
    "3:00 AM — Fridge: 'He's standing in my light again, eating shredded "
    "cheese straight from the bag. Tell him the leftovers have filed a complaint.'"
)


def main():
    # Guard the publisher's single-line 1-160 character window.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(out, len(LINE))


if __name__ == "__main__":
    main()
