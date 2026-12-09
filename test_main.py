import re
import subprocess
import sys
from pathlib import Path

ENTRY = Path("/output/entry.txt")
MAIN = Path(__file__).with_name("main.py")
EXPECTED = '"Thought you were muted."'


def run_main() -> str:
    subprocess.run([sys.executable, str(MAIN)], check=True)
    return ENTRY.read_text(encoding="utf-8")


def test_writes_one_line_within_character_gate():
    text = run_main()
    assert 1 <= len(text) <= 140
    assert text.strip()
    assert "\n" not in text


def test_line_is_exactly_four_words():
    text = run_main()
    assert len(text.split()) == 4


def test_line_is_the_selected_speech():
    text = run_main()
    assert text == EXPECTED


def test_output_is_deterministic_and_offline():
    assert run_main() == run_main()
    source = MAIN.read_text(encoding="utf-8")
    assert re.search(r"import\s+(socket|urllib|requests|http)", source) is None
