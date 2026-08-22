"""大纲提取与 anchor 生成。"""

from itila.view.outline import extract_unit, slugify


class TestSlug:
    def test_纯中文标题产出非空anchor(self):
        s = slugify("闭卷复述")
        assert s and " " not in s and "#" not in s

    def test_同名标题的anchor不冲突(self):
        seen: dict[str, int] = {}
        a = slugify("小结", seen)
        b = slugify("小结", seen)
        assert a != b

    def test_anchor可作URL片段(self):
        for bad in ("/", "?", "&", '"', "<", ">", " "):
            assert bad not in slugify(f"标题{bad}含特殊字符")

    def test_空标题也有anchor(self):
        assert slugify("")


class TestUnit:
    def test_从预览标题提取单元号(self):
        assert extract_unit("单元 A 预览（1.1 节，书页 3-5）") == "A"

    def test_从拷问标题提取同一单元号(self):
        assert extract_unit("单元 A（1.1 节，书页 3-5）") == "A"

    def test_单元号无空格也能认(self):
        assert extract_unit("单元C（1.2 节 Hamming code 部分）") == "C"

    def test_补充核对小节归属同一单元(self):
        assert extract_unit("单元 A 补充核对（对 `RESTATE.md` 更新部分）") == "A"

    def test_节号标题没有单元号(self):
        assert extract_unit("1.2 编解码机制举例: R_3") is None

    def test_不把无关的大写字母当单元号(self):
        assert extract_unit("Hamming code H(7,4) 的构造") is None
