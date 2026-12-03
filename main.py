"""The Router's Alibi — a one-line excuse from a jealous WiFi router.

The joke: the router didn't fail by accident. It dropped the call on
purpose, mid-proposal, because its owner keeps admiring the neighbour's
shiny new mesh router. Loyalty, betrayed, at 2.4 GHz.
"""

import os


def build_line():
    # The setup: the worst possible moment, named plainly.
    moment = "You were mid-proposal on video"
    # The motive: jealousy, confessed in the router's own voice.
    # "Caught" lands harder than "saw" — the router was watching, too.
    motive = "when I caught you eyeing the neighbour's mesh router"
    # The confession and the alibi in one breath.
    alibi = "so I dropped you. I've been loyal since 2019."
    return " ".join([moment, motive + " —", alibi])


def main():
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
