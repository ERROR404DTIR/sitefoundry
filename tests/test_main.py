import tempfile
import unittest
from pathlib import Path
from main import build, render_markdown

class SiteFoundryTests(unittest.TestCase):
    def test_escapes_html(self):
        self.assertIn("&lt;script&gt;", render_markdown("<script>"))

    def test_renders_heading_and_list(self):
        rendered = render_markdown("# Hello\n\n- One\n- Two")
        self.assertIn("<h1>Hello</h1>", rendered)
        self.assertIn("<li>One</li>", rendered)

    def test_builds_nested_page_and_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "content"
            (root / "guide").mkdir(parents=True)
            (root / "guide" / "start.md").write_text("# Start", encoding="utf-8")
            out = Path(tmp) / "site"
            self.assertEqual(build(root, out, "Docs"), 1)
            self.assertTrue((out / "guide" / "start.html").exists())
            self.assertIn("guide/start.html", (out / "index.html").read_text())

if __name__ == "__main__":
    unittest.main()
