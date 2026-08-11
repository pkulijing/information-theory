"""PGM(P5) 解析与墨密度计算。

fixture 全部手工合成 —— 这一层不碰 book.pdf、不碰 poppler，
所以在任何机器上行为都一致（Constitution：环境是被测行为的输入，不是测试环境的属性）。
"""

import dataclasses

import pytest

from itila.corpus.pgm import Gray, ink_density, parse_pgm

WHITE = 255
BLACK = 0


def make_pgm(width: int, height: int, pixels: bytes, comment: str = "") -> bytes:
    """按 P5 规范拼一张图。comment 非空时插一行 # 注释，用于测试注释跳过。"""
    head = b"P5\n"
    if comment:
        head += b"# " + comment.encode() + b"\n"
    head += f"{width} {height}\n255\n".encode()
    return head + pixels


class TestParsePgm:
    def test_解析最小图(self):
        img = parse_pgm(make_pgm(2, 2, bytes([0, 64, 128, 255])))
        assert (img.width, img.height, img.maxval) == (2, 2, 255)
        assert img.data == bytes([0, 64, 128, 255])

    def test_跳过注释行(self):
        img = parse_pgm(make_pgm(2, 1, bytes([1, 2]), comment="pdftoppm"))
        assert (img.width, img.height) == (2, 1)
        assert img.data == bytes([1, 2])

    def test_头部跨多行空白(self):
        raw = b"P5\n3\n1\n255\n" + bytes([1, 2, 3])
        img = parse_pgm(raw)
        assert (img.width, img.height) == (3, 1)

    def test_非P5_抛异常(self):
        with pytest.raises(ValueError, match="P5"):
            parse_pgm(b"P2\n1 1\n255\n0")

    def test_数据长度不足_抛异常(self):
        with pytest.raises(ValueError, match="像素数"):
            parse_pgm(b"P5\n4 4\n255\n" + bytes([0, 0]))

    def test_像素按行主序索引(self):
        # 2x2：左上白 右上黑 / 左下黑 右下白
        img = parse_pgm(make_pgm(2, 2, bytes([WHITE, BLACK, BLACK, WHITE])))
        assert img.at(0, 0) == WHITE
        assert img.at(1, 0) == BLACK
        assert img.at(0, 1) == BLACK
        assert img.at(1, 1) == WHITE


class TestInkDensity:
    def test_全白为0(self):
        img = parse_pgm(make_pgm(4, 4, bytes([WHITE] * 16)))
        assert ink_density(img, 0, 0, 4, 4) == pytest.approx(0.0)

    def test_全黑为1(self):
        img = parse_pgm(make_pgm(4, 4, bytes([BLACK] * 16)))
        assert ink_density(img, 0, 0, 4, 4) == pytest.approx(1.0)

    def test_半黑约为半(self):
        img = parse_pgm(make_pgm(4, 4, bytes([BLACK] * 8 + [WHITE] * 8)))
        assert ink_density(img, 0, 0, 4, 4) == pytest.approx(0.5)

    def test_只统计矩形内(self):
        # 上半黑下半白，只取下半 → 0
        img = parse_pgm(make_pgm(4, 4, bytes([BLACK] * 8 + [WHITE] * 8)))
        assert ink_density(img, 0, 2, 4, 4) == pytest.approx(0.0)
        assert ink_density(img, 0, 0, 4, 2) == pytest.approx(1.0)

    def test_矩形越界被裁剪而非报错(self):
        img = parse_pgm(make_pgm(2, 2, bytes([BLACK] * 4)))
        assert ink_density(img, -5, -5, 100, 100) == pytest.approx(1.0)

    def test_空矩形为0(self):
        img = parse_pgm(make_pgm(2, 2, bytes([BLACK] * 4)))
        assert ink_density(img, 1, 1, 1, 1) == pytest.approx(0.0)


def test_Gray_是不可变值对象():
    img = Gray(width=1, height=1, maxval=255, data=b"\x00")
    with pytest.raises(dataclasses.FrozenInstanceError):
        img.width = 2  # type: ignore[misc]
