"""跑页眉解析与页切分。

fixture 仿真实版式手工合成（不整段抄原书）：每页顶部两行是免费下载版的版权水印，
第三行起才是跑页眉。三种形态：verso（书页码在左）、recto（节标题在左、页码在右）、
章首页（孤立章号 + 下一行章标题）。
"""

from itila.corpus.pages import (
    PageInfo,
    parse_chapter_opening,
    parse_recto_header,
    parse_verso_header,
    read_page,
    split_pages,
)

BANNER = (
    "Copyright Cambridge University Press 2003. On-screen viewing permitted. "
    "Printing not permitted. http://www.cambridge.org/0521642981\n"
    "You can buy this book for 30 pounds or $50. See "
    "http://www.inference.phy.cam.ac.uk/mackay/itila/ for links.\n"
)


class TestVersoHeader:
    def test_标准verso(self):
        line = "            12" + " " * 81 + "1 — Introduction to Information Theory"
        assert parse_verso_header(line) == (12, 1, "Introduction to Information Theory")

    def test_两位数章号(self):
        line = "            188" + " " * 70 + "11 — Error-Correcting Codes and Real Channels"
        assert parse_verso_header(line) == (188, 11, "Error-Correcting Codes and Real Channels")

    def test_标题含逗号(self):
        line = "            28" + " " * 80 + "2 — Probability, Entropy, and Inference"
        assert parse_verso_header(line) == (28, 2, "Probability, Entropy, and Inference")

    def test_recto行不被verso误判(self):
        line = "            1.2: Error-correcting codes" + " " * 60 + "13"
        assert parse_verso_header(line) is None

    def test_正文行不被误判(self):
        assert parse_verso_header("    There is a decoding error if the four bits") is None

    def test_必须有破折号(self):
        # 两个数字但无 em dash —— 不是页眉
        assert parse_verso_header("            12" + " " * 60 + "1 Introduction") is None


class TestRectoHeader:
    def test_标准recto(self):
        line = "            1.2: Error-correcting codes for the BSC" + " " * 60 + "13"
        assert parse_recto_header(line) == (13, 1, "Error-correcting codes for the BSC")

    def test_两位数章号(self):
        line = "            33.8: Variational methods" + " " * 70 + "433"
        assert parse_recto_header(line) == (433, 33, "Variational methods")

    def test_verso行不被recto误判(self):
        line = "            12" + " " * 80 + "1 — Introduction to Information Theory"
        assert parse_recto_header(line) is None

    def test_正文里的节引用不误命中(self):
        """必须整行锚定且行尾是页码，否则正文里的 'see 1.2: foo' 会污染。"""
        assert parse_recto_header("    as we saw in 1.2: the code is linear") is None

    def test_行尾非数字不命中(self):
        assert parse_recto_header("            1.2: Error-correcting codes") is None


class TestChapterOpening:
    def test_章首页给出章号与标题(self):
        lines = ["                     3", "              More about Inference"]
        assert parse_chapter_opening(lines) == (3, "More about Inference")

    def test_两位数章号(self):
        lines = ["                     41", "              Learning as Inference"]
        assert parse_chapter_opening(lines) == (41, "Learning as Inference")

    def test_孤立数字后无标题则不命中(self):
        assert parse_chapter_opening(["      3", "      "]) is None

    def test_数字带其它内容则不命中(self):
        assert parse_chapter_opening(["   3 — Foo", "   Bar"]) is None

    def test_章号超出1到50则不命中(self):
        assert parse_chapter_opening(["   99", "   Not A Chapter"]) is None


class TestSplitPages:
    def test_按换页符切分(self):
        assert split_pages("a\fb\fc") == ["a", "b", "c"]

    def test_单页无换页符(self):
        assert split_pages("only") == ["only"]

    def test_末尾换页符不产生空页(self):
        assert split_pages("a\fb\f") == ["a", "b"]


class TestReadPage:
    def _page(self, *body: str) -> str:
        return BANNER + "\n".join(body)

    def test_verso页(self):
        text = self._page(
            "            12" + " " * 81 + "1 — Introduction to Information Theory",
            "    body text here",
        )
        info = read_page(text, pdf_page=24)
        assert info == PageInfo(
            pdf_page=24, book_page=12, chapter=1, title="Introduction to Information Theory"
        )

    def test_recto页(self):
        text = self._page(
            "            1.2: Error-correcting codes" + " " * 60 + "13",
            "    body text here",
        )
        info = read_page(text, pdf_page=25)
        assert info is not None
        assert (info.book_page, info.chapter) == (13, 1)

    def test_章首页无书页码但有章号(self):
        text = self._page("                     3", "              More about Inference")
        info = read_page(text, pdf_page=60)
        assert info is not None
        assert info.chapter == 3
        assert info.title == "More about Inference"
        assert info.book_page is None

    def test_无页眉页返回None(self):
        text = self._page("    just some body text", "    and more")
        assert read_page(text, pdf_page=5) is None

    def test_版权水印本身不被当作页眉(self):
        """水印每页都有，若被误判会污染全部 641 页。"""
        assert read_page(BANNER, pdf_page=1) is None
