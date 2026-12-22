"""Exercise the command line with disposable, fictional letters."""

import subprocess
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory

SCRIPT = Path(__file__).resolve().parents[1] / "skills/year-in-a-letter/scripts/letter.py"


class Paragraphs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []
        self.in_paragraph = False

    def handle_starttag(self, tag, attrs):
        if tag == "p":
            self.in_paragraph = True
            self.items.append("")

    def handle_endtag(self, tag):
        if tag == "p":
            self.in_paragraph = False

    def handle_data(self, data):
        if self.in_paragraph:
            self.items[-1] += data


class LetterTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name) / "一封 信.txt"
        self.output = Path(folder.name) / "一封 信.html"

    def typeset(self, text):
        self.source.write_bytes(text.encode("utf-8-sig"))
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.source), str(self.output)],
            capture_output=True, text=True,
        )

    def test_plain_text_round_trip(self):
        literal = '<script>alert("你好")</script> & <img src="https://example.org">'
        result = self.typeset(f"你好，\r\n \r\n{literal}\r\n下次见。")
        self.assertEqual(result.returncode, 0, result.stderr)
        parser = Paragraphs()
        parser.feed(self.output.read_text(encoding="utf-8"))
        self.assertEqual(parser.items, ["你好，", literal + "\n下次见。"])

    def test_existing_letter_is_safe(self):
        self.output.write_bytes(b"original")
        self.assertNotEqual(self.typeset("新的一封").returncode, 0)
        self.assertEqual(self.output.read_bytes(), b"original")

    def test_blank_letter_leaves_no_file(self):
        self.assertNotEqual(self.typeset(" \n\t").returncode, 0)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
