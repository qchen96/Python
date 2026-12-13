"""Part 2 - a small module that reads a file, for the fixture/tmp_path demo."""


def word_count(text):
    """Number of whitespace-separated words in text."""
    return len(text.split())


def file_summary(path):
    """Return a dict with the line count and word count of a text file."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    return {
        "lines": len(lines),
        "words": sum(word_count(line) for line in lines),
    }
