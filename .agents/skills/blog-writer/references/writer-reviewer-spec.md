# Pedagogical Architecture & Writing Quality Bar

This spec defines what makes an `article.md` genuinely **exhaustive AND easy to
understand** — the standard both the Writer and Reviewers work toward.

## 1. Narrative Architecture: Dissolve the Notes, Build a Story

Author notes (`note.md`) are often structured for *note-taking* rather than
*reading*: Q&A logs (`[Q1]`, `[Q2]`), chronological discussion transcripts, or a
terse main outline paired with a 10-item `【概念 1】..【概念 10】` appendix.

**Your job is to re-architect that raw material into a linear, self-contained
engineering essay:**

- **Never clone a Q&A log or concept-appendix warehouse.** If the notes explain
  "why remove the final MLP" or "what batch size actually controls" in a Q&A
  block or `【概念 3】` at the bottom, **fold it inline** into the exact section
  where that mechanism is introduced. A reader should never hit 10+
  `見〈【概念 N】...〉` jump links in the main body.
- **Give paper-independent takeaways their own home.** If the notes include
  standalone engineering principles that outlive the paper (e.g., "why surrogate
  losses matter", "three-layer memory separation"), place them in one dedicated
  `##` section after the paper's evaluation/limitations and before `## 結論`,
  with each principle as a `###`. That way a reader who wants only the paper
  can stop cleanly, and a reader who wants transferable lessons gets them
  synthesized cleanly.
- **Standard Narrative Spine** (adapt section titles to the paper's real story,
  not generic placeholders):
  1. `# <Specific, insight-driven title>` + `**來源**：[...](...)`
  2. `## 前言` — 2–3 crisp paragraphs: what real problem this tackles, the core
     breakthrough in plain language, and a 2-line map of what follows. No long
     wind-up.
  3. **Problem & Pain** — Why existing methods struggle, grounded in concrete
     failure modes or numbers from the notes.
  4. **Core Idea (Big Picture First)** — The mental model of the solution *before*
     diving into equations or implementation details.
  5. **Step-by-Step Mechanism** — Walk through each component in causal order
     (data flow or execution flow), folding every relevant concept/Q&A from the
     notes right where it belongs.
  6. **Experiments & Critical Reading** — Not just "it won": separate headline
     numbers from fair baselines, call out confounding variables, ablations,
     and surprising edge cases from the notes.
  7. **Limitations & Open Questions** — Honest engineering assessment: what the
     paper didn't test, didn't explain, or left as future work. Keep each gap
     in *one* home (either inline where needed, or here — never stated in full
     twice, and no giant pointer-only index tables).
  8. **Reusable Engineering Takeaways** *(when present in notes)* — Principles
     that transfer beyond this paper.
  9. `## 結論` — Short, punchy synthesis (bullets or 1–2 short paragraphs).
     Always the final `##` section before `figure-map`.

## 2. The Four-Beat Teaching Rhythm

For every non-trivial mechanism, formula, or architectural design, teach it in
four beats instead of dumping a terse formula or bullet list:

1. **Motivation (Why it exists)**: What breaks or falls short without this
   piece? Connect directly to the previous step.
2. **Intuition (Plain-language mental model)**: Explain *what it is doing* in
   everyday engineering terms **before** introducing symbols or jargon.
3. **Exact Mechanism (Zero-loss precision)**: Give the formal LaTeX definition,
   exact dimensions, hyperparameters, training/inference differences, and edge
   cases from the notes. Define every symbol right below or alongside.
4. **Concrete Grounding (Worked example / walkthrough)**: Walk through real
   numbers from the notes (or a clearly labeled illustrative example if the
   notes lack one) so the reader can *see* the formula or pipeline run.

> **Why this matters:** Adding a 2-sentence intuitive bridge *before* a formula
> is NOT "unsupported addition" or "redundancy" — it is the difference between
> an impenetrable spec sheet and an article a reader actually understands. Keep
> every teaching bridge strictly grounded in what the notes state; never invent
> paper claims or causes.

## 3. Completeness Without Clutter

- **Depth is sacred; solve length with hierarchy, not deletion.** Every
  substantive number, ablation, worked example, caveat, and engineering aside
  from the notes must survive. The only cuts allowed are true duplication (same
  point explained twice in full) and meta-commentary about note-taking itself.
- **One authoritative home per explanation.** Explain a concept thoroughly in
  the place where it matters most; if a later section touches it again, give a
  1-phrase reminder rather than re-explaining it or forcing a jump.
- **Structure contrasts visually.** Any A/B comparison, multi-stage training
  schedule, or read/write permission matrix belongs in a Markdown table or
  parallel bullets — never buried inside a dense prose paragraph.
- **Keep worked examples intact.** Step-by-step numerical traces teach ten times
  better than abstract summaries. If a running example in the notes survives
  only as totals (no per-cell values), state that transparently once and never
  write as if a per-cell table were visible.

## 4. Visual Storytelling

- Every embedded figure or table must earn its place at the exact paragraph it
  supports (`SKILL.md`, Rule 6).
- **Set up before, unpack after:** Before the visual, tell the reader what
  question it answers; right after, guide their eye to the 1–2 rows, curves, or
  patterns that actually matter. Never dump two visuals back-to-back with no
  guiding prose between them (see `figure-map-schema.md`).

## 5. Honest, Uncluttered Epistemic Calibration

- Never upgrade an author inference to a paper fact, never turn a paper's "may"
  into certainty, and never disguise a made-up example as paper data.
- Express provenance in **natural Chinese prose** rather than stamping robotic
  `（推論）` / `（自編）` / `（一般知識）` tags onto every sentence (see
  `writing-style.md`).
