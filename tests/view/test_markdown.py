"""markdown → HTML 片段的渲染契约。

这一层的全部难点是「LaTeX 与 markdown 抢符号」：$f^{|n|}(1-f)^{\\,7-|n|}$ 里的
`_` `*` 若被当成强调符，公式会被撕碎。用例覆盖：行内 / 块级公式、表格内公式、转换失败降级、转义、代码块内不当公式。
"""

from itila.view.markdown import render


class TestMath:
    def test_行内公式不被强调解析吃掉(self):
        r = render(r"$x_1$ 与 $x_2$")
        assert r.html.count("<math") == 2
        assert "<em>" not in r.html, "下标 _ 被当成了强调符"

    def test_乘号星号不产生强调(self):
        r = render(r"$a*b*c$ 和 $d*e*f$")
        assert "<em>" not in r.html and "<strong>" not in r.html

    def test_块级公式带display属性(self):
        r = render("$$E = mc^2$$")
        assert 'display="block"' in r.html

    def test_表格单元格内的公式(self):
        src = "| 题 | 内容 |\n| - | - |\n| 1.12 | 计算 $R_9$ vs $R_3$ |\n"
        r = render(src)
        assert "<table" in r.html
        assert r.html.count("<math") == 2

    def test_非法latex不抛异常且被记录(self):
        r = render(r"正常文本 $\frac{$ 后续文本")
        assert "正常文本" in r.html and "后续文本" in r.html
        assert len(r.math_errors) >= 1, "转换失败必须被记录，不能静默吞掉"

    def test_单条公式失败不影响同页其他公式(self):
        r = render(r"$\frac{$ 与 $x_1$")
        assert r.html.count("<math") >= 1

    def test_行内代码里的美元符不当公式(self):
        r = render("这是 `$不是公式$` 行内代码")
        assert "<math" not in r.html

    def test_围栏代码块里的美元符不当公式(self):
        r = render("```\n$x_1$\n```\n")
        assert "<math" not in r.html


class TestEscaping:
    def test_HTML被转义(self):
        r = render("正文 <script>alert(1)</script> 结束")
        assert "<script>" not in r.html
        assert "&lt;script&gt;" in r.html

    def test_公式里的小于号不产生假标签(self):
        r = render(r"$a < b$")
        assert "<math" in r.html


class TestStructure:
    def test_返回大纲(self):
        r = render("## 单元 A\n正文\n### 小节\n")
        assert [h.level for h in r.headings] == [2, 3]

    def test_表格与引用块与列表(self):
        src = "> 引用\n\n- 项一\n- 项二\n\n| a | b |\n| - | - |\n| 1 | 2 |\n"
        r = render(src)
        for tag in ("<blockquote", "<ul", "<table"):
            assert tag in r.html
