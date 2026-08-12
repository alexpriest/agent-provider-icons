from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont


ROOT = Path(__file__).resolve().parent.parent
FONT_PATH = ROOT / "dist" / "AgentProviderIcons-Regular.ttf"
EXPECTED_CMAP = {
    0xE900: "openai",
    0xE901: "anthropic",
    0xE902: "gemini",
}


class FontTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.font = TTFont(FONT_PATH)

    @classmethod
    def tearDownClass(cls):
        cls.font.close()

    def test_names(self):
        names = self.font["name"]
        self.assertEqual(names.getDebugName(1), "Agent Provider Icons")
        self.assertEqual(names.getDebugName(2), "Regular")
        self.assertEqual(names.getDebugName(6), "AgentProviderIcons-Regular")

    def test_codepoints(self):
        cmap = self.font.getBestCmap()
        self.assertEqual({codepoint: cmap[codepoint] for codepoint in EXPECTED_CMAP}, EXPECTED_CMAP)

    def test_glyphs_are_nonempty_and_bounded(self):
        glyph_set = self.font.getGlyphSet()
        for glyph_name in EXPECTED_CMAP.values():
            with self.subTest(glyph=glyph_name):
                pen = BoundsPen(glyph_set)
                glyph_set[glyph_name].draw(pen)
                self.assertIsNotNone(pen.bounds)
                x_min, y_min, x_max, y_max = pen.bounds
                self.assertGreater(x_max - x_min, 400)
                self.assertGreater(y_max - y_min, 350)
                self.assertGreaterEqual(x_min, 0)
                self.assertLessEqual(x_max, 900)
                self.assertGreaterEqual(y_min, 0)
                self.assertLessEqual(y_max, 700)

    def test_build_is_reproducible(self):
        with tempfile.TemporaryDirectory() as directory:
            rebuilt = Path(directory) / FONT_PATH.name
            subprocess.run(
                ["python3", str(ROOT / "src" / "build_font.py"), "--output", str(rebuilt)],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertEqual(rebuilt.read_bytes(), FONT_PATH.read_bytes())


if __name__ == "__main__":
    unittest.main()
