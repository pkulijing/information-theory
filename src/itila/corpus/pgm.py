"""极简 PGM(P5) 二进制灰度图解析与墨密度度量。

只覆盖 `pdftoppm -gray` 产出的那一种形态，不追求通用性 —— 目的是在
不引入 pillow 的前提下，判断页面左边距某个矩形里有没有墨。

约定：像素值 0 = 全黑，maxval = 全白（PGM 规范如此）；
本模块对外一律用「墨密度」表述，0 = 全白、1 = 全黑，与直觉一致。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Gray:
    """一张 8bit 灰度位图。`data` 按行主序，长度为 width * height。"""

    width: int
    height: int
    maxval: int
    data: bytes

    def at(self, x: int, y: int) -> int:
        return self.data[y * self.width + x]


def _read_token(raw: bytes, pos: int) -> tuple[bytes, int]:
    """读一个 PGM header token，跳过空白与 # 注释行。返回 (token, 新位置)。"""
    while pos < len(raw):
        ch = raw[pos : pos + 1]
        if ch.isspace():
            pos += 1
        elif ch == b"#":
            while pos < len(raw) and raw[pos : pos + 1] != b"\n":
                pos += 1
        else:
            break
    start = pos
    while pos < len(raw) and not raw[pos : pos + 1].isspace():
        pos += 1
    return raw[start:pos], pos


def parse_pgm(raw: bytes) -> Gray:
    """解析 P5 二进制 PGM。头部之后恰好一个空白字符，其余全是像素。"""
    magic, pos = _read_token(raw, 0)
    if magic != b"P5":
        raise ValueError(f"只支持 P5 二进制 PGM，实际 magic 为 {magic!r}")

    width_tok, pos = _read_token(raw, pos)
    height_tok, pos = _read_token(raw, pos)
    maxval_tok, pos = _read_token(raw, pos)
    width, height, maxval = int(width_tok), int(height_tok), int(maxval_tok)
    if maxval > 255:
        raise ValueError(f"不支持 16bit PGM（maxval={maxval}）")

    data = raw[pos + 1 :]  # header 与像素之间恰好一个空白字符
    expected = width * height
    if len(data) < expected:
        raise ValueError(f"像素数不足：期望 {expected}，实际 {len(data)}")

    return Gray(width=width, height=height, maxval=maxval, data=data[:expected])


def _clip(img: Gray, x0: int, y0: int, x1: int, y1: int) -> tuple[int, int, int, int]:
    return (
        max(0, min(x0, img.width)),
        max(0, min(y0, img.height)),
        max(0, min(x1, img.width)),
        max(0, min(y1, img.height)),
    )


def ink_density(img: Gray, x0: int, y0: int, x1: int, y1: int) -> float:
    """矩形 [x0,x1) x [y0,y1) 内的平均墨密度。越界自动裁剪，空矩形返回 0。"""
    x0, y0, x1, y1 = _clip(img, x0, y0, x1, y1)
    if x1 <= x0 or y1 <= y0:
        return 0.0

    total = 0
    for y in range(y0, y1):
        row = img.data[y * img.width + x0 : y * img.width + x1]
        total += img.maxval * len(row) - sum(row)

    return total / (img.maxval * (x1 - x0) * (y1 - y0))
