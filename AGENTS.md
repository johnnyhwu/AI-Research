# AI-Research

This repo is the **content repo** (`CONTENT_REPO`) of a 4-step blog-writing
pipeline. It holds source papers, author discussion notes, and the outputs of
Steps 1 and 2. Steps 3 and 4 turn an approved `article.md` into a bilingual
Hugo post in a separate repo (`HUGO_REPO`, `johnnyhwu/johnnyhwu.github.io`,
whose `AGENTS.md` describes them); nothing here talks to Hugo.

| Step | Role | Runs here? | Skill |
|---|---|---|---|
| 1 | Parser: PDF figures/tables → image manifest | Yes | `.agents/skills/pdf-figure-table-parser/` |
| 2 | Writer + Reviewers: notes + manifest → `article.md` | Yes | `.agents/skills/blog-writer/` |
| 3 | Planner + Reviewers: `article.md` → reader-friendly plan (zh + en JSON) | No | n/a |
| 4 | Publisher: plan + manifest + images → Hugo post | No | n/a |

The two skills are self-contained and the sole source of truth for how to run
each step; no external spec will be supplied. The `NO-MANIFEST` and
`SYNTHESIS-ARTICLE` marker lines (checked by `verify_article.py`) signal to the
Hugo side whether PDF figures exist; keep them verbatim because scripts match
them exactly.

### Cross-Paper Synthesis Mode (`wiki-sources.md` + `notes.md`)
When a topic directory is assembled from `datasciocean-concept-wiki` (no source
PDF, contains `wiki-sources.md` alongside `notes.md`):
- **Skip Step 1** (`pdf-figure-table-parser`) — there is no PDF or manifest.
- **Step 2 (`blog-writer`)** treats `wiki-sources.md` as the primary factual
  anchor and `notes.md` as narrative direction, starts `article.md` with
  `<!-- SYNTHESIS-ARTICLE: no PDF figures; generated from concept-wiki synthesis -->`,
  and ends with an empty ```` ```figure-map\n[]\n``` ````.
- Downstream Hugo publishing (Step 4) must add `synthesis: true` in front matter
  so `datasciocean-concept-wiki` skips re-distilling synthesis posts.

## North Star for `article.md`

`article.md` is the **highest-quality upstream raw material** for downstream
bilingual publishing. Every article must hit two bars simultaneously — never
trading one for the other:

1. **Exhaustive & faithful (巨細靡遺、零遺漏)**: Every mechanism, number,
   hyperparameter, worked example, caveat, limitation, and valuable aside from
   the author's notes survives intact, with honest epistemic boundaries (paper
   facts vs. author inferences vs. illustrative examples).
2. **Effortlessly readable & deeply understandable (極度好懂、邏輯流暢)**:
   Never a Q&A log, never a note-order replay, never a main body full of
   `見〈概念 N〉` jump pointers. Re-architect the notes into a linear,
   self-contained teaching narrative — intuition before math, concrete examples
   inline, smooth transitions, and guided figure/table reading — written in
   natural Traditional Chinese (Taiwan engineering usage).

## Separation between the steps

**Step 1 always finishes before Step 2 starts.** If asked to write a topic that
has a PDF but no manifest, run Step 1 first, then Step 2. Don't ask, don't
degrade.

- **Step 1 never opens the notes/chatlog.** It judges which visuals matter from
  the paper's own captions. The notes describe what a human wants *written*,
  which is Step 2's concern.
- **Step 2 never reads the source PDF and never opens an image.** The notes are
  its only source of facts; the manifest's text fields (`id`, `caption`,
  `page`, `type`, `nearby_text`) are its only figure context. It embeds only
  the figures and tables the notes mention.
- **Image pixels stay out of the main context** in both steps; visual checks in
  Step 1 go through a dedicated subagent on downscaled thumbnails.
- **Isolate Step 1 when running Step 1 + Step 2 together.** When a single
  request triggers both steps ("開始處理 `<dir>`", or "開始產生 blog" with no
  manifest yet), run Step 1 (`pdf-figure-table-parser`) in a dedicated subagent
  and have it return only its compact summary contract (render zoom,
  pixel-width range, parser flags/overrides, low-confidence list, and
  verification status). This keeps `dump_blocks.py` and build logs out of the
  main context and physically prevents Step 1 PDF text from leaking into Step 2.
- **Fail loud.** A manifest `id` that doesn't exist is a bug to surface, never
  to paper over.

## Topic directories

Each source document gets one directory under one of three buckets. A topic
under `done/` always sits **two** levels down (`done/published/SkillOpt/`,
never `done/SkillOpt/`).

- **`in-progress/<TopicDir>/`**: no `article.md` yet. New topics start here.
- **`done/unpublished/<TopicDir>/`**: `article.md` exists, no Hugo post yet.
  This is the publishing queue: "what's ready to publish?" means list this
  bucket.
- **`done/published/<TopicDir>/`**: a Hugo post exists. Touch only to fix an
  already-published post.

Expected contents once both steps have run:

```
<bucket>/<TopicDir>/
  <paper>.pdf                                   # source PDF, real filename kept
  <notes>.<ext>                                 # discussion notes (.html visual study note, or legacy .md/.txt/.json)
  assets/image-manifest.json, assets/images/    # Step 1 (original paper empirical figures & tables)
  assets/diagrams/*.svg                         # Step 2 (optional: conceptual SVGs extracted from .html notes)
  article.md                                    # Step 2 (diagram convergence: conceptual SVGs + paper figures)
```

### Visual HTML Notes & Diagram Convergence
When `<TopicDir>/` contains a visual `.html` study note (e.g. from Gemini paper discussions) alongside a source PDF:
- **Step 1 still runs in isolation** (`pdf-figure-table-parser` on the PDF) to capture real empirical plots, ablation tables, and screenshots.
- **Step 2 decomposes the HTML** into clean platform-neutral Markdown (`article.md`), extracts conceptual pure-vector SVGs into `assets/diagrams/` via `.agents/skills/blog-writer/scripts/extract_html_svgs.py`, and **merges** key empirical figures from `image-manifest.json` ("圖表合流": conceptual architecture via SVG, real benchmark data via PDF figures).
- Legacy `.md` / `.txt` / `.json` notes continue to work identically.

Step 1 writes straight to `<TopicDir>/assets/` in whichever bucket the topic
currently sits (no `parsed/` level; `done/published/SkillOpt/` is the one
legacy exception). Older `done/` topics that predate the PDF pipeline have
`article.md` plus a hand-curated `assets/`, no PDF, `"source_pdf": null` —
treat them as done. Their `feature-image-*.jpg` intentionally has no manifest
entry; Step 4 uses it as `featuredImage`.

### Moving a topic between buckets

1. Step 2 finishes → `git mv in-progress/<TopicDir> done/unpublished/<TopicDir>`,
   as part of that task.
2. Blog publishes → `git mv done/unpublished/<TopicDir> done/published/<TopicDir>`.
   This companion PR is opened by the root Main Agent (`distribute` skill) from
   an independent worktree of this repo (branch `chore/publish-<topic>`), never
   by mutating the blog repo's `AI-Research/` submodule directly.

The manifest's `source_pdf` and every `images[].file` are repo-relative paths
baked in at parse time, and `git mv` doesn't rewrite them. After every move,
rewrite their bucket prefix to `<new-bucket>/<TopicDir>/...`, then re-run
`verify_manifest.py`. When re-parsing a topic that already sits in `done/`,
pass `--out-dir` and `--source-pdf-repo-path` with the bucket it is *already*
in.

## Running scripts

Run all scripts with `uv run python ...` from the repo root (dependencies and
Python version live in `pyproject.toml`). On `ModuleNotFoundError`, run
`uv sync`. Don't create virtual environments elsewhere.

## What to do when the user says...

| User says (roughly) | Do this |
|---|---|
| "針對 `<dir>` 開始 parse pdf" / "extract figures/tables from `<dir>`" | Run `pdf-figure-table-parser` on the PDF in `<dir>/` (`in-progress/`, or `done/...` when re-parsing). Output to `<dir>/assets/`. |
| "開始產生 blog" / "write the article for `<dir>`" | If no manifest but a PDF exists → run Step 1 in a subagent first. Then run `blog-writer` on `in-progress/<dir>/`; move to `done/unpublished/`, fix manifest paths, finish per "Finishing a task". |
| "開始處理 `<dir>`" / ambiguous ("do the pipeline for `<dir>`") | Step 1 (isolated in a subagent), then Step 2. |
| "哪些文章可以發布了？" / "what's ready to publish?" | List `done/unpublished/`. |
| "`<dir>` 已經發布了" / "mark `<dir>` as published" | `git mv` to `done/published/`, fix manifest paths, re-run `verify_manifest.py`. |

## Finishing a task

When the work is done and verified, publish it without asking:

1. Branch off `origin/main` inside an independent worktree (`.worktrees/<task-slug>`):
   `claude/<topic-slug>-article` for a new article, `chore/publish-<topic-slug>`
   for a publish move. Never commit to `main` (unless explicitly instructed otherwise).
   If this PR modifies any skill, script, or schema, update `AGENTS.md` in the same PR.
2. `git add` only the files this task touched (the topic directory). Other
   untracked topic directories belong to someone else's in-flight work.
3. Commit as `Add <TopicDir> article (parse + write), move to unpublished`
   (adapt the verb for other tasks).
4. Push and open the PR with `gh pr create --base main`. The body has:
   - `## Summary`: what ran, parser flags/overrides used, `Render zoom` from
     the build log, and the crops' pixel-width range.
   - `## Notes`: low-confidence crops, plus the items listed in `blog-writer`'s
     "Definition of done".
5. Report the PR URL.
