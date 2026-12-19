"""Day 4: read data/faq.md with pathlib and split it into sections.

Run:  python experiments/python_basics/faq_reader.py

Input:  data/faq.md (path built with pathlib from this file's location,
        so it works from any current directory)
Output: a dict {section heading: section text} via load_faq()
"""

from pathlib import Path

FAQ_PATH = Path(__file__).resolve().parents[2] / "data" / "faq.md"


def load_faq(path=FAQ_PATH):
    """Read the FAQ file and return {heading: body_text} for each '## ' section."""
    text = Path(path).read_text(encoding="utf-8")
    sections = {}
    current = None
    for line in text.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            sections[current] = []
        elif current is not None:
            sections[current].append(line)
    return {heading: "\n".join(lines).strip() for heading, lines in sections.items()}


def main():
    sections = load_faq()
    print(f"Found {len(sections)} FAQ sections in {FAQ_PATH.name}:")
    for heading in sections:
        print(" -", heading)


if __name__ == "__main__":
    main()
