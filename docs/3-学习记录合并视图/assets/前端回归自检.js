/* 前端交互的回归自检 —— 改过 `src/itila/view/template.py` 里的 JS 后必须重跑一遍。
 *
 * 为什么存在：43 条 Python 测试只覆盖到「生成什么 HTML」为止，这 190 行交互 JS
 * 一条自动化测试都没有（项目无前端测试栈）。而提交前 review 恰恰在这里挖出 6 个
 * 真 bug，且全是**静默失效** —— UI 自洽、不报错，只表现为「它自己乱跳」。
 *
 * 用法：
 *   1. uv run python -m itila.view.build 1
 *   2. 浏览器打开 build/view/ch1.html，视口 >900px
 *   3. F12 打开控制台，粘贴本文件全文，回车
 *   4. 看输出；带 [手工] 的两项需要按提示自己拖窗口
 */
(async function () {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const q = document.getElementById("q");
  const hits = document.getElementById("hits");
  const cols = [...document.querySelectorAll(".col")];
  const results = [];
  const check = (name, pass, detail) => {
    results.push({ name, pass, detail });
    console.log(`${pass ? "✅" : "❌"} ${name}` + (detail ? `  — ${detail}` : ""));
  };

  const clearSearch = async () => {
    q.value = "";
    q.dispatchEvent(new Event("input"));
    await sleep(300);
  };

  // ── 1. anchor 全页唯一（防：目录点击跨栏跳错）────────────────────
  const ids = [...document.querySelectorAll("[id]")].map((e) => e.id);
  const dup = ids.filter((v, i) => ids.indexOf(v) !== i);
  check("anchor 全页唯一", dup.length === 0, dup.length ? `重复：${dup}` : `${ids.length} 个 id`);

  // ── 2. 每个目录链接都解析到本栏内（防：跨栏跳转）──────────────
  let broken = [];
  cols.forEach((col) => {
    col.querySelectorAll(".toc a").forEach((a) => {
      const t = col.querySelector(`[id="${CSS.escape(a.dataset.anchor)}"]`);
      if (!t) broken.push([col.dataset.key, a.dataset.anchor]);
    });
  });
  const tocTotal = document.querySelectorAll(".toc a").length;
  check("目录链接全部指向本栏", broken.length === 0, `${tocTotal} 条，失效 ${broken.length}`);

  // ── 3. 搜索高亮不破坏 MathML ───────────────────────────────────
  const mathBefore = document.querySelectorAll("math").length;
  q.value = "Hamming";
  q.dispatchEvent(new Event("input"));
  await sleep(400);
  const marked = document.querySelectorAll("mark").length;
  const mathInMark = document.querySelectorAll("mark math").length;
  check("搜索有命中", marked > 0, `${marked} 处`);
  check("高亮未侵入 MathML", mathInMark === 0, `mark 内 math: ${mathInMark}`);
  await clearSearch();
  check(
    "清除后 MathML 无损",
    document.querySelectorAll("mark").length === 0 &&
      document.querySelectorAll("math").length === mathBefore,
    `math ${mathBefore} → ${document.querySelectorAll("math").length}`,
  );

  // ── 4. 关掉的栏也要被搜到（防：静默漏搜附录里的 PLAN / SUMMARY）──
  const appendix = cols.find((c) => c.dataset.key === "APPENDIX");
  if (appendix) {
    const wasHidden = appendix.hidden;
    appendix.hidden = true;
    q.value = "DEVTREE";
    q.dispatchEvent(new Event("input"));
    await sleep(400);
    check(
      "隐藏的栏也参与搜索",
      appendix.querySelectorAll("mark").length > 0,
      `附录内命中 ${appendix.querySelectorAll("mark").length} 处`,
    );
    check("命中所在的栏被自动展开", !appendix.hidden);
    await clearSearch();
    appendix.hidden = wasHidden;
  }

  // ── 5. debounce 未到期就按 Enter，必须用新词而非陈旧命中 ────────
  q.value = "code";
  q.dispatchEvent(new Event("input"));
  await sleep(400);
  const oldCount = document.querySelectorAll("mark").length;
  q.value = "codeword";
  q.dispatchEvent(new Event("input")); // 重排 180ms debounce
  await sleep(80); // 故意不等它到期
  q.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", bubbles: true, cancelable: true }));
  await sleep(60);
  const rightAfter = document.querySelectorAll("mark").length;
  await sleep(400); // 让任何 pending 的 search 跑完
  const settled = document.querySelectorAll("mark").length;
  check(
    "Enter 抢在 debounce 前不用陈旧命中",
    rightAfter === settled && rightAfter !== oldCount,
    `旧词 ${oldCount} → 回车后 ${rightAfter} → 落定 ${settled}`,
  );
  check(
    "高亮的是新搜索词",
    (document.querySelector("mark.on") || {}).textContent === "codeword",
    `实得 ${(document.querySelector("mark.on") || {}).textContent}`,
  );
  await clearSearch();

  // ── 6. IME 组字期间不触发全页搜索 ──────────────────────────────
  q.dispatchEvent(new CompositionEvent("compositionstart", { bubbles: true }));
  q.value = "shang";
  q.dispatchEvent(new Event("input"));
  await sleep(400); // 远超 debounce
  check("组字期间不搜索", document.querySelectorAll("mark").length === 0);
  q.value = "上";
  q.dispatchEvent(new CompositionEvent("compositionend", { bubbles: true }));
  await sleep(400);
  check("上屏后正常搜索", document.querySelectorAll("mark").length > 0, hits.textContent);
  await clearSearch();

  // ── 7. --topH 跟随顶栏实际高度（防：栏底被 overflow:hidden 裁掉）──
  q.value = "的";
  q.dispatchEvent(new Event("input"));
  await sleep(500);
  const topEl = document.getElementById("top");
  check(
    "--topH 跟随顶栏换行",
    getComputedStyle(document.documentElement).getPropertyValue("--topH").trim() ===
      topEl.offsetHeight + "px",
    `变量 ${getComputedStyle(document.documentElement).getPropertyValue("--topH").trim()} vs 实际 ${topEl.offsetHeight}px`,
  );
  await clearSearch();

  // ── 8. 单元联动只动带单元标记的栏 ──────────────────────────────
  const unitChip = document.querySelector('.chip.unit[data-unit="C"]');
  if (unitChip) {
    unitChip.click();
    await sleep(300);
    const withUnit = cols.filter((c) => c.querySelectorAll("[data-unit]").length > 0);
    const without = cols.filter((c) => c.querySelectorAll("[data-unit]").length === 0);
    check("带单元标记的栏已滚动", withUnit.every((c) => c.querySelector(".body").scrollTop > 0));
    check(
      "不带单元标记的栏显式说明而非假装联动",
      without.every((c) => c.querySelector(".n").textContent === "不按单元切分"),
    );
    unitChip.click();
  }

  // ── 9. 换单元时旧的待滚目标必须作废（防：切栏被拽回上一个单元）────
  // 只在窄屏有意义：宽屏下 scrollTo_ 直接滚、根本不产生 _pending，此时断言恒真，
  // 是个假绿。宁可显式报跳过 —— 静默跳过比报红更危险。
  const unitChips = [...document.querySelectorAll(".chip.unit")];
  if (unitChips.length >= 2 && matchMedia("(max-width:900px)").matches) {
    unitChips[0].click();
    await sleep(200);
    const stale = unitChips[0].dataset.unit;
    unitChips[1].click();
    await sleep(200);
    check(
      "换单元后旧的待滚目标已作废",
      cols.every((c) => !c._pending || c._pending !== c.querySelector(`[data-unit="${stale}"]`)),
      `残留指向单元 ${stale} 的 pending 会让切栏跳回上一个单元`,
    );
    unitChips[1].click();
  } else if (unitChips.length >= 2) {
    console.log("⏭  换单元后待滚目标作废 —— 跳过：本项需窄屏（<900px），宽屏不产生 pending");
  }

  // ── 10. F3 与 Enter 走同一条防陈旧路径 ─────────────────────────
  q.value = "code";
  q.dispatchEvent(new Event("input"));
  await sleep(400);
  const beforeF3 = document.querySelectorAll("mark").length;
  q.value = "codeword";
  q.dispatchEvent(new Event("input"));
  await sleep(80);
  dispatchEvent(new KeyboardEvent("keydown", { key: "F3", bubbles: true, cancelable: true }));
  await sleep(60);
  const afterF3 = document.querySelectorAll("mark").length;
  await sleep(400);
  check(
    "F3 也不用陈旧命中",
    afterF3 === document.querySelectorAll("mark").length && afterF3 !== beforeF3,
    `旧词 ${beforeF3} → F3 后 ${afterF3} → 落定 ${document.querySelectorAll("mark").length}`,
  );
  await clearSearch();

  const failed = results.filter((r) => !r.pass);
  console.log(
    `\n${failed.length ? "❌" : "✅"} 自动项 ${results.length - failed.length}/${results.length} 通过` +
      (failed.length ? `：${failed.map((f) => f.name).join("、")}` : ""),
  );
  console.log(
    "\n[手工] 还有两项脚本测不了，请自己拖窗口验：\n" +
      "  A. 宽屏关掉「预览」「拷问」→ 拖窄到 <900px → 再拖回 >900px：\n" +
      "     这两栏必须仍然关着，且「附录」不许自己冒出来。\n" +
      "  B. 拖窄到 <900px → 点顶栏单元「C」→ 切到「拷问」标签：\n" +
      "     它必须已经停在单元 C，而不是文档顶部。",
  );
  return results;
})();
