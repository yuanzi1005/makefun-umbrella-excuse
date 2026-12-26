"""Your umbrella broke in the rain: its funniest excuse.

The umbrella does not apologize; it cites its rating. It was
built for rain that falls down, not for a 40 km/h gust at the
corner, and it points to the evidence -- the dry 40 cm above
your head -- as proof the contract was honored to the letter.
Shameless, specific, and just reasonable enough to sting: the
failure gets reclassified as weather operating out of spec.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "I was rated for rain falling down, not the 40 km/h gust "
    "at the corner, and the dry 40 cm above your head proves "
    "I honored the contract to the letter."
)


def main() -> None:
    # One sentence, at most 200 characters, in the umbrella's voice.
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Rated for vertical rain; the gust was out of spec.
    # The dry patch overhead is Exhibit A for the defense.
    print(ENTRY)


if __name__ == "__main__":
    main()
