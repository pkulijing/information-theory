"""生成层的集成契约。

重点钉住两件在浏览器里才会暴露、但在这里可以静态断言的事：
产物必须自包含（否则发 Artifact 时 CSP 会把样式和交互全 block 掉），
以及缺失的主记录必须降级成占位而不是让整章生不出来。
"""

import re

import pytest

from itila.view.build import build_chapter, find_chapter_dir
from itila.view.chapter import ChapterNotFound, discover

PREVIEW = """# 第 9 章 预览

## 单元 A 预览（9.1 节）

行内公式 $H(X)$ 与块级：

$$H(X) = -\\sum_i p_i \\log p_i$$

| 题 | 难度 |
| - | - |
| 9.1 | $[2]$ |
"""

INTERROGATION = "# 拷问\n\n## 单元 A（9.1 节）\n\n### 一、遗漏\n\n正文\n"


@pytest.fixture
def chapter(tmp_path):
    d = tmp_path / "9-第9章-测试章"
    d.mkdir()
    (d / "PREVIEW.md").write_text(PREVIEW, encoding="utf-8")
    (d / "INTERROGATION.md").write_text(INTERROGATION, encoding="utf-8")
    (d / "PLAN.md").write_text("# 计划\n\n正文\n", encoding="utf-8")
    return discover(d)


class TestSelfContained:
    def test_产物不含任何外部请求(self, chapter):
        html, _ = build_chapter(chapter)
        externals = re.findall(r'(?:src|href)\s*=\s*["\'](https?:|//)', html)
        assert not externals, f"产物引用了外部资源：{externals}"

    def test_没有外链的script与style标签(self, chapter):
        html, _ = build_chapter(chapter)
        assert not re.search(r"<script[^>]+src=", html)
        assert not re.search(r"<link[^>]+stylesheet", html)

    def test_数学以MathML内联而非留给前端库(self, chapter):
        html, _ = build_chapter(chapter)
        assert "<math" in html
        assert "mathjax" not in html.lower() and "katex" not in html.lower()


class TestDegradation:
    def test_缺失的主记录降级成占位(self, chapter):
        html, _ = build_chapter(chapter)
        assert "RESTATE.md』尚未产出" in html
        assert 'data-key="RESTATE"' in html

    def test_只有部分主记录也能生成(self, chapter):
        html, _ = build_chapter(chapter)
        assert 'data-key="PREVIEW"' in html
        assert "2/4 份主记录" in html


class TestUnitLinking:
    def test_带单元号的标题被标上data_unit(self, chapter):
        """只数标题上的锚点 —— 顶栏的单元切换按钮也带 data-unit，一起数会虚高。"""
        html, _ = build_chapter(chapter)
        anchors = re.findall(r'<h[23] id="[^"]*" data-unit="A"', html)
        assert len(anchors) == 2, f"预览与拷问各应有一个 A 锚点，实得 {anchors}"

    def test_单元切换按钮按单元号去重(self, chapter):
        html, _ = build_chapter(chapter)
        assert html.count('class="chip unit"') == 1


class TestAppendix:
    def test_附录成为默认关闭的一栏(self, chapter):
        html, _ = build_chapter(chapter)
        assert 'data-key="APPENDIX" data-has="1" hidden' in html
        assert "PLAN.md" in html


class TestChapterDir:
    def test_按编号找到章目录(self, tmp_path):
        (tmp_path / "9-第9章-测试章").mkdir()
        assert find_chapter_dir(9, tmp_path).name == "9-第9章-测试章"

    def test_编号不存在时抛明确异常(self, tmp_path):
        with pytest.raises(ChapterNotFound):
            find_chapter_dir(99, tmp_path)

    def test_不会把19号误认成9号(self, tmp_path):
        (tmp_path / "19-第19章").mkdir()
        with pytest.raises(ChapterNotFound):
            find_chapter_dir(9, tmp_path)


class TestAnchorUniqueness:
    """anchor 的唯一性必须是**整页**的，不是每份文件各自的。

    四个栏的 HTML 最终拼进同一个 DOM，而目录跳转走 getElementById —— 它只返回
    文档里第一个匹配。两份文件各有一个「小结」时，点拷问栏的「小结」会跳到预览栏，
    静默跳错、不报任何错。
    """

    def test_跨栏同名标题不产生重复id(self, tmp_path):
        d = tmp_path / "9-第9章-测试章"
        d.mkdir()
        for name in ("PREVIEW.md", "RESTATE.md", "INTERROGATION.md", "EXERCISES.md"):
            (d / name).write_text("# 标题\n\n## 小结\n\n正文\n", encoding="utf-8")
        html, _ = build_chapter(discover(d))
        ids = re.findall(r'id="([^"]*)"', html)
        assert len(ids) == len(set(ids)), f"重复 id：{[i for i in ids if ids.count(i) > 1]}"

    def test_跨附录同名标题不产生重复id(self, tmp_path):
        d = tmp_path / "9-第9章-测试章"
        d.mkdir()
        (d / "PREVIEW.md").write_text("# 预览\n", encoding="utf-8")
        (d / "PLAN.md").write_text("# 计划\n\n## 概览\n", encoding="utf-8")
        (d / "SUMMARY.md").write_text("# 总结\n\n## 概览\n", encoding="utf-8")
        html, _ = build_chapter(discover(d))
        ids = re.findall(r'id="([^"]*)"', html)
        assert len(ids) == len(set(ids)), f"重复 id：{[i for i in ids if ids.count(i) > 1]}"

    def test_主栏与附录之间也不撞(self, tmp_path):
        d = tmp_path / "9-第9章-测试章"
        d.mkdir()
        (d / "PREVIEW.md").write_text("# 预览\n\n## 概览\n", encoding="utf-8")
        (d / "PLAN.md").write_text("# 计划\n\n## 概览\n", encoding="utf-8")
        html, _ = build_chapter(discover(d))
        ids = re.findall(r'id="([^"]*)"', html)
        assert len(ids) == len(set(ids)), f"重复 id：{[i for i in ids if ids.count(i) > 1]}"
