import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


class ReaderLinkTests(unittest.TestCase):
    def test_readme_points_to_this_fork_pages_and_original_pdf_download(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")

        self.assertIn("https://vink567.github.io/codex-orange-book/", readme)
        self.assertIn("https://vink567.github.io/codex-orange-book/en.html", readme)
        self.assertIn(
            "https://raw.githubusercontent.com/Vink567/codex-orange-book/main/Codex%E6%A9%99%E7%9A%AE%E4%B9%A6.pdf",
            readme,
        )
        self.assertIn("./Codex橙皮书.md", readme)
        self.assertIn("./CodexOrangeBook.en.md", readme)
        self.assertIn("./README.en.md", readme)

    def test_reader_page_downloads_original_pdf_and_embeds_preview_pdf(self) -> None:
        index_html = (ROOT / "index.html").read_text(encoding="utf-8")

        self.assertIn('data="./Codex橙皮书.preview.pdf#view=FitH"', index_html)
        self.assertIn('href="./Codex橙皮书.pdf"', index_html)
        self.assertIn('download="Codex橙皮书.pdf"', index_html)
        self.assertIn('href="./en.html"', index_html)
        self.assertIn('hreflang="en"', index_html)
        self.assertIn('aria-current="page">中文</span>', index_html)
        self.assertNotIn('download="Codex橙皮书.preview.pdf"', index_html)

    def test_reader_page_does_not_point_to_upstream_markdown(self) -> None:
        index_html = (ROOT / "index.html").read_text(encoding="utf-8")

        self.assertNotIn("github.com/bozhouDev/codex-orange-book/blob/main/README.md", index_html)

    def test_english_reader_has_language_switcher_and_sources(self) -> None:
        en_html = (ROOT / "en.html").read_text(encoding="utf-8")

        self.assertIn('<html lang="en">', en_html)
        self.assertIn('href="./index.html"', en_html)
        self.assertIn('hreflang="zh-CN"', en_html)
        self.assertIn('aria-current="page">English</span>', en_html)
        self.assertIn('href="./CodexOrangeBook.en.md"', en_html)
        self.assertIn('href="./Codex橙皮书.pdf"', en_html)


if __name__ == "__main__":
    unittest.main()
