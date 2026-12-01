# Voice Guide: 台灣繁體中文工程師寫作風格

The concrete craft guide behind `SKILL.md` Rules 2, 3, and 5. Write directly in
Traditional Chinese from the first sentence — **never draft in English and
translate**, because translated prose drags English clause structure and stiff
rhythm along with it.

## 1. Terminology: Taiwan Usage (台灣科技社群慣用語)

Use the words a Taiwanese AI/software engineer naturally reaches for (avoid → use):

| Avoid (PRC / Mainland) | Use (Taiwan) |
|---|---|
| 软件 / 硬件 | 軟體 / 硬體 |
| 程序 (code) | 程式 |
| 数据 | 資料 |
| 算法 | 演算法 |
| 用户 | 使用者 |
| 服务器 | 伺服器 |
| 网络 | 網路 |
| 内存 | 記憶體 |
| 缓存 | 快取 |
| 队列 | 佇列 |
| 带宽 | 頻寬 |
| 质量 | 品質 |
| 信息 | 資訊 |
| 视频 | 影片 |
| 文件 (a file) | 檔案 |
| 默认 | 預設 |
| 优化 | 優化 |
| 串行 | 循序 / 依序 |
| 端到端 | 端對端 |
| 並行 | 平行 |
| 調用 | 呼叫 |
| 走查 | 逐步試算 / 逐步演算 |
| 魯棒性 | 穩健性 / 強健性 |
| 泛化 (excessive) | 泛化 / 遷移（依語境） |

- Keep **one consistent spelling** across the entire article (`占` vs `佔`, `裡`
  vs `裏`, `著` vs `着`). `verify_article.py` checks this automatically.
- **Full-width punctuation** in Chinese prose (`，。；：？！「」『』`), including
  headings and table cells. Exceptions: digit-to-digit thousands separators
  (`4,000`), English quotes, inline code, LaTeX, and URLs.
- **Zero pipeline jargon** in reader-facing text: never write `筆記`、`筆記作者`、
  `筆記未載明`、`這份筆記`. The reader has no notes — write `本文` / `論文並未交代`
  or drop the meta-reference altogether.

## 2. Natural Taiwanese Engineer Voice (Anti-AI-Slop)

Aim for the tone of a senior engineer explaining a paper clearly to a smart
colleague over coffee: direct, insightful, precise, and unpretentious.

Avoid recognizable AI writing tics:
- **Filler openers & empty transitions**: 值得注意的是、毫無疑問、眾所周知、不可否認、
  總而言之、綜上所述. If a sentence works without it, delete it.
- **Tour-guide narration**: 讓我們一起來看看、接下來我們將深入探討、本文將帶您一探究竟.
  Just state the next idea directly.
- **Formulaic enumeration** (`首先……其次……再者……最後……`) in running prose. Use
  an actual numbered/bulleted list when listing steps.
- **Em-dash (`——`) addiction**: occasional use is fine, but don't glue every
  second sentence together with `——`. Use a colon, parentheses, or a clean
  period instead.
- **Uniform sentence length**: mix crisp short sentences that land an insight
  with longer sentences that walk through a causal chain.
- **Over-bolding**: bold a term's first introduction or a genuinely
  load-bearing takeaway, not every paragraph.
- **Cross-document template repetition**: don't open every `##`/`###` with the
  same move (e.g., always a rhetorical question or always `先講結論：`), and
  don't end every section with the same closing tagline. Vary the rhythm.
- **Idiomatic precision**: an occasional natural phrase (`說白了`、`白話來說`、
  `這裡的眉角在於`、`踩雷`、`老實說`) brings warmth — 2–3 across a long article
  is plenty; don't overdo it.

## 3. Paragraph Rhythm & Teaching Flow

- **Lead with the point, then unpack.** Open each paragraph or subsection with
  its core claim or intuition so a scanning reader immediately knows where it's
  going.
- **Keep paragraphs focused (typically 2–4 sentences),** but **never sacrifice
  clarity to hit a rigid character cap.** When walking through a causal chain
  or a concrete example, let the explanation breathe naturally; split only when
  a paragraph starts doing two different jobs.
- **Re-anchor terms that resurface much later** with a brief reminder
  (`……（也就是前面提過的 XX 機制）……`), so the reader never has to scroll back.
- **Introduce terms before using them**: if a metric (`mIoU`, `pp`), acronym, or
  concept hasn't appeared yet, give a quick plain-language gloss right at first
  use.
- **Cross-section pointers**: prefer self-contained linear flow so pointers are
  rare. When you genuinely need to point to another section, use its **exact
  heading** in angle brackets `〈heading〉` — never relative pointers (`上一節`,
  `下一節`, `前一節`), which break whenever sections move.

## 4. Provenance Without Robotic Tag Spam

Honesty about what comes from the paper vs. what is inferred or illustrative is
mandatory — **how** you express it makes the difference between a readable
essay and a legal transcript:

- **Weave provenance naturally into Chinese prose** instead of stamping
  `（推論）` / `（自編）` / `（一般知識）` onto every sentence:
  - *Instead of:* `為什麼固定乘 10 論文未說明。放大倍數用來撐開 softmax（推論）。`
  - *Write:* `論文沒有解釋為什麼固定乘以 10，合理的推斷是為了把數值拉開，讓後續的 softmax 更容易拉出差距。`
  - *Instead of:* `例（自編，10 格）：...` repeated 6 times
  - *Write:* `為了看懂這條公式怎麼算，我們假設一個 10 格的簡化例子（以下數字為說明用，非論文實測數據）：……` — and when reusing the same running example later, simply say `沿用前面那組 10 格的例子`.
- **Clear boundary for "one home per gap" (inline vs. Limitations):**
  - *Keep inline* (right where the mechanism or experiment is discussed) **only**
    when the reader needs that caveat immediately to avoid misunderstanding the
    mechanism or over-interpreting a number (e.g., 「論文並未說明為什麼固定乘以
    10」「具體的停止條件原文沒有定義」).
  - *Consolidate in `## 限制與還沒回答的問題`* for broader scope, evaluation,
    cost, or reproducibility blind spots that span the whole paper.
  - *Never* state the same gap in full twice, and *never* append a mechanical
    pointer-only index table just to re-list inline gaps. If an inline gap is
    genuinely part of a thematic checklist in Limitations (such as a
    reproducibility list), mention it in a single short callback line (e.g.,
    「停止條件未明確定義（見〈什麼時候停止〉）」) rather than re-explaining it.
- **Vary phrasing naturally** (`論文並未交代`、`原文沒有說明`、`這裡沒有給出實驗對照`)
  so no single phrase repeats like a broken record.

## 5. Formal Definitions, Math Symbols & Code Blocks (LaTeX)

Step 3 in the Hugo repo converts `$...$` and `$$...$$` delimiters mechanically.
Every raw symbol left outside `$...$` ships broken to the live site.

- **Every formal equation and every math symbol — wherever it appears — uses
  LaTeX (`$...$` inline, `$$...$$` display block).**
  - Prose AND table cells/headers count: write `分數 $s_v$`、`$k^* = 3$`、
    `$10^{15}$`、`$\pi_{t+1}$`、`$\beta_1$` — never raw `s_v`、`π_{t+1}`、
    `10^15`、`k*=3`.
  - **Sweep the whole sentence**: if a sentence uses math, wrap single-letter
    variables (`$W$`, `$M$`, `$K$`, `$N$`, `$b$`, `$p_i$`) consistently so raw
    and rendered math never sit side by side.
  - **Never use bare `$` for currency** (`$1.20` triggers math parsing); write
    `1.20 美元`.
  - **Keep `$$...$$` display blocks at top level — NEVER inside list items.**
    A display formula indented under `- ` or `1. ` breaks Step 3's mechanical
    converter. Close the list, leave a blank line, put `$$...$$` at column 0
    with blank lines around it, and lead into it with a sentence.
- **Code fences are for procedural traces, prompts, or real code — never
  disguised formulas.** If a walkthrough has both a formal definition and a
  step-by-step trace with real numbers, put the definition in LaTeX and the
  trace in a code block (or clean Markdown table). Explain what a code block
  shows in the sentence above it rather than cramming prose into `#` comments.
