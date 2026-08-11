"""`pdftotext -bbox-layout` 词流解析，以及被版面打散的上标回捞。

为什么需要它：`-layout` 模式按视觉行重排文本，而习题的难度括号是**上标**
（基线比正文高约 4pt、字号更小），会被甩到相邻的输出行上。实测全书 418 道题里
有 84 道（约 20%）因此在扁平文本里读不到难度。上标在版面坐标上仍紧跟题号，
按「同一 x 邻域 + 基线略高」捞回即可，且捞回后拼出的字符串与正常形态完全一致，
可以直接交给 exercises.py 的同一套括号解析。
"""

from __future__ import annotations

import re
from dataclasses import dataclass

#: 上标相对正文基线的抬升范围（pt）。下界排除同基线的正文词，上界排除上一行。
_SUPERSCRIPT_DY = (0.5, 9.0)
#: 上标相对题号右缘的水平搜索窗（pt）。够放下 ``[3C, p.435]``，又不会够到正文。
_SUPERSCRIPT_DX = 60.0

_PAGE = re.compile(r"<page\b[^>]*>(.*?)</page>", re.DOTALL)
_WORD = re.compile(
    r'<word xMin="([\d.eE+-]+)" yMin="([\d.eE+-]+)" '
    r'xMax="([\d.eE+-]+)" yMax="([\d.eE+-]+)">(.*?)</word>',
    re.DOTALL,
)

_ENTITIES = {"&amp;": "&", "&lt;": "<", "&gt;": ">", "&quot;": '"', "&apos;": "'"}


@dataclass(frozen=True)
class Word:
    x0: float
    y0: float
    x1: float
    y1: float
    text: str


def _unescape(raw: str) -> str:
    for ent, ch in _ENTITIES.items():
        raw = raw.replace(ent, ch)
    return raw


def parse_bbox_pages(xml: str) -> list[str]:
    """把 bbox XML 切成逐页的原始片段。索引 0 对应 PDF 第 1 页。"""
    return _PAGE.findall(xml)


def words_of_page(page_xml: str) -> list[Word]:
    """取一页里的全部词，保持文档顺序。"""
    return [
        Word(
            x0=float(x0),
            y0=float(y0),
            x1=float(x1),
            y1=float(y1),
            text=_unescape(text),
        )
        for x0, y0, x1, y1, text in _WORD.findall(page_xml)
    ]


def join_superscript(words: list[Word], anchor: Word) -> str:
    """捞回紧跟 `anchor`（题号词）的上标，拼成形如 ``[2, p.17]`` 的字符串。

    无上标时返回空串。拼接前按 x 排序 —— XML 里的词序不保证按视觉左右。
    """
    dy_min, dy_max = _SUPERSCRIPT_DY

    band = [
        w
        for w in words
        if dy_min < (anchor.y0 - w.y0) < dy_max
        and anchor.x1 - 2.0 <= w.x0 <= anchor.x1 + _SUPERSCRIPT_DX
    ]
    if not band:
        return ""

    band.sort(key=lambda w: w.x0)
    return " ".join(w.text for w in band)
