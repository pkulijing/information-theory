"""标题锚点与「单元」标记的提取。

跨栏联动的起点：`PREVIEW.md` 与 `INTERROGATION.md` 的小节标题里带「单元 A/B/C/D」
字样，由 `extract_unit` 直接取出。

`RESTATE.md` 不带这个字样 —— 它写作「1.1 / 1.2 / 1.3 / 1.4」，那是**第几个单元**
的编号而非书的节号（第 1 章里「1.3 编码举例：Hamming Code」对应的其实是书的
1.2 节）。它由 `build._align_units_by_order` 按**次序**对齐，依据是项目 `CLAUDE.md`
规定的配对关系，不是猜。
"""

import re
import unicodedata
from dataclasses import dataclass

# 「单元 A」「单元C」都要认；后面跟中文、括号或空白皆可。
# 后置断言挡掉「单元 Hamming」这类把首字母误当单元号的情况。
_UNIT_RE = re.compile(r"单元\s*([A-Z])(?![A-Za-z])")

# URL fragment 里不安全、或会被 CSS 选择器误解的字符。中文保留 —— 现代浏览器
# 的 fragment 支持 UTF-8，音译或哈希反而让锚点不可读。
_UNSAFE_RE = re.compile(r'[\s/?&#"\'<>:;,.()（）\[\]{}%+=@!$*|\\^`~]+')


@dataclass(frozen=True)
class Heading:
    """一条目录项。`unit` 为 None 表示该标题不参与跨栏联动。"""

    level: int
    text: str
    anchor: str
    unit: str | None


def extract_unit(title: str) -> str | None:
    """从标题里取出单元号；没有则 None。"""
    m = _UNIT_RE.search(title)
    return m.group(1) if m else None


def slugify(title: str, seen: dict[str, int] | None = None) -> str:
    """把标题变成稳定、唯一、可读的 anchor。

    `seen` 传入同一个 dict 时会为重名标题追加序号 —— 「小结」在一份拷问记录里
    会出现四五次，不去重的话目录点击只会永远跳到第一个。
    """
    s = unicodedata.normalize("NFKC", title).strip()
    s = _UNSAFE_RE.sub("-", s).strip("-")
    if not s:
        s = "节"
    if seen is None:
        return s
    n = seen.get(s, 0) + 1
    seen[s] = n
    return s if n == 1 else f"{s}-{n}"
