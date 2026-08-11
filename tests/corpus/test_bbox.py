"""bbox 词流解析与上标回捞。

`pdftotext -layout` 会把上标括号甩到别的文本行上，导致约 20% 的习题在扁平文本里
读不到难度。上标在版面上仍在原处（比正文基线高约 4pt、字号更小），靠坐标可以完整捞回。
"""

from itila.corpus.bbox import Word, join_superscript, parse_bbox_pages, words_of_page

XML = """<?xml version="1.0"?>
<html><body>
<doc>
  <page width="595.000000" height="842.000000">
    <flow><block>
      <line xMin="81.0" yMin="517.9" xMax="200.0" yMax="526.9">
        <word xMin="81.220000" yMin="517.943231" xMax="84.000000" yMax="526.909611">.</word>
        <word xMin="89.527913" yMin="517.943231" xMax="119.619084" yMax="526.909611">Exercise</word>
        <word xMin="122.640000" yMin="517.943231" xMax="140.000000" yMax="526.909611">1.4.</word>
        <word xMin="152.610000" yMin="517.943231" xMax="176.000000" yMax="526.909611">Prove</word>
      </line>
      <line xMin="140.0" yMin="514.0" xMax="150.0" yMax="522.1">
        <word xMin="140.500000" yMin="514.080000" xMax="144.000000" yMax="522.150000">[1</word>
        <word xMin="145.140000" yMin="514.080000" xMax="148.000000" yMax="522.150000">]</word>
      </line>
    </block></flow>
  </page>
  <page width="595.000000" height="842.000000">
    <flow><block>
      <line xMin="65.0" yMin="100.0" xMax="200.0" yMax="109.0">
        <word xMin="65.020000" yMin="100.000000" xMax="97.770000" yMax="109.000000">Exercise</word>
        <word xMin="101.230000" yMin="100.000000" xMax="116.310000" yMax="109.000000">1.6.</word>
      </line>
      <line xMin="118.0" yMin="96.0" xMax="160.0" yMax="104.0">
        <word xMin="118.000000" yMin="96.100000" xMax="132.000000" yMax="104.200000">[2,</word>
        <word xMin="133.000000" yMin="96.100000" xMax="158.000000" yMax="104.200000">p.17]</word>
      </line>
    </flow></block>
  </page>
</doc>
</body></html>
"""


class TestParseBboxPages:
    def test_按页切分(self):
        pages = parse_bbox_pages(XML)
        assert len(pages) == 2

    def test_词坐标与文本(self):
        w = words_of_page(parse_bbox_pages(XML)[0])
        texts = [x.text for x in w]
        assert texts[:3] == [".", "Exercise", "1.4."]
        assert w[1].x0 == 89.527913

    def test_页号从1开始索引(self):
        pages = parse_bbox_pages(XML)
        assert words_of_page(pages[1])[1].text == "1.6."

    def test_空xml返回空(self):
        assert parse_bbox_pages("<html><body><doc></doc></body></html>") == []


class TestJoinSuperscript:
    def _anchor(self, page_idx: int) -> tuple[list[Word], Word]:
        words = words_of_page(parse_bbox_pages(XML)[page_idx])
        anchor = next(w for w in words if w.text.endswith(".") and w.text[0].isdigit())
        return words, anchor

    def test_捞回无解答括号(self):
        words, anchor = self._anchor(0)
        assert join_superscript(words, anchor) == "[1 ]"

    def test_捞回带解答页括号(self):
        words, anchor = self._anchor(1)
        assert join_superscript(words, anchor) == "[2, p.17]"

    def test_不含正文词(self):
        """'Prove' 与题号同基线，不是上标，不能被卷进来。"""
        words, anchor = self._anchor(0)
        assert "Prove" not in join_superscript(words, anchor)

    def test_无上标返回空串(self):
        words = [
            Word(x0=65.0, y0=100.0, x1=97.0, y1=109.0, text="Exercise"),
            Word(x0=101.0, y0=100.0, x1=116.0, y1=109.0, text="1.9."),
        ]
        assert join_superscript(words, words[1]) == ""

    def test_距离过远的词不算上标(self):
        words = [
            Word(x0=101.0, y0=100.0, x1=116.0, y1=109.0, text="1.9."),
            Word(x0=400.0, y0=96.0, x1=420.0, y1=104.0, text="[3]"),
        ]
        assert join_superscript(words, words[0]) == ""

    def test_基线以下的词不算上标(self):
        words = [
            Word(x0=101.0, y0=100.0, x1=116.0, y1=109.0, text="1.9."),
            Word(x0=118.0, y0=112.0, x1=132.0, y1=120.0, text="[3]"),
        ]
        assert join_superscript(words, words[0]) == ""

    def test_按x排序拼接(self):
        """XML 里词序未必按 x 递增，拼接前必须排序，否则得到 '] [1'。"""
        words = [
            Word(x0=101.0, y0=100.0, x1=116.0, y1=109.0, text="1.9."),
            Word(x0=130.0, y0=96.0, x1=134.0, y1=104.0, text="]"),
            Word(x0=118.0, y0=96.0, x1=128.0, y1=104.0, text="[3"),
        ]
        assert join_superscript(words, words[0]) == "[3 ]"
