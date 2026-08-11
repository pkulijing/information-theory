"""推荐等级判定。

▷ 已由文本层的行首孤立点解决，C 已由难度括号内的字母解决，
这里只剩「无 ▷ 时左边距有没有老鼠」这一个像素判断。
"""

import pytest

from itila.corpus.markers import Recommend, classify, margin_rect_px


class TestClassify:
    def test_有三角即为recommended(self):
        assert classify(has_triangle=True, margin_ink=0.0) is Recommend.RECOMMENDED

    def test_有三角时不再看墨迹(self):
        """▷ 本身就是边距墨迹，若再按墨迹判会把它误升成老鼠。"""
        assert classify(has_triangle=True, margin_ink=0.9) is Recommend.RECOMMENDED

    def test_无三角有墨为especially(self):
        assert classify(has_triangle=False, margin_ink=0.2) is Recommend.ESPECIALLY

    def test_无三角无墨为none(self):
        assert classify(has_triangle=False, margin_ink=0.0) is Recommend.NONE

    def test_阈值边界(self):
        assert classify(has_triangle=False, margin_ink=0.05, threshold=0.05) is Recommend.ESPECIALLY
        assert classify(has_triangle=False, margin_ink=0.049, threshold=0.05) is Recommend.NONE

    def test_墨迹为None时判none(self):
        """页面渲染失败等情况下不许猜成老鼠 —— 宁可漏标也不污染必做题清单。"""
        assert classify(has_triangle=False, margin_ink=None) is Recommend.NONE


class TestCalibration:
    """把真实页面测得的三类墨密度钉成回归测试。

    150 DPI 下实测（n=79）：无标记恰为 0.0000、▷ 稳定在 0.0087-0.0089、
    老鼠 0.0250-0.0308，三类无交叠。阈值若被改到落进任一类中间，这些用例会红。
    """

    @pytest.mark.parametrize("ink", [0.0000, 0.0001])
    def test_无标记实测值判none(self, ink):
        assert classify(has_triangle=False, margin_ink=ink) is Recommend.NONE

    @pytest.mark.parametrize("ink", [0.0087, 0.0089])
    def test_三角实测值不会被误升为老鼠(self, ink):
        """即便 ▷ 漏过了文本层判定、走到墨迹这一步，也不该被当成老鼠。"""
        assert classify(has_triangle=False, margin_ink=ink) is Recommend.NONE

    @pytest.mark.parametrize("ink", [0.0250, 0.0299, 0.0308])
    def test_老鼠实测值判especially(self, ink):
        assert classify(has_triangle=False, margin_ink=ink) is Recommend.ESPECIALLY


class TestMarginRectPx:
    """把 pt 坐标的边距带换算成像素矩形。1pt = dpi/72 px。"""

    def test_150dpi换算(self):
        rect = margin_rect_px(anchor_x0=65.02, anchor_y0=378.2, anchor_y1=388.0, dpi=150)
        x0, y0, x1, y1 = rect
        scale = 150 / 72
        # 带子在 anchor 左侧
        assert x1 <= round(65.02 * scale)
        assert x0 < x1
        # 纵向覆盖该行并略有余量
        assert y0 <= round(378.2 * scale)
        assert y1 >= round(388.0 * scale)

    def test_dpi越高像素越大(self):
        low = margin_rect_px(anchor_x0=65.0, anchor_y0=100.0, anchor_y1=110.0, dpi=72)
        high = margin_rect_px(anchor_x0=65.0, anchor_y0=100.0, anchor_y1=110.0, dpi=144)
        assert (high[2] - high[0]) > (low[2] - low[0])

    def test_不越出左边界(self):
        rect = margin_rect_px(anchor_x0=5.0, anchor_y0=100.0, anchor_y1=110.0, dpi=150)
        assert rect[0] >= 0

    def test_带宽足够容纳老鼠(self):
        """老鼠比 ▷ 宽得多，带子太窄会漏检。"""
        x0, _, x1, _ = margin_rect_px(anchor_x0=65.02, anchor_y0=378.2, anchor_y1=388.0, dpi=150)
        assert (x1 - x0) >= 40  # 至少 ~20pt


def test_Recommend取值稳定():
    """这三个字面量会写进 exercises.json，改动即破坏下游。"""
    assert [r.value for r in Recommend] == ["especially", "recommended", "none"]


@pytest.mark.parametrize(
    ("triangle", "ink", "expected"),
    [
        (True, 0.0, "recommended"),
        (False, 0.5, "especially"),
        (False, 0.0, "none"),
    ],
)
def test_序列化值(triangle, ink, expected):
    assert classify(has_triangle=triangle, margin_ink=ink).value == expected
