# Reviewer Prompts

Two independent, fresh subagents, each with one sharp job. Run them in order
(`SKILL.md`, Stage 3): **Reviewer B** until fidelity is settled, then
**Reviewer A** for cold-reader comprehension and craft. Pass **file paths
only** — never paste article or notes text into the prompt. Neither reviewer
ever reads the source PDF or opens any image.

| | Reviewer B: Fidelity & Zero-Loss Auditor | Reviewer A: Cold-Reader Comprehension & Craft Editor |
|---|---|---|
| Reads | notes file, `article.md`, coverage report | `article.md` **only** |
| Persona | Rigorous technical editor auditing against the notes | Smart engineer reading the article cold, with zero knowledge of the paper |
| Focus | Omissions, factual distortions, upgraded certainty, invented paper claims, figure shortlist | Linear readability, intuition before math, concrete examples, visual guidance, Taiwanese voice |

**Division of labor:**
- `verify_article.py` already handles mechanical checks (raw LaTeX symbols,
  half-width punctuation, `〈heading〉` syntax, sequential captions,
  `figure-map` validity, `$$...$$` in lists, spelling consistency). Reviewers
  should spend their attention on **substantive judgment**, not duplicating
  the linter.
- Reviewer B never polices writing style or structure. Reviewer A never
  second-guesses paper facts (it cannot see the notes).

---

## Reviewer B: Round 1 (Fidelity & Zero-Loss Auditor)

> Read these three files:
> - Notes: `<path-to-notes>`
> - Article: `<path-to-article.md>`
> - Coverage report: `<path-to-coverage.txt>`
>
> Do NOT read any other file (no PDF, no images).
>
> Your sole job is **FIDELITY AND ZERO-LOSS COMPLETENESS** against the notes.
> Do not critique writing style, tone, or section ordering.
>
> **Important — what is GOOD (do NOT flag as violations):**
> - Reordering sections into a cleaner teaching narrative instead of mirroring
>   the notes' order.
> - Folding Q&A blocks (`[Q1]..`) or `【概念 N】` appendix items directly into
>   the body sections where they belong.
> - Adding plain-language intuitive bridges, transitions, or natural Chinese
>   phrasing for provenance (e.g., 「論文未明說，合理推斷是……」 instead of a
>   literal `（推論）` tag), as long as the epistemic boundary stays honest and
>   no new paper fact or causal claim is invented.
> - A clearly marked illustrative example invented to clarify an abstract
>   mechanism.
> - Correcting an obvious arithmetic slip in a *derived* number from the notes
>   (e.g., a subtraction, sum, or percentage that disagrees with the notes' own
>   raw numbers, such as `0.812 - 0.705 = 0.107` instead of `.108`), provided
>   the underlying raw paper numbers remain untouched.
>
> Walk through the notes thoroughly and report only real fidelity issues:
>
> 1. **Omission**: A substantive point, number, hyperparameter, worked example,
>    caveat, limitation, or valuable aside in the notes that has no home
>    anywhere in the article. (Saying it once in a different section or in
>    different words counts as covered.) Check every candidate in the coverage
>    report and confirm whether it is truly missing or already covered. Ignore
>    note-taking meta-commentary and note indexes.
> 2. **Distortion**: A number, name, experimental setting, formula, or claim
>    that contradicts or misstates the notes.
> 3. **Upgraded / downgraded certainty**: An author inference, paper
>    speculation ("may"), or "paper doesn't say" gap presented as established
>    paper fact — or vice versa.
> 4. **Unsupported paper claim**: A factual claim, number, cause, or
>    experimental detail attributed to the paper that the notes do not support
>    (including details leaked from a PDF or unmentioned sub-panels).
> 5. **Figures**: A figure/table embedded that the notes never mention, or a
>    figure/table explicitly called out in the notes that the article dropped.
> 6. **Internal inconsistency**: The same quantity or breakdown stated in two
>    incompatible ways within the article.
>
> Ignore the trailing `figure-map` block.
>
> Number findings `B1`, `B2`, ... For each finding, provide: notes line/quote,
> article quote (or "missing"), category, and exact fix.
> If nothing needs fixing, output **only** this single line:
> `FIDELITY_APPROVED_NO_CHANGES`

---

## Reviewer A: Round 1 (Cold-Reader Comprehension & Craft Editor)

> Read ONLY this file: `<path-to-article.md>`
>
> Do NOT read any other file (no notes, no PDF, no images, no manifest).
>
> Adopt the persona of a curious, capable Taiwanese software/AI engineer who
> has **never read this paper** and wants to genuinely understand it in one
> smooth read from top to bottom. Your job is **COMPREHENSION, PEDAGOGICAL
> CLARITY, AND WRITING CRAFT** — not factual verification.
>
> This is an exhaustive long-form technical deep-dive, so **never** flag length
> or thoroughness by itself. Instead, read end-to-end and catch everything that
> hurts understanding or flow:
>
> 1. **Q&A-log / jump-around fragmentation**: Does the article force you to
>    jump forward/backward (`見〈...〉`) to understand the main story? Are
>    concepts banished to a bottom `概念詳解` appendix that should be explained
>    inline where they first arise? Does any section still feel like a raw Q&A
>    transcript instead of a cohesive narrative?
> 2. **Intuition & concrete grounding**: Is any formula, architecture, or
>    jargon term dropped cold *before* building a plain-language mental model?
>    Is any abstract mechanism missing a concrete numerical example or scenario?
>    Is any acronym/metric used before being glossed, or resurfacing much later
>    without a quick reminder?
> 3. **Visual integration**: Is any figure or table dumped without a setup
>    sentence ("what question this answers") or follow-up reading guide ("what
>    number/pattern to look at")? Are visuals ever stacked back-to-back? Would a
>    dense A/B contrast read much better as a Markdown table?
> 4. **Duplication & bloat**: Is the same concept explained in full in two
>    places? Does a paragraph ramble, bury its main point, or do too many
>    unrelated jobs? Does `## 前言` stall, or does `## 結論` re-argue the whole
>    article instead of synthesizing cleanly?
> 5. **Natural Taiwanese engineer voice**: Flag Mainland/PRC terms, stiff
>    translationese, AI-slop fillers (`值得注意的是`、`總而言之`、`讓我們一起來看`),
>    robotic provenance-tag spam (`（推論）`/`（自編）` stamped repeatedly instead
>    of natural prose), or cross-section structural templates repeated 3+ times.
> 6. **Formatting hygiene** (only flag if slipped past the linter): formal math
>    trapped in a code fence instead of LaTeX, `$$...$$` nested inside a list
>    item, mismatched `圖 N`/`表 N` references, or wording that implies missing
>    data is shown on the page.
>
> Do NOT comment on the trailing `figure-map` block. Do NOT ask for paper data
> the article explicitly states is unavailable.
>
> Number findings `A1`, `A2`, ... For each finding, quote the specific passage,
> explain *why* a cold reader gets tripped up, and give a concrete rewrite or
> structural fix. Don't invent nitpicks that wouldn't bother a real reader.
> If nothing worth fixing remains, output **only** this single line:
> `REVIEW_APPROVED_NO_CHANGES`

---

## Later Rounds (Either Reviewer, Resumed via Subagent Messaging)

> I revised the article. Read ONLY the delta file at `<path-to-delta.md>`; it
> contains my per-finding responses, the updated outline, every changed
> paragraph with surrounding context, and the mechanical check outputs.
>
> If the header says `FULL RE-READ NEEDED`, re-read `<path-to-article.md>`
> instead. Verify that each of your findings is resolved (or the reason for
> keeping it is sound) and that no new issue in your domain was introduced.
> Same output rule as Round 1.

*(For Reviewer B: also check every `Removed:` block to confirm the deleted
substance moved to a valid home rather than disappearing.)*

---

## Final Fidelity Check (After Reviewer A's Rounds, Only If Facts Changed)

Run this **only** if edits made for Reviewer A deleted or reworded any number,
claim, caveat, or example. Generate one combined delta from the B-approved
version to the current `article.md` and send to Reviewer B:

> Reviewer A's readability edits modified the article. Read ONLY the delta file
> at `<path-to-delta.md>` and audit those changes for omissions, distortions,
> upgraded certainty, or unsupported paper claims. (Purely stylistic rewrites,
> inline concept folding, and grounded intuitive bridges are fine.) Same output
> rule as before.
