"""One Instant Noodle Pack, One Genius Upgrade.

Writes one mouth-watering sentence describing the single best real-world
upgrade for a packet of instant noodles to /output/entry.txt.

Deterministic: no network, no randomness, no timestamps, no paths in output.
"""

import os

SENTENCE = "Fry an egg until its edges turn crisp and lacy, slide it over the noodles, and let the runny yolk melt into the broth until every strand turns to silk."


def main():
    if not 1 <= len(SENTENCE) <= 180 or not SENTENCE.strip():
        raise ValueError("entry sentence must be 1-180 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
