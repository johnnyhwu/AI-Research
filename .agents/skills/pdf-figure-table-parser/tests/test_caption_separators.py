"""Caption label/description separators. Run from the repo root:
uv run python -m unittest discover -s .agents/skills/pdf-figure-table-parser/tests
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import pdf_parser_lib as lib


class FakePage:
    """Stands in for a pymupdf page whose blocks all start with a label."""

    def __init__(self, *texts):
        self.blocks = [(70, 100 * i, 540, 100 * i + 30, t, i, 0) for i, t in enumerate(texts)]

    def get_text(self, kind):
        assert kind == "blocks"
        return self.blocks


class CaptionSeparatorTest(unittest.TestCase):
    def test_accepted(self):
        for sep in ":.|—–⋃∣■·•：":
            self.assertEqual(lib.caption_separator(f" {sep} Title"), sep)

    def test_prose_is_not_separated(self):
        for rest in ("", " shows that", ", and Table 3", "(a) shows", ") and", "-4 show", "’s curve", " = x", "; see"):
            self.assertEqual(lib.caption_separator(rest), "", rest)

    def test_symbol_caption_beats_longer_prose(self):
        prose = " Compaction reveals a much longer sentence about the same visual in the body text."
        for sep in (":", "|", "⋃"):
            pages = [FakePage("Figure 2" + prose, f"Figure 2 {sep} Short title."),
                     FakePage(f"Figure 3 {sep} Another title.", "Figure 3" + prose)]
            caps = lib.find_captions(pages)
            self.assertEqual([c["text"] for c in caps],
                             [f"Figure 2 {sep} Short title.", f"Figure 3 {sep} Another title."])


if __name__ == "__main__":
    unittest.main()
