# Figure/Table Reference Convention + `figure-map` Schema

The authoritative contract for how `article.md` embeds and describes visuals
for downstream Steps 3 & 4 (`johnnyhwu.github.io`).

The Writer never knows final Hugo image paths and must **never** embed a parser
filename like `picture-003.png`. The body references the manifest `id`; a
single trailing `figure-map` JSON block gives Step 3 everything needed to join
and verify the asset.

## 1. Embedding Visuals in the Body

```markdown
![延遲會隨批次大小次線性成長，這是這個排程器的關鍵優勢。](img-001)
*圖 3 — 延遲與批次大小的關係。（來源：原始論文 Figure 3。）*
```

- **`alt`** (inside `![]`): Writer-authored Traditional Chinese describing what
  the visual shows (never a lazy `"圖 3 的圖片"`). Plain prose — no LaTeX in
  alt text.
- **`src`**: exact manifest `id` (`img-00N`), never a file path.
- **Italic caption line**: Writer-authored Traditional Chinese, never a raw
  copy of the manifest's English caption. Always ends with the paper source
  note `（來源：原始論文 Figure M。）` or `（來源：原始論文 Table M。）`.

### Visual Integration Rules (No Drop-and-Move-On)

Every embedded visual must be **actively taught**, not merely attached:
1. **Setup before**: Introduce what question the figure/table answers right
   before embedding it.
2. **Unpack after**: Right after the visual, guide the reader's eye to the 1–2
   key numbers, curves, or structural takeaways that matter most.
3. **Never stack visuals back-to-back**: Always place guiding prose between two
   consecutive images/tables so the reader knows why each one is there.
   (`verify_article.py` warns on back-to-back images.)

### Tables

A table reproducing one of the paper's tables gets a numbered caption line
(`*表 N — ...（來源：原始論文 Table M。）*`), whether rendered as a Markdown table
or embedded as a manifest image:

```markdown
| 方法 | 1B cycles ↓ |
| --- | --- |
| SLA | 1112.0 ± 8.9 |
*表 2 — Anthropic kernel 的主結果。（來源：原始論文 Table 1。）*
```

- **When notes give the complete table numbers**: prefer a clean Markdown table
  (searchable, copyable, crisp on mobile) and omit the image. A Markdown table
  has **no** `figure-map` entry — only `img-NNN` images go in `figure-map`.
- **When notes discuss a large paper table (e.g., 15+ rows across 4 benchmarks)
  and only highlight selected numbers**: you may embed the paper's table image
  (with a `表 N` caption) *and* include a small, Writer-curated comparison
  table (no caption, no number) to spotlight the key numbers in prose.
- **Writer-built explanatory tables** (A/B comparisons, stage summaries, worked
  example traces) are NOT paper tables: **no caption, no `表 N` number**.

### Numbering

Number visible captions (`圖 1 —`, `圖 2 —`, … and `表 1 —`, `表 2 —`, …)
**sequentially from 1 in article order, counting figures and tables
separately.** Never carry over the paper's own numbers (which create gaps like
`圖 2` → `圖 5` when unmentioned visuals are skipped). Step 3 joins on manifest
`id`, never on caption number.

The paper's original number appears **only** in:
1. the caption's source note (`（來源：原始論文 Table 9。）`), or
2. an explicit reference to an unembedded paper visual written as `論文 Table 9`
   / `論文 Figure 4`.

Everywhere else, refer to embedded visuals by the article's own `圖 N` / `表 N`.
`verify_article.py` checks both sequential numbering and stray bare
`Table N` / `Figure N` in prose.

## 2. Trailing `figure-map` Block

Place a single ```` ```figure-map ```` fenced block at the very end of
`article.md`, containing a valid JSON array — one entry per referenced `img-NNN`
id in the body, and no others:

````markdown
```figure-map
[
  {
    "id": "img-001",
    "references_manifest_caption": "Figure 3: End-to-end latency vs. batch size across the three schedulers.",
    "why_used": "支撐說明批次處理為何對這個排程器有幫助的段落。",
    "agent_match_hint": "一張延遲對批次大小的折線圖，圖中有三條線。"
  }
]
```
````

- **`id`**: exact manifest `id` matching the body `src`. Never invent or
  renumber.
- **`references_manifest_caption`**: **verbatim, untranslated** copy of the
  manifest's `caption` field for that `id` (normally English), so Step 3 can
  verify the join even if ids drift.
- **`why_used`**: Traditional Chinese note explaining why this visual was
  included in the article.
- **`agent_match_hint`**: concise Traditional Chinese visual description for
  Step 3's fallback disambiguation.

## 3. Validation

`scripts/verify_article.py` enforces 1-to-1 correspondence between body
`![...](img-NNN)` references, `figure-map` entries, and `image-manifest.json`
ids + verbatim captions.
