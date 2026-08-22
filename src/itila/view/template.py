"""单页 HTML 骨架：CSS 与 JS 全部内联，产物零外部请求。

零外部请求不是洁癖：产物既要能离线打开，也要能直接发成 Artifact（那里的 CSP
会 block 一切 CDN）。数学已在 Python 端转成 MathML，所以这里连数学库都不需要。
"""

from string import Template

# 每栏一个色相，用于栏头色条与目录高亮。顺序对应 chapter.COLUMN_ORDER。
COLUMN_HUES = {
    "PREVIEW": "38",
    "RESTATE": "150",
    "INTERROGATION": "5",
    "EXERCISES": "215",
    "APPENDIX": "265",
}

_CSS = r"""
:root{
  --bg:#faf9f7; --panel:#fff; --ink:#22201d; --ink-dim:#6b6560; --line:#e4e0da;
  --accent:#8a5a2b; --mark:#ffe9a8; --mark-on:#ffb01f; --shadow:0 1px 2px rgba(0,0,0,.05);
  --code-bg:#f3f1ed;
}
:root:not([data-theme="light"]){ @media (prefers-color-scheme:dark){
  --bg:#16181c; --panel:#1d2026; --ink:#e6e3de; --ink-dim:#96908a; --line:#2f343c;
  --accent:#d3a06a; --mark:#5c4a12; --mark-on:#b8860b; --shadow:0 1px 2px rgba(0,0,0,.4);
  --code-bg:#252930;
}}
:root[data-theme="dark"]{
  --bg:#16181c; --panel:#1d2026; --ink:#e6e3de; --ink-dim:#96908a; --line:#2f343c;
  --accent:#d3a06a; --mark:#5c4a12; --mark-on:#b8860b; --shadow:0 1px 2px rgba(0,0,0,.4);
  --code-bg:#252930;
}
*{box-sizing:border-box}
html,body{height:100%;margin:0}
body{
  background:var(--bg); color:var(--ink); overflow:hidden;
  font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  font-size:15px; line-height:1.85; -webkit-font-smoothing:antialiased;
}
math{font-family:"STIX Two Math","Latin Modern Math","Cambria Math",serif; font-size:1.05em}
math[display="block"]{display:block;margin:1em 0;overflow-x:auto;overflow-y:hidden}

/* ── 顶栏 ───────────────────────────────────────────── */
#top{
  display:flex; align-items:center; gap:14px; flex-wrap:wrap;
  padding:9px 16px; background:var(--panel); border-bottom:1px solid var(--line);
  box-shadow:var(--shadow); position:relative; z-index:20;
}
#title{font-weight:600;font-size:15px;white-space:nowrap}
#title small{color:var(--ink-dim);font-weight:400;margin-left:8px;font-size:12px}
.grow{flex:1}
#search{
  display:flex;align-items:center;gap:7px;background:var(--bg);
  border:1px solid var(--line);border-radius:7px;padding:4px 10px;min-width:270px;
}
#search:focus-within{border-color:var(--accent)}
#q{border:0;background:none;color:var(--ink);font:inherit;font-size:13px;outline:0;flex:1;min-width:80px}
#hits{color:var(--ink-dim);font-size:12px;font-variant-numeric:tabular-nums;white-space:nowrap}
#search button{
  border:0;background:none;color:var(--ink-dim);cursor:pointer;font-size:13px;
  padding:1px 5px;border-radius:4px;line-height:1
}
#search button:hover{background:var(--line);color:var(--ink)}
.chip{
  border:1px solid var(--line); background:var(--bg); color:var(--ink-dim);
  border-radius:999px; padding:3px 12px; font-size:12.5px; cursor:pointer;
  font-family:inherit; white-space:nowrap; transition:all .12s;
}
.chip:hover{border-color:var(--accent)}
.chip[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);
  color:var(--panel);font-weight:500}
.chip[aria-pressed="true"].unit{background:var(--ink);border-color:var(--ink);color:var(--panel)}
#units{display:flex;gap:5px;align-items:center}
#units b{font-size:11.5px;color:var(--ink-dim);font-weight:500;margin-right:2px}

/* ── 分栏 ───────────────────────────────────────────── */
#cols{display:flex;height:calc(100% - var(--topH,49px));align-items:stretch}
.col{
  flex:1 1 0; min-width:0; display:flex; flex-direction:column;
  border-right:1px solid var(--line); background:var(--panel);
}
.col:last-child{border-right:0}
.col[hidden]{display:none}
.col-head{
  padding:8px 16px 7px; border-bottom:1px solid var(--line);
  border-top:3px solid hsl(var(--hue) 62% 52%); background:var(--panel);
  display:flex; align-items:baseline; gap:9px; flex-wrap:wrap;
}
.col-head b{font-size:13.5px;font-weight:600}
.col-head span{font-size:11px;color:var(--ink-dim)}
.col-head .n{margin-left:auto;font-size:11px;color:var(--ink-dim);font-variant-numeric:tabular-nums}
.toc-btn{
  border:0;background:none;color:var(--ink-dim);cursor:pointer;font:inherit;
  font-size:11.5px;padding:1px 6px;border-radius:4px
}
.toc-btn:hover{background:var(--code-bg);color:var(--ink)}
.toc{
  display:none; max-height:38vh; overflow-y:auto; padding:8px 12px 10px;
  border-bottom:1px solid var(--line); background:var(--bg); font-size:12.5px;
}
.toc.open{display:block}
.toc a{display:block;color:var(--ink-dim);text-decoration:none;padding:2.5px 6px;border-radius:4px;line-height:1.5}
.toc a:hover{background:var(--code-bg);color:var(--ink)}
.toc a.l3{padding-left:20px;font-size:12px;opacity:.82}
.body{flex:1;overflow-y:auto;padding:20px 22px 55vh;scroll-behavior:smooth}
.empty{color:var(--ink-dim);font-size:13.5px;padding:36px 8px;text-align:center;line-height:2}

/* ── 正文排版 ───────────────────────────────────────── */
.body>:first-child{margin-top:0}
.body h1{font-size:19px;margin:0 0 14px;padding-bottom:9px;border-bottom:2px solid var(--line)}
.body h2{font-size:16.5px;margin:32px 0 12px;padding-top:12px;border-top:1px solid var(--line);scroll-margin-top:8px}
.body h3{font-size:14.5px;margin:22px 0 9px;color:var(--accent);scroll-margin-top:8px}
.body h4{font-size:13.5px;margin:16px 0 7px}
.body p{margin:.75em 0}
.body ul,.body ol{padding-left:1.5em;margin:.7em 0}
.body li{margin:.3em 0}
.body blockquote{
  margin:1em 0; padding:.6em 1em; border-left:3px solid var(--line);
  background:var(--bg); color:var(--ink-dim); border-radius:0 5px 5px 0;
}
.body blockquote p{margin:.4em 0}
.body code{background:var(--code-bg);padding:.12em .4em;border-radius:4px;font-size:.87em;
  font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
.body pre{background:var(--code-bg);padding:11px 14px;border-radius:7px;overflow-x:auto;font-size:12.5px}
.body pre code{background:none;padding:0}
.body table{border-collapse:collapse;margin:1em 0;font-size:13px;display:block;overflow-x:auto;max-width:100%}
/* min-width 是必需的：栏宽只有屏幕的 1/4，没有下限时浏览器会把「概念 3」这类
   短标签列压到一字宽、竖着排下来。宁可横向滚动也不要竖排。 */
.body th,.body td{border:1px solid var(--line);padding:6px 10px;text-align:left;
  vertical-align:top;min-width:4.2em}
.body th{background:var(--bg);font-weight:600}
.body tr:nth-child(even) td{background:color-mix(in srgb,var(--bg) 45%,transparent)}
.body hr{border:0;border-top:1px solid var(--line);margin:2em 0}
.body h2.ap-sep{
  margin-top:40px; border-top:2px solid var(--accent); color:var(--accent);
  font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:14px;
}
.body>h2.ap-sep:first-child{margin-top:0}
.body a{color:var(--accent)}
.body img{max-width:100%;height:auto}
.math-error{background:#ff000018;color:#c33;border:1px solid #c334}

mark{background:var(--mark);color:inherit;border-radius:2px;padding:0 1px}
mark.on{background:var(--mark-on);color:#000;box-shadow:0 0 0 2px var(--mark-on)}
.flash{animation:flash 1.1s ease-out}
@keyframes flash{from{background:var(--mark)}to{background:transparent}}

/* ── 窄屏：分栏降级成标签页 ─────────────────────────── */
@media (max-width:900px){
  body{font-size:14.5px}
  #cols{display:block;height:calc(100% - var(--topH,49px));overflow:hidden}
  .col{height:100%;border-right:0}
  .col:not(.active){display:none}
  #top{padding:7px 11px;gap:9px}
  #search{min-width:0;flex:1}
  .body{padding:16px 15px 55vh}
}
"""

_JS = r"""
(function(){
'use strict';
var root=document.documentElement, cols=[].slice.call(document.querySelectorAll('.col'));
var q=document.getElementById('q'), hits=document.getElementById('hits');

/* 顶栏高度写进 CSS 变量：顶栏会换行，写死高度在窄屏上会切掉一截正文。 */
function topH(){ root.style.setProperty('--topH', document.getElementById('top').offsetHeight+'px'); }
topH();
/* 只听 resize 不够：#top 是 flex-wrap 的，搜索时 #hits 从空变成「共 1284 处」会
   把它撑到两行，高度变了却没有 resize 事件 —— --topH 就此陈旧，#cols 高出视口，
   每栏底部有一截被 body 的 overflow:hidden 裁掉且滚不到。 */
if(window.ResizeObserver) new ResizeObserver(topH).observe(document.getElementById('top'));
addEventListener('resize', topH);

/* ── 主题 ── */
var TK='itila-view-theme', saved=localStorage.getItem(TK);
if(saved) root.dataset.theme=saved;
document.getElementById('theme').onclick=function(){
  var cur=root.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');
  var next=cur==='dark'?'light':'dark';
  root.dataset.theme=next; localStorage.setItem(TK,next);
};

/* ── 栏开关 ──
   窄屏是标签页（单选），宽屏是开关（多选，至少留一栏）。 */
function narrow(){ return matchMedia('(max-width:900px)').matches; }
function setCol(key,on){
  var col=cols.filter(function(c){return c.dataset.key===key})[0];
  if(!col) return;
  if(narrow()){
    cols.forEach(function(c){ c.classList.toggle('active', c===col); c.hidden=false; });
    keepVisibleInWide(col);
    flushPending(col);
  }else{
    var vis=cols.filter(function(c){return !c.hidden});
    if(!on && vis.length<=1) return;           /* 不许把最后一栏也关掉 */
    col.hidden=!on;
  }
  syncChips();
}
function syncChips(){
  cols.forEach(function(c){
    var chip=document.querySelector('.chip.colsw[data-key="'+c.dataset.key+'"]');
    if(chip) chip.setAttribute('aria-pressed', narrow()? String(c.classList.contains('active')) : String(!c.hidden));
  });
}
[].forEach.call(document.querySelectorAll('.chip.colsw'), function(chip){
  chip.onclick=function(){ setCol(chip.dataset.key, chip.getAttribute('aria-pressed')!=='true'); };
});
/* 宽屏用 hidden、窄屏用 .active，是两套可见性语义。跨过 900px 时必须把宽屏那
   套**存起来再恢复**：只清不存的话，缩一下窗口再拉回来，用户关掉的栏会全部自
   己回来，连从没打开过的附录栏也会冒出来，而 chip 状态还是自洽的，看不出是 bug。 */
var wideHidden=null;
/* 快照必须吸收窄屏期间的选择：附录栏初始就是 hidden 的，而窄屏搜索命中附录是
   高频路径（PLAN 与 SUMMARY 都在里面）。不吸收的话，用户在窄屏读着附录、一拉宽
   窗口那一栏就凭空消失，而 #hits 还显示着「3 / 12」—— 看起来像搜索坏了。 */
function keepVisibleInWide(col){
  if(wideHidden===null) return;
  var i=cols.indexOf(col);
  if(i>=0) wideHidden[i]=false;
}
function layout(){
  clearPending();          /* 跨模式切换后，上个模式攒下的待滚目标一律作废 */
  if(narrow()){
    if(wideHidden===null) wideHidden=cols.map(function(c){ return c.hidden; });
    cols.forEach(function(c){ c.hidden=false; });
    if(!cols.some(function(c){return c.classList.contains('active')})){
      var first=cols.filter(function(c){return c.dataset.has==='1'})[0]||cols[0];
      first.classList.add('active');
    }
  }else{
    if(wideHidden!==null){
      cols.forEach(function(c,i){ c.hidden=wideHidden[i]; });
      wideHidden=null;
    }
    cols.forEach(function(c){ c.classList.remove('active'); });
  }
  syncChips();
}
layout(); addEventListener('resize', layout);

/* 窄屏下非当前 tab 的栏是 display:none，对它调 scrollIntoView 是 no-op（offsetWidth
   为 0，flash 也不会播），切过去只会停在原位。故记下待滚目标，等它成为 active 再补。 */
function scrollTo_(col, t){
  if(narrow() && !col.classList.contains('active')){ col._pending=t; return; }
  t.scrollIntoView({block:'start'});
  t.classList.remove('flash'); void t.offsetWidth; t.classList.add('flash');
}
/* 待滚目标必须能失效，否则它会跨越模式切换、跨越搜索一直活着：点过单元 C 再点
   单元 D（某些栏有 C 无 D），切到那栏时会被拽回 C，与顶栏高亮着的 D 自相矛盾。 */
function clearPending(){ cols.forEach(function(c){ c._pending=null; }); }
function flushPending(col){
  var t=col._pending;
  if(!t) return;
  requestAnimationFrame(function(){
    /* 这一帧里又被切走了就把请求留着，别静默吞掉 */
    if(narrow() && !col.classList.contains('active')) return;
    col._pending=null;
    t.scrollIntoView({block:'start'});
    t.classList.remove('flash'); void t.offsetWidth; t.classList.add('flash');
  });
}

/* ── 目录抽屉 ── */
[].forEach.call(document.querySelectorAll('.toc-btn'), function(b){
  b.onclick=function(){ document.getElementById(b.dataset.toc).classList.toggle('open'); };
});
[].forEach.call(document.querySelectorAll('.toc a'), function(a){
  a.onclick=function(e){
    e.preventDefault();
    /* 在本栏内查而非 getElementById：anchor 已全页去重，但栏内查找让「目录只跳
       本栏」成为结构保证，不依赖去重逻辑始终正确。 */
    var col=a.closest('.col'), t=col && col.querySelector('[id="'+CSS.escape(a.dataset.anchor)+'"]');
    if(t) scrollTo_(col, t);
  };
});

/* ── 单元联动 ──
   预览与拷问自带「单元 X」标记；闭卷复述不带，但它的小节与单元按序一一对应
   （项目 CLAUDE.md 规定的配对关系），由 build.py 的 _align_units_by_order 在
   生成时挂上 data-unit。习题栏例外：它按题号切，而单元与题号是多对多的
   —— 单元 C 与 D 都回顾 Ex 1.2，单元 D 还提到一道没做的题 —— 没有可靠映射，
   故不跳，并在栏头明说。 */
[].forEach.call(document.querySelectorAll('.chip.unit'), function(chip){
  chip.onclick=function(){
    var u=chip.dataset.unit, on=chip.getAttribute('aria-pressed')==='true';
    [].forEach.call(document.querySelectorAll('.chip.unit'),function(c){c.setAttribute('aria-pressed','false')});
    if(on) return;
    chip.setAttribute('aria-pressed','true');
    clearPending();        /* 换了单元，上一个单元攒下的待滚目标全部作废 */
    cols.forEach(function(c){
      var badge=c.querySelector('.n');
      var t=c.querySelector('[data-unit="'+u+'"]');
      if(t){
        if(badge) badge.textContent=badge.dataset.base||'';
        if(c.hidden) return;
        scrollTo_(c, t);
      }else if(c.querySelectorAll('[data-unit]').length===0 && badge){
        badge.textContent='按题号切分';   /* 单元与题号多对多，硬猜映射会跳错位置 */
      }
    });
  };
});

/* ── 跨栏搜索 ──
   这是本视图相对通用编辑器唯一不可替代的能力：四份文件同时命中、各自定位。
   高亮走 TextNode 切分而非 innerHTML 重写 —— 后者会把 MathML 重新解析成
   HTML 命名空间，公式当场变成一串裸字母。 */
var marks=[], cur=-1, lastNeedle=null;
function clearMarks(){
  marks.forEach(function(m){
    var p=m.parentNode; if(!p) return;
    p.replaceChild(document.createTextNode(m.textContent), m); p.normalize();
  });
  marks=[]; cur=-1;
}
function walk(rootEl, needle){
  var w=document.createTreeWalker(rootEl, NodeFilter.SHOW_TEXT, {acceptNode:function(n){
    if(!n.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
    for(var p=n.parentNode;p&&p!==rootEl;p=p.parentNode){
      var t=(p.nodeName||'').toLowerCase();
      if(t==='math'||t==='script'||t==='style'||t==='mark') return NodeFilter.FILTER_REJECT;
    }
    return NodeFilter.FILTER_ACCEPT;
  }});
  var nodes=[], n;
  while((n=w.nextNode())) nodes.push(n);
  var found=0;
  nodes.forEach(function(node){
    var txt=node.nodeValue, low=txt.toLowerCase();
    /* 下标在 low 上求、切片在 txt 上做，只有长度守恒时才对齐。极少数字符不守恒
       （'İ'.toLowerCase() 长 2），一旦发生，其后所有下标整体错位，会把这个文本
       节点切碎重组，而 clearMarks 的 normalize() 会把错位结果永久合并回去 ——
       正文被就地改坏且清除搜索也回不来。宁可退化成大小写敏感。 */
    if(low.length!==txt.length) low=txt;
    var i=low.indexOf(needle), at=0;
    if(i<0) return;
    var frag=document.createDocumentFragment();
    while(i>=0){
      if(i>at) frag.appendChild(document.createTextNode(txt.slice(at,i)));
      var m=document.createElement('mark');
      m.textContent=txt.slice(i,i+needle.length);
      frag.appendChild(m); marks.push(m); found++;
      at=i+needle.length; i=low.indexOf(needle,at);
    }
    if(at<txt.length) frag.appendChild(document.createTextNode(txt.slice(at)));
    node.parentNode.replaceChild(frag,node);
  });
  return found;
}
function search(){
  clearMarks();
  var needle=q.value.trim().toLowerCase();
  lastNeedle=needle;
  cols.forEach(function(c){
    var badge=c.querySelector('.n');
    if(badge) badge.textContent=badge.dataset.base||'';
  });
  if(needle.length<1){ hits.textContent=''; return; }
  var total=0;
  /* 关掉的栏也要搜：附录里装着 PLAN 与 SUMMARY，静默漏搜会让人以为「没有」，
     而 step() 已经会在跳转时把命中所在的栏调出来。 */
  cols.forEach(function(c){
    var n=walk(c.querySelector('.body'), needle);
    total+=n;
    var badge=c.querySelector('.n');
    if(badge) badge.textContent=n? n+' 处':'—';
  });
  hits.textContent = total? '共 '+total+' 处':'无命中';
  if(total){ cur=-1; step(1); }
}
function step(d){
  if(!marks.length) return;
  if(cur>=0 && marks[cur]) marks[cur].classList.remove('on');
  cur=(cur+d+marks.length)%marks.length;
  var m=marks[cur];
  /* 命中可能落在被关掉的栏里（窄屏标签页尤其常见），先把那一栏调出来 */
  var col=m.closest('.col');
  if(col){
    if(narrow()){
      /* 这条路径绕过 setCol，所以那两件事得自己做：作废待滚目标（否则切过去会被
         拽到很久以前点的单元），以及把「窄屏里读过它」记进宽屏快照。 */
      cols.forEach(function(c){ c.classList.toggle('active', c===col); });
      clearPending(); keepVisibleInWide(col); syncChips();
    } else if(col.hidden){ col.hidden=false; syncChips(); }
  }
  m.classList.add('on');
  m.scrollIntoView({block:'center'});
  hits.textContent=(cur+1)+' / '+marks.length;
}
var timer, composing=false;
function schedule(){ clearTimeout(timer); timer=setTimeout(search,180); }
/* 中文是本仓库的主要搜索语言，而 IME 组字期间浏览器会持续派发 input 事件。不挡
   住的话，一个「上下文」要跑四五次全页 DOM 重写（这页有 965 个 MathML），候选框
   跟着卡顿，hits 还会反复闪「无命中」—— 拼音本身当然搜不到东西。 */
/* 组字开始时也要撤掉 timer：切 IME 之前那一击留下的 debounce 若在组字期到期，
   会带着「MacKay de」这样含预编辑文本的半成品串跑一次全页搜索。 */
q.addEventListener('compositionstart', function(){ composing=true; clearTimeout(timer); });
q.addEventListener('compositionend', function(){ composing=false; schedule(); });
q.oninput=function(){ if(composing) return; schedule(); };
/* 「打完立刻回车」是正常节奏，而 debounce 还有 180ms 没到。不校验 needle 就会拿
   上一次搜索的 marks 导航：跳到一个不含当前搜索词的位置、命中数还是旧的，然后
   pending 的 search 到期再跳一次 —— 按一下键页面跳两次。
   抽成函数是因为 Enter 与 F3 是同一个动作的两个入口，只修一个等于没修。 */
function findNext(d){
  clearTimeout(timer);
  if(marks.length && q.value.trim().toLowerCase()===lastNeedle) step(d);
  else search();
}
q.onkeydown=function(e){
  if(e.key==='Enter'){ e.preventDefault(); findNext(e.shiftKey?-1:1); }
  if(e.key==='Escape'){ clearTimeout(timer); q.value=''; search(); q.blur(); }
};
document.getElementById('clr').onclick=function(){ q.value=''; search(); q.focus(); };
addEventListener('keydown', function(e){
  if((e.metaKey||e.ctrlKey)&&e.key==='f'){ e.preventDefault(); q.focus(); q.select(); }
  if(e.key==='F3'){ e.preventDefault(); findNext(e.shiftKey?-1:1); }
});
})();
"""

_HTML = Template(
    """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>$title</title>
<style>$css</style>
</head>
<body>
<div id="top">
  <div id="title">$heading<small>$subtitle</small></div>
  <div id="search">
    <span aria-hidden="true">🔍</span>
    <input id="q" placeholder="跨栏搜索（⌘F / Enter 下一处）" autocomplete="off" spellcheck="false">
    <span id="hits"></span>
    <button id="clr" title="清除">✕</button>
  </div>
  <div class="grow"></div>
  $unitbar
  $switches
  <button class="chip" id="theme" title="切换主题">◐</button>
</div>
<div id="cols">$columns</div>
<script>$js</script>
</body>
</html>
"""
)


def page(
    *, title: str, heading: str, subtitle: str, unitbar: str, switches: str, columns: str
) -> str:
    return _HTML.substitute(
        title=title,
        heading=heading,
        subtitle=subtitle,
        unitbar=unitbar,
        switches=switches,
        columns=columns,
        css=_CSS,
        js=_JS,
    )
