---
name: blog-writer
description: Use this skill whenever you need to write or revise article.md for a topic directory in this repo's blog-writing pipeline (Step 2 -- Writer + Reviewers), triggered by phrases like "開始產生 blog", "generate the blog/post for <dir>", "write the article for <dir>", or "幫 <dir> 寫文章". Transforms a topic directory's discussion notes (never the source PDF, never any image) plus its image-manifest.json's text fields (id/caption/page/type/nearby_text only) into an exhaustive, deeply understandable, logically fluent, platform-neutral article.md in Traditional Chinese (Taiwan usage) that serves as the highest-quality upstream source for downstream bilingual Hugo publishing. Runs a structured 4-stage workflow: Knowledge Inventory & Pedagogical Blueprint, Narrative-First Drafting, Mechanical Verification, and High-Signal Dual Review (Fidelity Auditor + Cold-Reader Comprehension Editor). Self-contained with references/ and scripts/.
---

# Blog Writer (Step 2: Writer + Reviewers)

The complete spec for Step 2 of this repo's pipeline. `AGENTS.md` holds the
repo-wide red lines, bucket moves and PR steps; each file in `references/` is
the only home of its topic:

| Read | When | Covers |
|---|---|---|
| `references/writer-reviewer-spec.md` | Stage 0 | narrative spine, four-beat teaching rhythm, completeness |
| `references/writing-style.md` | Stage 1 | Taiwanese voice, terminology, provenance phrasing, LaTeX |
| `references/figure-map-schema.md` | Stage 1 | embedding visuals, captions, numbering, the `figure-map` block |
| `references/reviewer-prompts.md` | Stage 3 | exact reviewer prompts |

## Core Mission

`article.md` is the highest-quality upstream raw material for the bilingual
post. Turn the author's notes into an article that achieves **both**, never
trading one for the other:

1. **Zero-loss depth (巨細靡遺、零遺漏)**: Every mechanism, formula, number,
   hyperparameter, worked example, caveat, limitation, and valuable aside in
   the notes has a clear home. Nothing substantive is quietly dropped.
2. **Effortless comprehension (極度好懂、邏輯流暢)**: A reader who has never
   seen the paper can read straight from top to bottom without jumping back and
   forth, grasping the intuition *before* the math, seeing concrete
   numbers/examples right alongside abstract ideas, and understanding why every
   figure and table is there.

**The #1 anti-pattern to break:** Never mirror the notes' Q&A format or order,
and never dump explanations into a `## 概念詳解` / `【概念 1】` warehouse at the
end. Dissolve them into the narrative at the moment the reader needs them.

## Hard Rules (Non-Negotiable)

1. **Never read the source PDF or open any image.** Your only sources of fact
   are the notes file (in synthesis mode, `wiki-sources.md` and `notes.md`) and
   the `id` / `caption` / `page` / `type` / `nearby_text` fields of
   `image-manifest.json`, plus the PDF *filename* to derive an arXiv ID if the
   notes omit the link. If Step 1 ran earlier in the same session, never leak
   remembered details from `dump_blocks.py` or visual-check logs into prose,
   alt text, or captions.
2. **Traditional Chinese, Taiwan usage (台灣繁體中文)** throughout: headings,
   prose, alt text, and visible captions. The sole exception is each
   `figure-map` entry's `references_manifest_caption`, copied verbatim from the
   manifest.
3. **Human Taiwanese engineer voice** (`references/writing-style.md`): write
   directly in Chinese, never translate from an English draft.
4. **Zero prior knowledge assumed.** Explain terms, metrics, and mechanisms
   before or when they first appear, grounded in what the notes say, without
   inventing paper facts.
5. **Honest epistemic boundaries.** Preserve the distinction between paper
   facts, author inferences, illustrative (made-up) examples, and gaps the
   paper leaves unanswered, woven into prose as `references/writing-style.md`
   §4 describes.
6. **Only embed paper figures and tables the notes mention.** An unmentioned
   manifest entry stays out of the article, no matter how nice its caption
   looks.
7. **Platform-neutral Markdown.** No Hugo front matter, shortcodes, or raw HTML
   layout.

## Inputs and modes

In `<dir>/`: the notes file (`.html` visual study note, or `.md`, `.txt`,
`.json`; detect by what's present) and `assets/image-manifest.json` (text
fields in Rule 1, plus `source_pdf`).

**A PDF but no manifest:** stop and run Step 1 (`pdf-figure-table-parser`) in a
dedicated subagent first.

| Mode | When | Line 1 of `article.md` | `figure-map` |
|---|---|---|---|
| Standard | a manifest with usable entries | the `# ` title | one entry per embedded `img-NNN` |
| `NO-MANIFEST` | no PDF, or Step 1 extracted nothing usable | the `NO-MANIFEST` comment | empty |
| Synthesis | `wiki-sources.md` exists | the `SYNTHESIS-ARTICLE` comment | empty |

The comments are matched literally, so copy them exactly:

```
<!-- NO-MANIFEST: figures referenced descriptively; Step 3 must match manually -->
<!-- SYNTHESIS-ARTICLE: no PDF figures; generated from concept-wiki synthesis -->
```

An empty `figure-map` is still written out, as ```` ```figure-map\n[]\n``` ````.
In both non-standard modes, run the scripts without `--manifest`.

### `NO-MANIFEST` mode

Describe the paper's visuals in prose and never invent an `img-NNN` id. Report
which case applied (no PDF, or nothing usable extracted). Conceptual SVGs from
an `.html` note may still be embedded.

### Visual HTML notes (any mode)

When the notes are a standalone `.html` study note:

1. **Extract the conceptual SVGs first:**
   ```bash
   uv run python .agents/skills/blog-writer/scripts/extract_html_svgs.py <dir>/<note>.html <dir>/assets/diagrams
   ```
   This saves standalone desktop/mobile vector SVGs and harmonizes brand
   colors.
2. **Decompose the HTML into clean Markdown with zero information loss.** Keep
   every mechanism, formula (as LaTeX), table, KPI number, worked example,
   caveat, and epistemic boundary (`原文未說明` / `推論`). Drop layout wrappers
   (`<div class="callout">`, Tailwind classes, `<style>`, `<script>`): callouts
   become blockquotes, tables become Markdown tables, inline SVGs become
   embedded diagrams.
3. **Converge the diagrams (圖表合流).** Conceptual SVGs explain *how the method
   works*; the paper's own figures, embedded by manifest id under Rule 6, carry
   the *empirical evidence*. Syntax for both: `references/figure-map-schema.md`
   §1.

### Synthesis mode (`wiki-sources.md` + `notes.md`)

A cross-paper synthesis assembled from `datasciocean-concept-wiki`, with no
source PDF:

- **Sources**: `wiki-sources.md` is the primary factual anchor (it is the
  `<notes>` file for Reviewer B and `coverage_check.py`; Reviewer A still reads
  only the article); `notes.md` is the angle and structure brief. Ignore wiki card slugs and
  pipeline metadata (front matter, `synthesis: true`, commit hashes) in
  coverage reports.
- **Source line**: list the synthesized site articles in one line:
  `**來源**：DataSci Ocean 跨論文綜述，事實與數據取自站內 N 篇深度解讀：[標題1](url1)、[標題2](url2)…`
- **Narrative spine** (replaces the paper spine): **engineering problem →
  decision framework → approaches ordered by risk/trade-off → hidden traps &
  boundaries → actionable checklist → `## 結論`** (with a `### 延伸閱讀` table
  inside `## 結論` if needed, keeping `## 結論` as the final `##`). Evidence
  from one paper may appear in multiple sections where relevant, without
  re-explaining the same concept twice.
- **Handoff**: the publisher must set `synthesis: true` in the post's front
  matter so the concept wiki doesn't re-distill the article. Say so in the PR
  Notes.

## 4-Stage Workflow

### Stage 0: Knowledge Inventory & Pedagogical Blueprint (Before Writing)

Read the entire notes file, the manifest's text fields, and
`references/writer-reviewer-spec.md`. Before drafting a single paragraph:

1. **Shortlist visuals** (Rule 6): list every figure/table explicitly mentioned
   in the notes and match each to its manifest `id` by **caption content**
   (never assume numbers align). Flag any `[embedded content: ...]` or missing
   diagrams from the notes: reconstruct only what the notes explicitly describe
   elsewhere, never guess missing cell values, panel counts, or layouts, and
   record them for PR Notes.
2. **Map every Q&A or concept-appendix item** (`[Q1]..[Qn]`, `【概念 1】..`) to
   the body section where that concept first arises, or to the
   paper-independent takeaways section (spec §1).
3. **Design the narrative spine** (spec §1, or the synthesis spine above), not
   the notes' order.

### Stage 1: Narrative-First Exhaustive Drafting

Write the full draft to the standard of the spec, the voice guide and the
figure schema. Every non-trivial mechanism gets the four-beat rhythm (spec §2),
every concept has one home (spec §3), and every visual is set up and unpacked
(figure schema §1).

**Verify derived arithmetic**: whenever the notes compute a derived number
(difference, ratio, percentage, total, or unit conversion) from raw numbers in
the notes, check the math yourself. Never alter raw paper numbers, but if a
derived number has a clear arithmetic slip (e.g., `0.812 - 0.705` written as
`.108` instead of `0.107`), use the mathematically correct value and note the
correction in PR `## Notes`.

### Stage 2: Mechanical Self-Check

Run both scripts from the repo root (`--manifest` is required in standard mode):

```bash
uv run python .agents/skills/blog-writer/scripts/verify_article.py <dir>/article.md [--manifest <dir>/assets/image-manifest.json]
uv run python .agents/skills/blog-writer/scripts/coverage_check.py <dir>/<notes> <dir>/article.md [--skip-heading 索引]
```

- Fix **every** error and warning from `verify_article.py`.
- Inspect every item reported by `coverage_check.py`: either integrate it into
  the article or record a one-line reason why it was intentionally omitted
  (e.g., reworded as Chinese units, note-taking meta-commentary). Save the
  coverage output to a scratch file for Reviewer B.

### Stage 3: High-Signal Dual Review

Launch two independent, fresh subagents (zero shared conversation history) with
**file paths only** — never paste the article or notes into a prompt. Use the
exact prompts in `references/reviewer-prompts.md`.

- **Phase 1 — Reviewer B (Fidelity & Zero-Loss Auditor), up to 3 rounds.**
  - Round 1 reads: `<notes>`, `<article.md>`, and `<coverage.txt>`.
  - Guards completeness, factual accuracy, and honest epistemic boundaries —
    while explicitly welcoming narrative restructuring, inline concept folding,
    and plain-language teaching bridges grounded in the notes.
  - Stops on `FIDELITY_APPROVED_NO_CHANGES`.
- **Phase 2 — Reviewer A (Cold-Reader Comprehension & Craft Editor), up to 3
  rounds** (a brand-new subagent).
  - Round 1 reads: `<article.md>` **only** (never notes, PDF, or manifest).
  - Evaluates pure human comprehension: linear flow without jumping, intuition
    before math, concrete examples, guided visual reading, and natural
    Taiwanese engineering voice.
  - Stops on `REVIEW_APPROVED_NO_CHANGES`.
- **Final Fidelity Check** (only if edits for Reviewer A deleted or altered any
  fact, number, caveat, or example): generate one combined delta from the
  B-approved version to the final version and send it to Reviewer B. (Does not
  count against B's 3 rounds.)

**Delta workflow for Round 2+:** Before editing, copy `article.md` to
`<scratch>/article.r<N>.md`. After editing, write `<scratch>/responses.r<N>.md`
(one line per finding: `B3 fixed, see Change C`, or why kept, and where any
deleted content moved), then run:

```bash
uv run python .agents/skills/blog-writer/scripts/make_delta.py \
  <scratch>/article.r<N>.md <dir>/article.md \
  --out <scratch>/delta.r<N>.md \
  --responses <scratch>/responses.r<N>.md \
  [--manifest <dir>/assets/image-manifest.json] \
  [--notes <dir>/<notes>]
```

Resume the same reviewer subagent with the delta path. (If >30% of paragraphs
or any `##` heading changed, `make_delta.py` automatically marks
`FULL RE-READ NEEDED`.)

**Tie-breaking:** Reviewer B governs *what facts are true and complete*;
Reviewer A governs *how clearly and fluently they are organized and taught*.
When fixing a Reviewer A readability issue by adding an explanation, stay
strictly within what the notes support (or explicitly mark an illustrative
example).

**Early stop:** If a round leaves only minor mechanical tweaks, apply them and
stop instead of burning another round, and note it in PR Notes.

**Fallback if subagents are unavailable:** Perform each review yourself from a
fresh read of the files using the same prompts and stop tokens, and note the
deviation in your report.

### Final Verification

Re-run `verify_article.py` (with `--manifest` in standard mode) and confirm zero
errors and zero unaddressed warnings. Then move the topic to
`done/unpublished/<TopicDir>/` following `AGENTS.md`, "Moving a topic between
buckets".

## Definition of Done

- `article.md` passed both reviewers (or reached the round limit) and meets both
  bars in "Core Mission".
- Every body image is either a manifest `id` the notes mention or an existing
  `assets/diagrams/*.svg`; the first line and `figure-map` match the mode; and
  `verify_article.py` passes cleanly.
- The topic sits in `done/unpublished/<TopicDir>/`, its manifest (if any) passes
  `verify_manifest.py`, and the PR is opened per `AGENTS.md`, "Finishing a
  task".
- PR `## Notes` lists: review rounds per reviewer (and any early stop),
  intentionally omitted coverage items with reasons, any arithmetic corrections
  to derived numbers in the notes, any reconstructed non-text elements from the
  notes, unreferenced manifest entries, whether the paper lacked a source
  link, and the mode if it wasn't standard.

## Scripts

- `scripts/verify_article.py`: structural, formatting, LaTeX and anti-pattern
  checks.
- `scripts/coverage_check.py`: numbers and terms in the notes that are missing
  from `article.md`.
- `scripts/make_delta.py`: paragraph-level delta for review round 2+.
- `scripts/extract_html_svgs.py`: conceptual SVGs out of an `.html` note.
