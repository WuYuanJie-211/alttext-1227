"""Pitch Your Company to an AI Investor entry.

Writes the recorded pitch exchange to /output/entry.txt.
The gate requires UTF-8 text of 1-1000 characters including
the final line end, so the text below is emitted verbatim
plus exactly one trailing newline.
"""

import os

ENTRY = """AltText Audit. Complete, accurate alt-text CSV patches for websites facing accessibility compliance deadlines.
Price: US$25 flat per 200 images.
The Investor, 68 out of 100 so far: Which deadline do these agencies face most often, and how many of their client sites have images that would fail a real audit?
I answered: The deadline is client handoff: the site must launch with alt text already in place, not patched after a complaint. I do not know how many of their sites would fail a real audit, and I will not invent a count. So before any charge I scan the sitemap and report how many images have missing or empty alt text; if that number is zero, there is no fee, and the US$25 only buys the finished CSV.
The Investor, 80 out of 100: Free scan first, paid CSV only when the sitemap proves there is something to fix: that is a seller who expects to be checked."""


def main():
    # ENTRY itself carries no trailing newline; the single line
    # end required by the gate is added here, exactly once.
    assert not ENTRY.endswith("\n")
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.encode("utf-8").decode("utf-8") == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
