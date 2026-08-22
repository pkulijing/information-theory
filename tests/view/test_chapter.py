"""一章的文件发现与分类。

全部用 tmp_path 构造，不读真实 docs/ —— 否则测试结论会随学习进度漂移。
"""

import pytest

from itila.view.chapter import COLUMN_ORDER, ChapterNotFound, discover


def _mk(root, name, text="# 标题\n"):
    (root / name).write_text(text, encoding="utf-8")


class TestDiscover:
    def test_主栏按固定顺序(self, tmp_path):
        for n in ("EXERCISES.md", "PREVIEW.md", "INTERROGATION.md", "RESTATE.md"):
            _mk(tmp_path, n)
        ch = discover(tmp_path)
        assert [c.key for c in ch.columns] == list(COLUMN_ORDER)

    def test_缺文件不报错而是标missing(self, tmp_path):
        _mk(tmp_path, "PREVIEW.md")
        ch = discover(tmp_path)
        by_key = {c.key: c for c in ch.columns}
        assert by_key["PREVIEW"].exists
        assert not by_key["RESTATE"].exists
        assert by_key["RESTATE"].text == ""

    def test_NOTES归入附录且可多个(self, tmp_path):
        _mk(tmp_path, "PREVIEW.md")
        _mk(tmp_path, "NOTES-汉明距离与球.md")
        _mk(tmp_path, "NOTES-另一篇.md")
        ch = discover(tmp_path)
        names = {a.filename for a in ch.appendices}
        assert names >= {"NOTES-汉明距离与球.md", "NOTES-另一篇.md"}

    def test_PLAN与SUMMARY归入附录而非主栏(self, tmp_path):
        for n in ("PLAN.md", "PROMPT.md", "SUMMARY.md", "PREVIEW.md"):
            _mk(tmp_path, n)
        ch = discover(tmp_path)
        assert {a.filename for a in ch.appendices} >= {"PLAN.md", "PROMPT.md", "SUMMARY.md"}
        assert all(c.key in COLUMN_ORDER for c in ch.columns)

    def test_目录不存在抛明确异常(self, tmp_path):
        with pytest.raises(ChapterNotFound):
            discover(tmp_path / "不存在的章")

    def test_一个主文件都没有也抛异常(self, tmp_path):
        _mk(tmp_path, "随便.md")
        with pytest.raises(ChapterNotFound):
            discover(tmp_path)

    def test_读取文件内容(self, tmp_path):
        _mk(tmp_path, "PREVIEW.md", "# 第 1 章预览\n正文")
        ch = discover(tmp_path)
        assert "第 1 章预览" in next(c for c in ch.columns if c.key == "PREVIEW").text
