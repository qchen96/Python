"""Part 2 - fixtures and the built-in tmp_path fixture."""
import pytest

from text_stats import file_summary, word_count


@pytest.fixture
def sample_file(tmp_path):
    """Create a small text file in a fresh temporary folder for each test.

    tmp_path is a fixture that pytest provides: a pathlib.Path pointing
    to an empty temporary directory, unique to the test that asks for it.
    """
    path = tmp_path / "notes.txt"
    path.write_text("first line here\nsecond line\n\nlast\n", encoding="utf-8")
    return path


def test_word_count_simple():
    assert word_count("one two  three") == 3


def test_word_count_empty_string():
    assert word_count("") == 0


def test_file_summary_counts_lines(sample_file):
    assert file_summary(sample_file)["lines"] == 4     # includes the blank line


def test_file_summary_counts_words(sample_file):
    assert file_summary(sample_file)["words"] == 6


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        file_summary(tmp_path / "does_not_exist.txt")
