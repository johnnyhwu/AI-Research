# AI-Research

The **content repo** of the DataSci Ocean blog pipeline: source papers, the
author's discussion notes, and the `article.md` files written from them. Two
steps run here:

| Step | Input → output | Skill (sole source of truth for how to run it) |
|---|---|---|
| 1. Parser | PDF → `assets/image-manifest.json` + `assets/images/` | `.agents/skills/pdf-figure-table-parser/SKILL.md` |
| 2. Writer + Reviewers | notes + manifest text → `article.md` | `.agents/skills/blog-writer/SKILL.md` |

Downstream, the Hugo repo `johnnyhwu/johnnyhwu.github.io` ("the publisher" in
the skills) turns a finished `article.md` into a bilingual post. Nothing in
this repo runs, builds or edits Hugo.

This file covers scope, red lines, directories and delivery. How to parse,
write and review lives only in the skills.

## Scope: what this repo's agent does and doesn't do

| This repo's agent | Root Main Agent |
|---|---|
| Parse, write, review and verify topics in this repo | Create the worktree and dispatch the task |
| Move a finished topic `in-progress/` → `done/unpublished/` in the article PR | Move `done/unpublished/` → `done/published/` after the blog post ships (`distribute` skill, companion PR) |
| Commit, push, open the PR, report its URL | Review and **merge** the PR, remove the worktree and branch |
| Write a synthesis article from the supplied material | Assemble that material (`wiki-sources.md` + `notes.md`) from the concept wiki (`synthesize` skill) |

- Never edit another repo, upstream or downstream, or this repo through the
  blog repo's `AI-Research/` submodule.
- Never merge your own PR, and never delete a worktree or branch.
- If the user directly asks this repo's agent to mark a topic published, do the
  move here (see "Moving a topic between buckets"). It is still a PR.

## Red lines

1. **Step 1 finishes before Step 2 starts.** A topic with a PDF but no manifest
   gets Step 1 first. Don't ask, don't skip it.
2. **Step 1 never opens the notes.** It judges visuals from the paper alone;
   what the author wants written is Step 2's concern.
3. **Step 2 never reads the source PDF and never opens an image.** Its facts
   come only from the notes, and its figure context only from the manifest's
   text fields. It embeds only paper figures and tables the notes mention.
4. **Run Step 1 in a dedicated subagent whenever Step 2 follows in the same
   task**, returning only the parser skill's "Subagent Return Contract", so PDF
   text can't leak into Step 2. Debugging a parse belongs in that subagent too.
5. **Image pixels stay out of the main context.** Step 1's visual check goes
   through a subagent on downscaled thumbnails. If the Step 1 subagent can't
   launch one itself, the main agent launches it on the thumbnail folder.
6. **Both quality bars, never one for the other.** `article.md` keeps every
   substantive point of the notes with honest epistemic boundaries, *and* reads
   as a linear, easy-to-follow teaching narrative in Taiwan Traditional Chinese.
   Definition: `blog-writer`, "Core Mission".
7. **Fail loud.** A manifest `id` that doesn't exist, or a failing check, is a
   problem to surface, never to paper over.
8. **Contract strings stay verbatim.** The `NO-MANIFEST` and
   `SYNTHESIS-ARTICLE` first-line comments (exact text in `blog-writer`,
   "Inputs and modes") are matched literally by scripts and other repos. The
   "Step 3" inside `NO-MANIFEST` is part of the string.
9. **Never print or commit credentials** (`.env`, keys, tokens). Never
   `git add` symlinks to shared tooling (`.venv`, `.env`, `.tools`) or files
   the task didn't produce. The tracked `.claude/skills` symlink is the one
   exception; leave it as it is.

## Topic directories

Each source document has one directory, in one of three buckets. Topics under
`done/` sit **two** levels down (`done/published/SkillOpt/`, never
`done/SkillOpt/`).

- **`in-progress/<TopicDir>/`**: no `article.md` yet. New topics start here.
- **`done/unpublished/<TopicDir>/`**: `article.md` exists, no blog post yet.
  This is the publishing queue.
- **`done/published/<TopicDir>/`**: the blog post exists. Touch only to fix an
  already-published topic.

```
<bucket>/<TopicDir>/
  <paper>.pdf                                 # source PDF, real filename kept
  <notes>.<ext>                               # author's notes: .md / .txt / .json, or a visual .html note
  wiki-sources.md + notes.md                  # synthesis topics only: replaces PDF + notes
  assets/image-manifest.json, assets/images/  # Step 1 output
  assets/diagrams/*.svg                       # Step 2, optional: conceptual SVGs
  article.md                                  # Step 2 output
```

Keep the `<TopicDir>` name you were given. `<topic-slug>` is its lowercase,
hyphenated form.

What's in the directory decides the route (first match wins):

| Directory contains | Route |
|---|---|
| `wiki-sources.md` + `notes.md` | Step 2 only, in its synthesis mode |
| PDF + notes (any format) | Step 1 (skip if the manifest exists and passes `verify_manifest.py`), then Step 2 |
| Notes, no PDF | Step 2 only, in its `NO-MANIFEST` mode |
| PDF, no notes | Step 1 only, topic stays where it is; report that Step 2 needs notes |

Known exceptions under `done/published/`; treat them as finished:
- `SkillOpt/` keeps its Step 1 output in `parsed/assets/`, not `assets/`.
- Topics that predate the PDF pipeline have no PDF, a hand-curated `assets/`
  and `"source_pdf": null`. Their `feature-image*` files intentionally have no
  manifest entry.

### Topics that aren't in your worktree

New topic folders often sit untracked in the main clone's `in-progress/`, so a
fresh worktree doesn't have them. Copy the folder you were asked to process
into your worktree's `in-progress/`. Leave the original where it is, and never
touch other untracked topics: they are someone else's in-flight work. (The main
clone is the first entry of `git worktree list`.)

### Moving a topic between buckets

1. `git mv <old-bucket>/<TopicDir> <new-bucket>/<TopicDir>` (plain `mv` if the
   folder isn't tracked yet).
2. If it has a manifest, rewrite the bucket prefix in `source_pdf` (unless
   `null`) and in every `images[].file`. They are repo-relative paths that
   `git mv` doesn't touch.
3. Re-run `verify_manifest.py` (exit 0). It checks `images[].file` only, so
   confirm yourself that `source_pdf` exists. Without a manifest, skip 2 and 3.

### Re-parsing a topic that already has an article

Use the bucket it is *currently* in for every path you pass to the parser, and
leave the topic there. The rebuild overwrites the manifest, and ids can shift,
so re-run `verify_article.py --manifest` as well (it matches the paper's
Figure/Table number in each caption's source note against the manifest, which
exposes a shifted id) and fix every mismatch. An embedded image whose source
note has no number isn't covered: compare its manifest caption by hand.

## What to do when the user says...

| User says (roughly) | Do this |
|---|---|
| "針對 `<dir>` 開始 parse pdf" / "extract figures/tables from `<dir>`" | Step 1 only, into `<dir>/assets/`, in whichever bucket `<dir>` sits, then "Finishing a task". |
| "開始產生 blog" / "write the article for `<dir>`" / "開始處理 `<dir>`" / "do the pipeline for `<dir>`" | Follow the route table above. Once `article.md` is done, move the topic from `in-progress/` to `done/unpublished/`, then "Finishing a task". |
| "哪些文章可以發布了？" / "what's ready to publish?" | List `done/unpublished/`. |
| "`<dir>` 已經發布了" / "mark `<dir>` as published" | Move `done/unpublished/<dir>` → `done/published/<dir>`, then "Finishing a task". |
| Gives a `https://share.gemini.google/...` link to add discussion notes | Ingest the HTML note into `in-progress/<TopicDir>/<notes>.html` (handled by Root Main Agent's `scripts/import_gemini_notes.py`); if it covers a paper (e.g. arXiv ID in session/HTML), also download `<paper>.pdf` into the same folder so Step 1 can run later. |

## Running scripts

Run everything as `uv run python <script>` from the root of your worktree.
Python version and dependencies live in `.python-version` and `pyproject.toml`;
on `ModuleNotFoundError` run `uv sync`. The worktree's own `.venv`, which `uv`
manages, is the only environment: never install globally or build another.

This repo has no CI. Unit tests cover only the parser's caption separators
(`uv run python -m unittest discover -s .agents/skills/pdf-figure-table-parser/tests`);
run them after changing `pdf_parser_lib.py`. The topic gates are `verify_manifest.py` (Step 1,
in the parser skill's `scripts/`) and `verify_article.py` (Step 2, in
`blog-writer`'s `scripts/`). When you change a script, also run both over the
`done/` topics before and after the change and compare: every topic exits 0,
but older ones still print `verify_article.py` warnings, so look for *new*
ones. Those gates only read committed
output, so after changing an extraction script also re-parse a sample paper to
a scratch folder with the old and new code and compare the manifests.

## Finishing a task

Once every gate that applies to the topic exits 0 and `verify_article.py` has no
unaddressed warnings, open the PR without asking. This includes parse-only
tasks. If an old topic fails for a reason that predates your change, leave that
and disclose it in `## Notes`.


1. **Branch.** Work in an independent worktree (`.worktrees/<task-slug>`)
   branched off `origin/main`, never on `main`. Use the branch you were
   dispatched on. If you have to create one: `claude/<topic-slug>-article` for
   an article, `chore/publish-<topic-slug>` for a publish move.
2. **Stage** only the files this task touched, normally one topic directory. A
   script fix the topic needed goes in the same PR, called out in `## Notes`. A
   PR that changes a skill, script or schema also updates `AGENTS.md` wherever
   it is affected.
3. **Commit**, e.g. `Add <TopicDir> article (parse + write), move to unpublished`.
4. **Sync, push, open:** `git fetch origin && git merge origin/main`, re-run
   the checks if the merge touched your files, push, `gh pr create --base main`.
   PR body:
   - `## Summary`: what ran. For Step 1: flags and overrides, the `Render zoom`
     from the build log, and the crops' pixel-width range.
   - `## Notes`: low-confidence crops, plus the items in `blog-writer`'s
     "Definition of Done".
5. **Report the PR URL and stop.** Merging and cleanup belong to the Root Main
   Agent.
