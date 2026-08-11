"""poppler 命令行的薄封装 —— 本包里唯一起子进程的地方。

刻意把它隔离成一层：其余模块只吃字符串 / 字节，于是单测可以用极小的合成
fixture 覆盖全部分支，既不依赖 book.pdf（它不在 git 里），也不依赖本机装没装
poppler。这正是「环境是被测行为的输入，不是测试环境的属性」的落地方式。
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

#: Homebrew 在 Apple Silicon 上的默认前缀。PATH 里找不到时兜底。
_FALLBACK_DIRS = ("/opt/homebrew/bin", "/usr/local/bin")


class PopplerNotFound(Exception):
    """poppler 未安装。安装：``brew install poppler``。"""


def find_binary(name: str) -> str:
    """定位 poppler 可执行文件。优先 PATH，其次常见 Homebrew 前缀。"""
    found = shutil.which(name)
    if found:
        return found
    for directory in _FALLBACK_DIRS:
        candidate = Path(directory) / name
        if candidate.is_file():
            return str(candidate)
    raise PopplerNotFound(f"找不到 {name}，请先安装 poppler（brew install poppler）")


def _run(args: list[str]) -> bytes:
    proc = subprocess.run(args, capture_output=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(
            f"{args[0]} 失败（exit {proc.returncode}）：{proc.stderr.decode()[:400]}"
        )
    return proc.stdout


def pdftotext_layout(pdf: Path) -> str:
    """整本导出为保留版面的文本，页间以换页符分隔。"""
    return _run([find_binary("pdftotext"), "-layout", str(pdf), "-"]).decode("utf-8", "replace")


def pdftotext_bbox_layout(pdf: Path) -> str:
    """整本导出为带词级坐标的 XML。用于捞回被版面打散的上标。"""
    return _run([find_binary("pdftotext"), "-bbox-layout", str(pdf), "-"]).decode(
        "utf-8", "replace"
    )


def pdftoppm_gray(pdf: Path, page: int, dpi: int) -> bytes:
    """把单页渲染成灰度 PGM(P5) 字节流。"""
    return _run(
        [
            find_binary("pdftoppm"),
            "-gray",
            "-r",
            str(dpi),
            "-f",
            str(page),
            "-l",
            str(page),
            str(pdf),
        ]
    )
