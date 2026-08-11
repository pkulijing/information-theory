"""习题推荐等级判定。

原书 p.xi 定义了两级推荐：老鼠（Especially recommended）与 ▷（Recommended）。
两者都画在正文左边距，但可得性完全不同：

- **▷** 在文本层降级为题号前的一个孤立点 → 由 exercises.py 直接读出
- **老鼠** 是矢量绘制，pdftotext 与 pdfimages 都无痕 → 只能看渲染像素

于是判定链只剩一步：**没有 ▷ 且左边距有墨，就是老鼠。**（C 标记不在边距里，
而在难度括号内，已由 exercises.py 解决，不参与这里的判别。）

判不出来时一律退到 NONE：漏标一道必做题，代价远小于把一道普通题误标成必做
而污染第 4 步的题源。
"""

from __future__ import annotations

from enum import StrEnum

#: 判定「边距有墨」的默认墨密度阈值。
#:
#: 取值来自对全书 79 道题的实测（150 DPI）：无标记恰为 0.0000（18 例）、
#: ▷ 稳定在 0.0087-0.0089（40 例）、老鼠 0.0250-0.0308（21 例），三类之间没有
#: 交叠样本。0.015 距无标记与 ▷ 均有余量、距老鼠有 2 倍余量。
#: **改渲染 DPI 必须重新校准** —— 墨密度随分辨率变化。
DEFAULT_MARGIN_INK_THRESHOLD = 0.015

#: 边距带相对题号锚点的水平范围（pt）。老鼠比 ▷ 宽，需留足。
_BAND_LEFT_PT = 30.0
_BAND_RIGHT_PT = 2.0
#: 纵向余量（pt），覆盖老鼠比文本行更高的部分。
_BAND_PAD_PT = 6.0


class Recommend(StrEnum):
    """推荐等级。取值会写进 exercises.json，改动即破坏下游。"""

    ESPECIALLY = "especially"
    RECOMMENDED = "recommended"
    NONE = "none"


def classify(
    has_triangle: bool,
    margin_ink: float | None,
    threshold: float = DEFAULT_MARGIN_INK_THRESHOLD,
) -> Recommend:
    """由「是否有 ▷」与「边距墨密度」定推荐等级。

    ▷ 优先：它本身就是边距墨迹，若再按墨迹判会把自己误升成老鼠。
    """
    if has_triangle:
        return Recommend.RECOMMENDED
    if margin_ink is not None and margin_ink >= threshold:
        return Recommend.ESPECIALLY
    return Recommend.NONE


def margin_rect_px(
    anchor_x0: float,
    anchor_y0: float,
    anchor_y1: float,
    dpi: float,
) -> tuple[int, int, int, int]:
    """题号锚点左侧的边距带，换算成像素矩形（半开区间）。"""
    scale = dpi / 72.0
    x0 = max(0, round((anchor_x0 - _BAND_LEFT_PT) * scale))
    x1 = max(x0, round((anchor_x0 - _BAND_RIGHT_PT) * scale))
    y0 = max(0, round((anchor_y0 - _BAND_PAD_PT) * scale))
    y1 = round((anchor_y1 + _BAND_PAD_PT) * scale)
    return x0, y0, x1, y1
