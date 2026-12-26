#!/usr/bin/env python3
"""
Quality-check an article.md produced by the blog-writer skill. Pure text/JSON
inspection -- never opens any image, and doesn't need the source PDF either.

Checks:
  - the trailing ```figure-map``` fenced block is valid JSON
  - every id in figure-map is referenced in the body (![...](img-NNN)) and
    vice versa -- no orphans in either direction
  - every figure-map entry has the required keys
  - if --manifest is given: every referenced id actually exists in the
    manifest, and references_manifest_caption matches the manifest's own
    caption verbatim
  - no Hugo-style {{< ... >}} / {{% ... %}} shortcode syntax anywhere
  - the NO-MANIFEST or SYNTHESIS-ARTICLE first line, if present, is used
    consistently (empty figure-map, no img- references in the body)
  - every referenced assets/diagrams/*.svg exists
  - a "## 前言" heading exists (should be the first ## section, right after
    the title) and a "## 結論" heading exists (should be the last ## section
    before the figure-map block)
  - exactly one top-level "# " heading in the whole file (the title) -- a
    second one usually means a tangential/independent theme got promoted to
    H1 instead of nested as ## with its own sub-topics as ###
  - a rough CJK-density check on the prose, as a signal the file may have
    come out in English (or some other non-Chinese-majority language) by
    mistake
  - half-width , ; : ? ! sitting between CJK characters instead of full-width
    ，；：？！ (outside code/math/URLs, and not a digit-to-digit thousands
    separator)
  - visible captions (*圖 N — / *表 N —) numbered 1, 2, 3... in article order,
    and the paper's own "Table N" / "Figure N" labels kept out of the prose
    (only the caption's source note, or a "論文 Table N" pointer, may use them)
  - every 〈...〉 section pointer names a heading that exists, and no
    relative pointer (下一節, 上一節, 前一節) that breaks when sections move
  - one spelling per word: 占/佔, 裡/裏, 著/着 not mixed
  - if --manifest names a source PDF: a `**來源**：` line with a link to the paper sits right under the title
    (without it the published post has no link to the paper it walks through)

Usage:
    python verify_article.py path/to/article.md [--manifest path/to/image-manifest.json]

Exits non-zero if any ERROR-level finding is present. WARNING-level findings
are printed but don't affect the exit code.
"""
import argparse
import json
import re
import sys

from pathlib import Path

IMG_REF_RE = re.compile(r"!\[[^\]]*\]\((img-[0-9]+)\)")
SVG_REF_RE = re.compile(r"!\[[^\]]*\]\((assets/diagrams/[^)]+\.svg)\)")
H1_HEADING_RE = re.compile(r"^#\s+(.*)$", re.MULTILINE)
H2_HEADING_RE = re.compile(r"^##\s+(.*)$", re.MULTILINE)
HUGO_SHORTCODE_RE = re.compile(r"\{\{[%<].*?[%>]\}\}", re.DOTALL)
FIGURE_MAP_RE = re.compile(r"```figure-map\s*\n(.*?)\n```", re.DOTALL)
NO_MANIFEST_LINE = "<!-- NO-MANIFEST: figures referenced descriptively; Step 3 must match manually -->"
SYNTHESIS_ARTICLE_LINE = "<!-- SYNTHESIS-ARTICLE: no PDF figures; generated from concept-wiki synthesis -->"
REQUIRED_KEYS = {"id", "references_manifest_caption", "why_used", "agent_match_hint"}
CJK_RE = re.compile(r"[一-鿿]")
VISIBLE_CHAR_RE = re.compile(r"\S")

CODE_FENCE_RE = re.compile(r"^(`{3,}).*?\n.*?^\1\s*$", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
# Already-correct math. Stripped before scanning, or every correct $s_v$
# reports itself.
MATH_SPAN_RE = re.compile(r"\$\$.*?\$\$|\$[^$\n]+?\$", re.DOTALL)
# A URL path segment ("/i_benchmarked_o...") looks like a subscript.
URL_RE = re.compile(r"<https?://[^>]+>|https?://\S+|\]\([^)]*\)")
# Image alt text is read aloud by screen readers, where LaTeX would be
# strictly worse -- notation stays plain prose there, so don't flag it.
IMAGE_ALT_RE = re.compile(r"!\[[^\]]*\]")
# Notation the Writer left as raw text instead of $...$. The publisher only
# converts delimiters mechanically, so anything missed here becomes a manual
# judgement call in the other repo -- and usually gets shipped raw.
# Deliberately narrow: "Figure 2", "B.2", "5xx" and snake_case identifiers
# must NOT match.
RAW_NOTATION_RES = [
    (re.compile(r"[α-ωΑ-Ω][\^_]"), "Greek letter with a sub/superscript"),
    (re.compile(r"[α-ωΑ-Ω]\d"), "Greek letter with an index digit"),
    (re.compile(r"\b[A-Za-z][\^_][A-Za-z0-9{]"), "single letter with a sub/superscript"),
    (re.compile(r"\b\d+\^\d"), "numeric power"),
    (re.compile(r"\b[A-Za-z]\*\s*="), "starred symbol in an assignment"),
]


def check_raw_notation(body, warnings):
    """Notation still sitting in the prose/tables as raw text."""
    prose = MATH_SPAN_RE.sub(" ", CODE_FENCE_RE.sub(" ", body))
    prose = URL_RE.sub(" ", IMAGE_ALT_RE.sub(" ", INLINE_CODE_RE.sub(" ", prose)))
    hits = []
    for pattern, kind in RAW_NOTATION_RES:
        for m in pattern.finditer(prose):
            snippet = prose[max(0, m.start() - 12):m.end() + 12].replace("\n", " ")
            hits.append(f"{kind}: ...{snippet.strip()}...")
    if hits:
        warnings.append(
            f"{len(hits)} raw math notation span(s) outside code/$...$ -- write "
            "notation as $...$ so the publisher only has to swap delimiters. Prose AND "
            "table cells count. " + " | ".join(hits[:3])
        )


# Half-width , ; : ? ! doing a Chinese comma/semicolon/colon/question-mark/
# exclamation-mark's job. Only flags one sitting directly between two CJK
# characters (or CJK-then-space-then-CJK for the trailing ones), so an
# English clause, a "vs." abbreviation, a thousands separator (4,000), or
# punctuation inside code/math/a URL never matches.
HALF_WIDTH_PUNCT_RE = re.compile(
    r"[一-鿿][,;:]|[,;:][一-鿿]"
    r"|[一-鿿][?!](?!\S)|(?<!\S)[?!][一-鿿]"
)


def check_half_width_punctuation(body, warnings):
    """Half-width ASCII punctuation used as Chinese sentence punctuation."""
    prose = MATH_SPAN_RE.sub(" ", CODE_FENCE_RE.sub(" ", body))
    prose = URL_RE.sub(" ", IMAGE_ALT_RE.sub(" ", INLINE_CODE_RE.sub(" ", prose)))
    hits = []
    for m in HALF_WIDTH_PUNCT_RE.finditer(prose):
        snippet = prose[max(0, m.start() - 10):m.end() + 10].replace("\n", " ")
        hits.append(snippet.strip())
    if hits:
        warnings.append(
            f"{len(hits)} half-width , ; : ? ! spot(s) sitting in Chinese prose -- "
            "use full-width ，；：？！ instead (writing-style.md's full-width-"
            "punctuation rule). " + " | ".join(hits[:5])
        )


CAPTION_LINE_RE = re.compile(r"^\*(圖|表) (\d+) —", re.MULTILINE)
# "Table 9" / "Figure 4" in prose, unless it's introduced as the paper's own
# label ("論文 Table 9", "原始論文 Figure 4").
PAPER_LABEL_RE = re.compile(r"(?<!論文 )\b(?:Table|Figure) \d+\b")


def check_figure_labels(body, warnings):
    """Sequential visible captions; no stray paper-numbered labels in prose."""
    for label in ("圖", "表"):
        nums = [int(n) for k, n in CAPTION_LINE_RE.findall(body) if k == label]
        if nums != list(range(1, len(nums) + 1)):
            warnings.append(
                f"{label} captions are numbered {nums}, expected 1..{len(nums)} in article "
                "order (figure-map-schema.md, \"Numbering\")."
            )
    prose = CODE_FENCE_RE.sub(" ", body)
    prose = INLINE_CODE_RE.sub(" ", prose)
    prose = "\n".join(l for l in prose.split("\n") if not CAPTION_LINE_RE.match(l))
    hits = [prose[max(0, m.start() - 10):m.end() + 10].replace("\n", " ").strip()
            for m in PAPER_LABEL_RE.finditer(prose)]
    if hits:
        warnings.append(
            f"{len(hits)} paper-numbered label(s) in prose -- refer to embedded visuals by the "
            "article's own 表 N / 圖 N, and write the paper's number only as \"論文 Table N\". "
            + " | ".join(hits[:5])
        )


SECTION_REF_RE = re.compile(r"〈([^〉]+)〉")
RELATIVE_REF_RE = re.compile(r"(下一節|上一節|前一節)")
HEADING_LINE_RE = re.compile(r"^#{1,6}\s+(.*)$", re.MULTILINE)
VARIANT_PAIRS = [("占", "佔"), ("裡", "裏"), ("著", "着")]


def check_cross_references(prose, warnings):
    """〈heading〉 pointers resolve; no relative pointers; one spelling per word."""
    body = CODE_FENCE_RE.sub(" ", prose)
    headings = {h.strip() for h in HEADING_LINE_RE.findall(body)}
    dangling = sorted({r for r in SECTION_REF_RE.findall(body) if r.strip() not in headings})
    if dangling:
        warnings.append(
            f"{len(dangling)} 〈...〉 pointer(s) name no heading -- copy the heading text exactly: "
            + " | ".join(dangling[:5])
        )
    rel = [body[max(0, m.start() - 12):m.end() + 6].replace("\n", " ").strip()
           for m in RELATIVE_REF_RE.finditer(body)]
    if rel:
        warnings.append(
            f"{len(rel)} relative pointer(s) -- name the section as 〈heading〉 instead, so the "
            "pointer survives a reorder: " + " | ".join(rel[:5])
        )
    for a, b in VARIANT_PAIRS:
        if a in body and b in body:
            warnings.append(f"both {a} and {b} appear -- pick one spelling for the whole article.")


PIPELINE_LEAK_RE = re.compile(r"(?:筆記作者|筆記未載明|這份筆記|原始筆記|筆記裡)")
NOTE_DUMP_HEADING_RE = re.compile(r"^#{2,6}\s+(?:【概念\s*\d+】|\[Q\d+\]|Q\d+[:：])", re.MULTILINE)
BACK_TO_BACK_IMG_RE = re.compile(
    r"!\[[^\]]*\]\((?:img-\d+|assets/diagrams/[^)]+\.svg)\)(?:\n\*[^\n]+\*)?\s*\n\s*!\[[^\]]*\]\((?:img-\d+|assets/diagrams/[^)]+\.svg)\)"
)


def check_pedagogical_hygiene(prose, warnings):
    """Catch conversion-breaking math-in-lists, pipeline leaks, back-to-back images, and Q&A-dump headings."""
    clean = CODE_FENCE_RE.sub(" ", prose)

    # 1. Display math $$...$$ nested inside a list item (breaks the publisher's mechanical conversion)
    in_list = False
    math_in_list_lines = []
    for lineno, line in enumerate(clean.split("\n"), start=1):
        stripped = line.lstrip()
        if not stripped:
            in_list = False
            continue
        if re.match(r"^(?:[-*+]|\d+\.)\s+", stripped):
            in_list = True
            if "$$" in stripped:
                math_in_list_lines.append(lineno)
        elif in_list and line.startswith((" ", "\t")):
            if "$$" in stripped:
                math_in_list_lines.append(lineno)
        else:
            in_list = False
    if math_in_list_lines:
        warnings.append(
            f"Display math $$...$$ inside a list item at line(s) {math_in_list_lines[:5]} -- "
            "close the list and put $$...$$ at top level so the publisher can convert delimiters cleanly."
        )

    # 2. Pipeline-leak wording in reader-facing prose
    leaks = [clean[max(0, m.start() - 8):m.end() + 8].replace("\n", " ").strip()
             for m in PIPELINE_LEAK_RE.finditer(clean)]
    if leaks:
        warnings.append(
            f"{len(leaks)} pipeline-leak phrase(s) (筆記作者/這份筆記/...) -- the reader has no notes; "
            "rephrase as 本文/論文並未交代 or drop it: " + " | ".join(leaks[:5])
        )

    # 3. Back-to-back images with no guiding prose between them
    b2b = BACK_TO_BACK_IMG_RE.findall(clean)
    if b2b:
        warnings.append(
            f"{len(b2b)} pair(s) of back-to-back images with no prose between them -- "
            "unpack the first visual and set up the next one so the reader knows how to read each."
        )

    # 4. Note-dump / Q&A-log heading artifacts
    dump_headings = NOTE_DUMP_HEADING_RE.findall(clean)
    if dump_headings:
        warnings.append(
            f"{len(dump_headings)} note-dump/Q&A heading(s) ({', '.join(dump_headings[:4])}) -- "
            "fold concept explanations inline into the main narrative instead of cloning a Q&A/concept appendix."
        )


def load_manifest_ids_and_captions(path):
    with open(path, encoding="utf-8") as f:
        manifest = json.load(f)
    return {img["id"]: img.get("caption") for img in manifest.get("images", [])}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("article", help="Path to article.md")
    ap.add_argument("--manifest", default=None, help="Path to image-manifest.json (omit for NO-MANIFEST and SYNTHESIS-ARTICLE articles)")
    args = ap.parse_args()

    with open(args.article, encoding="utf-8") as f:
        text = f.read()

    errors = []
    warnings = []

    no_manifest_mode = text.lstrip().startswith((NO_MANIFEST_LINE, SYNTHESIS_ARTICLE_LINE))

    body_ids = set(IMG_REF_RE.findall(text))
    article_dir = Path(args.article).resolve().parent
    for svg_rel in sorted(set(SVG_REF_RE.findall(text))):
        if not (article_dir / svg_rel).is_file():
            errors.append(f"Body references missing SVG diagram: {svg_rel}")

    fm_match = FIGURE_MAP_RE.search(text)
    if not fm_match:
        errors.append("No ```figure-map``` fenced block found (or it isn't the last thing in the file).")
        figure_map = []
    else:
        try:
            figure_map = json.loads(fm_match.group(1))
        except json.JSONDecodeError as e:
            errors.append(f"figure-map block is not valid JSON: {e}")
            figure_map = []
        if not isinstance(figure_map, list):
            errors.append("figure-map block must be a JSON array.")
            figure_map = []

    fm_ids = set()
    for i, entry in enumerate(figure_map):
        if not isinstance(entry, dict):
            errors.append(f"figure-map[{i}] is not a JSON object.")
            continue
        missing = REQUIRED_KEYS - set(entry.keys())
        if missing:
            errors.append(f"figure-map[{i}] (id={entry.get('id', '?')}) missing keys: {missing}")
        eid = entry.get("id")
        if eid:
            if eid in fm_ids:
                errors.append(f"duplicate id in figure-map: {eid}")
            fm_ids.add(eid)

    if no_manifest_mode:
        if fm_ids or body_ids:
            errors.append(
                "File starts with the NO-MANIFEST comment, but figure-map/body still reference "
                f"manifest ids (figure-map: {fm_ids or 'none'}, body: {body_ids or 'none'}). "
                "NO-MANIFEST articles must reference figures descriptively in prose only, with an "
                "empty figure-map."
            )
    else:
        orphan_body = body_ids - fm_ids
        orphan_fm = fm_ids - body_ids
        if orphan_body:
            errors.append(f"Body references ids missing from figure-map: {sorted(orphan_body)}")
        if orphan_fm:
            errors.append(f"figure-map has ids never referenced in the body: {sorted(orphan_fm)}")

    if HUGO_SHORTCODE_RE.search(text):
        errors.append("Found Hugo-style {{< ... >}} / {{% ... %}} shortcode syntax -- that belongs in the downstream Hugo repo, not here.")

    if args.manifest:
        manifest_captions = load_manifest_ids_and_captions(args.manifest)
        for entry in figure_map:
            if not isinstance(entry, dict):
                continue
            eid = entry.get("id")
            if eid is None:
                continue
            if eid not in manifest_captions:
                errors.append(f"figure-map id {eid!r} does not exist in the manifest -- never invent an id.")
                continue
            manifest_caption = manifest_captions[eid]
            claimed = entry.get("references_manifest_caption")
            if manifest_caption is not None and claimed != manifest_caption:
                errors.append(
                    f"{eid}: references_manifest_caption doesn't match the manifest's caption verbatim "
                    "(it must copy the manifest field exactly, untranslated, for the publisher's join to work)."
                )
    elif not no_manifest_mode and fm_ids:
        warnings.append("No --manifest given -- skipped cross-checking figure-map ids/captions against the manifest.")

    if args.manifest:
        with open(args.manifest, encoding="utf-8") as f:
            source_pdf = json.load(f).get("source_pdf")
        head = "\n".join(text.lstrip().split("\n")[:6])
        if source_pdf and not re.search(r"^\*\*來源\*\*：.*\]\(https?://", head, re.M):
            warnings.append("No `**來源**：[<paper title>](<link>)` line under the title. Take the link from the notes, "
                            "or build it from an arXiv-style PDF filename (2607.01874v1.pdf); with neither, say so "
                            "in the PR Notes.")

    # Rough CJK-density check on the prose, excluding the figure-map block itself.
    prose = text[: fm_match.start()] if fm_match else text
    # Headings inside code fences ("# comment" lines) aren't headings.
    heading_text = CODE_FENCE_RE.sub("", prose)

    h1_headings = H1_HEADING_RE.findall(heading_text)
    if len(h1_headings) > 1:
        errors.append(
            f"Found {len(h1_headings)} top-level '# ' headings ({h1_headings[1:]}), "
            "expected exactly 1 (the title). A tangential/independent theme belongs "
            "at '##' with its own sub-topics nested as '###', not promoted to a "
            "second '#'."
        )

    headings = H2_HEADING_RE.findall(heading_text)
    if not any("前言" in h for h in headings):
        errors.append("No \"## 前言\" heading found -- the article needs an explicit, concise intro section.")
    elif "前言" not in headings[0]:
        warnings.append("\"## 前言\" exists but isn't the first ## section -- it should come right after the title.")
    if not any("結論" in h for h in headings):
        errors.append("No \"## 結論\" heading found -- the article needs an explicit, concise conclusion section.")
    elif "結論" not in headings[-1]:
        warnings.append("\"## 結論\" exists but isn't the last ## section -- it should be the final section before figure-map.")

    check_raw_notation(text, warnings)
    check_half_width_punctuation(text, warnings)
    check_figure_labels(prose, warnings)
    check_cross_references(prose, warnings)
    check_pedagogical_hygiene(prose, warnings)

    visible = VISIBLE_CHAR_RE.findall(prose)
    cjk = CJK_RE.findall(prose)
    if len(visible) > 200:  # skip the check on trivially short files
        ratio = len(cjk) / len(visible)
        if ratio < 0.3:
            warnings.append(
                f"Only {ratio:.0%} of visible characters in the prose are CJK -- this article is "
                "supposed to be written in Traditional Chinese (Taiwan usage). Double-check it didn't "
                "come out in English."
            )

    for w in warnings:
        print("WARNING:", w)
    if errors:
        print("\nERRORS:", file=sys.stderr)
        for e in errors:
            print(" -", e, file=sys.stderr)
        sys.exit(1)
    print("All checks passed.")


if __name__ == "__main__":
    main()
