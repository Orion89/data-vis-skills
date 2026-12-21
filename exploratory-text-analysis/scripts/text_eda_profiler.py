#!/usr/bin/env python3
"""text_eda_profiler.py — corpus triage for the exploratory-text-analysis skill.

Inspects a text corpus (CSV, JSONL, or TXT files) and reports the key EDA
metrics an analyst needs BEFORE choosing a visualization: volume and length
distributions, lexical richness, presence of timestamps and metadata columns,
and social-entity hints (URLs, mentions, hashtags, proper nouns). It then
recommends which reference module and visual patterns of the
`exploratory-text-analysis` skill fit the corpus properties.

Usage:
    python text_eda_profiler.py CORPUS_PATH [options]

The script uses only the Python standard library. See --help for options.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Sequence

# ---------------------------------------------------------------------------
# Lexical resources
# ---------------------------------------------------------------------------

STOPWORDS: frozenset[str] = frozenset(
    """
    a about after again against all also am an and any are as at be because
    been before being below between both but by can did do does doing down
    during each few for from further had has have having he her here hers
    herself him himself his how i if in into is it its itself just me more
    most my myself no nor not of off on once only or other our ours ourselves
    out over own same she should so some such than that the their theirs
    them themselves then there these they this those through to too under
    until up very was we were what when where which while who whom why will
    with you your yours yourself yourselves
    """.split()
)

DATE_FORMATS: Sequence[str] = (
    "%Y-%m-%d",
    "%Y-%m-%dT%H:%M:%S",
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%dT%H:%M:%SZ",
    "%d/%m/%Y",
    "%m/%d/%Y",
    "%Y/%m/%d",
    "%d-%m-%Y",
    "%d %b %Y",
    "%b %d, %Y",
    "%Y-%m",
    "%Y",
)

TEXT_COLUMN_CANDIDATES: Sequence[str] = (
    "text", "body", "content", "description", "review", "comment",
    "message", "post", "tweet", "document", "doc", "paragraph", "title_text",
)
DATE_COLUMN_CANDIDATES: Sequence[str] = (
    "date", "timestamp", "datetime", "time", "published", "created",
    "pub_date", "publication_date", "day", "week", "month",
)
LABEL_COLUMN_CANDIDATES: Sequence[str] = (
    "label", "sentiment", "rating", "stars", "score", "polarity",
    "category", "class", "target",
)
SENTIMENT_LIKE_VALUES: frozenset[str] = frozenset(
    {"positive", "negative", "neutral", "pos", "neg", "neu", "mixed",
     "1", "2", "3", "4", "5", "0.0", "0.25", "0.5", "0.75", "1.0"}
)
SPEAKER_COLUMN_CANDIDATES: Sequence[str] = (
    "speaker", "author", "user", "turn", "utterance", "participant",
)
THREAD_COLUMN_CANDIDATES: Sequence[str] = (
    "thread", "thread_id", "forum", "discussion", "reply_to", "parent_id",
    "conversation", "conversation_id",
)

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")
URL_RE = re.compile(r"https?://\S+|www\.\S+")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
HASHTAG_RE = re.compile(r"#\w+")
MENTION_RE = re.compile(r"@\w+")
PROPER_RE = re.compile(r"\b[A-Z][a-z]{2,}\b")

# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------


@dataclass
class CorpusMetrics:
    """All metrics produced by the profiler for one corpus."""

    path: str
    format: str
    n_docs: int = 0
    # volume
    total_chars: int = 0
    total_words: int = 0
    mean_words: float = 0.0
    median_words: float = 0.0
    min_words: int = 0
    max_words: int = 0
    p25_words: float = 0.0
    p75_words: float = 0.0
    length_buckets: dict[str, int] = field(default_factory=dict)
    # lexical
    unique_tokens: int = 0
    global_ttr: float = 0.0
    mean_doc_ttr: float = 0.0
    root_ttr: float = 0.0
    hapax_ratio: float = 0.0
    top_words: list[tuple[str, int]] = field(default_factory=list)
    # structure / metadata
    columns: list[str] = field(default_factory=list)
    text_column: str = ""
    date_column: str = ""
    date_parsed_fraction: float = 0.0
    date_min: str = ""
    date_max: str = ""
    date_span_days: int = 0
    label_columns: list[str] = field(default_factory=list)
    sentiment_like_columns: list[str] = field(default_factory=list)
    speaker_columns: list[str] = field(default_factory=list)
    thread_columns: list[str] = field(default_factory=list)
    categorical_columns: dict[str, int] = field(default_factory=dict)
    # entity / social hints
    proper_noun_ratio: float = 0.0
    url_count: int = 0
    email_count: int = 0
    hashtag_count: int = 0
    mention_count: int = 0
    digit_ratio: float = 0.0


def tokenize(text: str) -> list[str]:
    """Lowercased alphabetic tokens (apostrophes and hyphens kept inside)."""
    return TOKEN_RE.findall(text.lower())


def length_bucket(word_count: int) -> str:
    if word_count < 100:
        return "<100 words"
    if word_count < 500:
        return "100-499 words"
    if word_count < 2000:
        return "500-1999 words"
    if word_count < 10000:
        return "2000-9999 words"
    return ">=10000 words"


def percentile(sorted_values: list[float], q: float) -> float:
    """Linear-interpolation percentile on an already-sorted list."""
    if not sorted_values:
        return 0.0
    idx = (len(sorted_values) - 1) * q
    lo = math.floor(idx)
    hi = math.ceil(idx)
    if lo == hi:
        return float(sorted_values[lo])
    frac = idx - lo
    return float(sorted_values[lo] * (1 - frac) + sorted_values[hi] * frac)


def parse_date(value: str) -> datetime | None:
    """Try the known formats plus ISO parsing; return None on failure."""
    text = value.strip()
    if not text:
        return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        return None

# ---------------------------------------------------------------------------
# Loaders
# ---------------------------------------------------------------------------


def load_csv(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    import csv

    with path.open(newline="", encoding="utf-8-sig", errors="replace") as handle:
        reader = csv.DictReader(handle)
        rows = [dict(row) for row in reader]
        columns = list(reader.fieldnames or [])
    return rows, columns


def load_jsonl(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    rows: list[dict[str, Any]] = []
    columns: list[str] = []
    seen: set[str] = set()
    with path.open(encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            if not isinstance(record, dict):
                record = {"text": str(record)}
            rows.append(record)
            for key in record:
                if key not in seen:
                    seen.add(key)
                    columns.append(key)
    return rows, columns


def load_txt(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    """A single TXT file is one document; a directory yields one doc per file."""
    rows: list[dict[str, Any]] = []
    if path.is_dir():
        for file in sorted(path.glob("*.txt")):
            rows.append({"text": file.read_text(encoding="utf-8", errors="replace"),
                         "source_file": file.name})
    else:
        rows.append({"text": path.read_text(encoding="utf-8", errors="replace"),
                     "source_file": path.name})
    return rows, ["text", "source_file"]


def pick_text_column(rows: list[dict[str, Any]], columns: list[str],
                     override: str) -> str:
    if override:
        if override not in columns and columns:
            raise SystemExit(
                f"error: text column '{override}' not found; available: {', '.join(columns)}"
            )
        return override
    lowered = {c.lower(): c for c in columns}
    for candidate in TEXT_COLUMN_CANDIDATES:
        if candidate in lowered:
            return lowered[candidate]
    # Fall back to the string column with the most non-empty values.
    best_col, best_score = "", -1
    for col in columns:
        score = sum(1 for row in rows
                    if isinstance(row.get(col), str) and row.get(col, "").strip())
        if score > best_score:
            best_col, best_score = col, score
    if best_score <= 0:
        raise SystemExit("error: no usable text column found (use --text-col).")
    return best_col


def first_candidate_column(columns: list[str], candidates: Sequence[str]) -> list[str]:
    lowered = {c.lower(): c for c in columns}
    return [lowered[c] for c in candidates if c in lowered]


# ---------------------------------------------------------------------------
# Metric computation
# ---------------------------------------------------------------------------


def compute_metrics(path: Path, text_col_override: str) -> CorpusMetrics:
    fmt = path.suffix.lower() if path.is_file() else "dir"
    if fmt == ".csv":
        rows, columns = load_csv(path)
    elif fmt == ".jsonl":
        rows, columns = load_jsonl(path)
    elif fmt in {".txt", ""} or path.is_dir():
        rows, columns = load_txt(path)
    else:
        raise SystemExit(f"error: unsupported format '{fmt}' (use CSV, JSONL, or TXT).")

    if not rows:
        raise SystemExit("error: corpus is empty (no documents loaded).")

    text_col = pick_text_column(rows, columns, text_col_override)
    metrics = CorpusMetrics(path=str(path), format=fmt, n_docs=len(rows),
                            columns=columns, text_column=text_col)

    word_counts: list[int] = []
    doc_ttrs: list[float] = []
    global_counter: Counter[str] = Counter()
    proper_hits = 0
    token_total = 0
    digit_total = 0

    for row in rows:
        text = str(row.get(text_col) or "")
        tokens = tokenize(text)
        word_counts.append(len(tokens))
        metrics.total_words += len(tokens)
        global_counter.update(tokens)
        if tokens:
            doc_ttrs.append(len(set(tokens)) / len(tokens))
            first_is_capital = text.strip()[:1].isupper()
            for i, tok in enumerate(tokens):
                if tok and tok[0].isupper() and not (i == 0 and first_is_capital):
                    proper_hits += 1
                if tok.isdigit():
                    digit_total += 1
        token_total += len(tokens)
        metrics.url_count += len(URL_RE.findall(text))
        metrics.email_count += len(EMAIL_RE.findall(text))
        metrics.hashtag_count += len(HASHTAG_RE.findall(text))
        metrics.mention_count += len(MENTION_RE.findall(text))

    metrics.total_chars = sum(len(str(r.get(text_col) or "")) for r in rows)
    sorted_wc = sorted(word_counts)
    metrics.mean_words = statistics.fmean(word_counts) if word_counts else 0.0
    metrics.median_words = statistics.median(word_counts) if word_counts else 0.0
    metrics.min_words = sorted_wc[0] if sorted_wc else 0
    metrics.max_words = sorted_wc[-1] if sorted_wc else 0
    metrics.p25_words = percentile([float(v) for v in sorted_wc], 0.25)
    metrics.p75_words = percentile([float(v) for v in sorted_wc], 0.75)
    for bucket in ("<100 words", "100-499 words", "500-1999 words",
                   "2000-9999 words", ">=10000 words"):
        metrics.length_buckets[bucket] = 0
    for wc in word_counts:
        metrics.length_buckets[length_bucket(wc)] += 1

    metrics.unique_tokens = len(global_counter)
    metrics.global_ttr = (metrics.unique_tokens / metrics.total_words
                          if metrics.total_words else 0.0)
    metrics.mean_doc_ttr = statistics.fmean(doc_ttrs) if doc_ttrs else 0.0
    metrics.root_ttr = (metrics.unique_tokens / math.sqrt(metrics.total_words)
                        if metrics.total_words else 0.0)
    hapax = sum(1 for c in global_counter.values() if c == 1)
    metrics.hapax_ratio = hapax / metrics.unique_tokens if metrics.unique_tokens else 0.0
    metrics.top_words = [(w, c) for w, c in global_counter.most_common(40)
                         if w not in STOPWORDS][:15]
    metrics.proper_noun_ratio = proper_hits / token_total if token_total else 0.0
    metrics.digit_ratio = digit_total / token_total if token_total else 0.0

    # Metadata / structure detection (tabular formats only).
    if fmt in {".csv", ".jsonl"}:
        date_cols = first_candidate_column(columns, DATE_COLUMN_CANDIDATES)
        for col in date_cols:
            parsed = [parse_date(str(r.get(col) or "")) for r in rows]
            ok = [d for d in parsed if d is not None]
            if len(ok) >= max(3, 0.5 * len(rows)):
                metrics.date_column = col
                metrics.date_parsed_fraction = len(ok) / len(rows)
                metrics.date_min = min(ok).strftime("%Y-%m-%d")
                metrics.date_max = max(ok).strftime("%Y-%m-%d")
                metrics.date_span_days = (max(ok) - min(ok)).days
                break
        metrics.label_columns = first_candidate_column(columns, LABEL_COLUMN_CANDIDATES)
        for col in metrics.label_columns:
            values = {str(r.get(col, "")).strip().lower() for r in rows}
            values.discard("")
            if values and values <= SENTIMENT_LIKE_VALUES:
                metrics.sentiment_like_columns.append(col)
        metrics.speaker_columns = first_candidate_column(columns, SPEAKER_COLUMN_CANDIDATES)
        metrics.thread_columns = first_candidate_column(columns, THREAD_COLUMN_CANDIDATES)
        for col in columns:
            if col in {metrics.text_column, metrics.date_column}:
                continue
            values = [r.get(col) for r in rows]
            if all(isinstance(v, str) for v in values):
                distinct = len({v for v in values if v})
                if 2 <= distinct <= 12:
                    metrics.categorical_columns[col] = distinct
    return metrics

# ---------------------------------------------------------------------------
# Recommendation engine
# ---------------------------------------------------------------------------

SKILL_ROOT = Path(__file__).resolve().parent.parent


@dataclass
class Recommendation:
    reference: str
    patterns: list[str]
    rationale: str
    priority: int


def build_recommendations(m: CorpusMetrics) -> list[Recommendation]:
    recs: list[Recommendation] = []

    if m.n_docs <= 3 and m.median_words >= 1500:
        recs.append(Recommendation(
            reference="references/04-document-profiles-and-close-reading.md",
            patterns=[
                "Pattern 3: Colored-Line Listing (SeeSoft) — whole-document overview",
                "Pattern 5: Word Tree — navigate repeated grammar around a key word",
                "Pattern 6: Clause-Frames + Para-Bar — syntactic skeleton per clause",
            ],
            rationale=(f"single/very-few long documents (median {m.median_words:.0f} words): "
                       "close-reading profiles beat corpus statistics here"),
            priority=1))

    if m.date_column and m.date_span_days >= 14 and m.n_docs >= 50:
        recs.append(Recommendation(
            reference="references/03-temporal-evolution-and-event-streams.md",
            patterns=[
                "Pattern 1: Time-Binned N-gram Baseline — first cheap temporal read",
                "Pattern 2: Stacked-Area Topic/Entity Streamgraph — evolution overview",
                "Pattern 6: Burst Detection + Time-Sliced Networks — anomaly focus",
            ],
            rationale=(f"date column '{m.date_column}' spans {m.date_span_days} days over "
                       f"{m.n_docs} docs: temporal evolution is analyzable"),
            priority=2))

    if m.sentiment_like_columns:
        recs.append(Recommendation(
            reference="references/05-sentiment-opinion-and-stance.md",
            patterns=[
                "Pattern 1: Aggregate Sentiment Geography — baseline sentiment view",
                "Pattern 5: Feature-Sentiment Streams — sentiment against features/time",
                "Pattern 6: Sentiment-Aware News Search — ranked retrieval with tone",
            ],
            rationale=(f"label column(s) {', '.join(m.sentiment_like_columns)} hold "
                       "sentiment-like values: opinion analysis is directly supported"),
            priority=3))

    social_density = ((m.hashtag_count + m.mention_count) / max(m.n_docs, 1))
    if m.speaker_columns or m.thread_columns or social_density >= 0.5:
        patterns = ["Pattern 1: Text-Network Construction Framework — orient first"]
        if m.speaker_columns:
            patterns.append("Pattern 7: Topic-Space Discussion Floor — speaker dynamics")
            patterns.append("Pattern 3: Entity-Pair Linked-View Explorer — transcript pairs")
        if m.thread_columns:
            patterns.append("Pattern 8: Forum Chromogram Workbench — thread landscape")
        if social_density >= 0.5:
            patterns.append("Pattern 6: Mention-Graph Echo-Chamber Dashboard — social graph")
        recs.append(Recommendation(
            reference="references/06-networks-entities-and-conversation.md",
            patterns=patterns,
            rationale=("conversation/social structure detected "
                       f"(speaker cols: {m.speaker_columns or 'none'}; thread cols: "
                       f"{m.thread_columns or 'none'}; social density {social_density:.2f} "
                       "hashtags+mentions per doc)"),
            priority=4))

    two_group_cols = [c for c, k in m.categorical_columns.items() if 2 <= k <= 4]
    if two_group_cols and m.n_docs >= 60:
        recs.append(Recommendation(
            reference="references/07-comparison-and-alignment.md",
            patterns=[
                "Pattern 3: Two-Category Vocabulary Explorer — evidenced word contrast",
                "Pattern 2: Discriminative Topic-Coin Map — exclusive/shared content",
            ],
            rationale=(f"categorical column(s) {', '.join(two_group_cols)} with 2-4 levels "
                       f"over {m.n_docs} docs: group comparison is the natural task"),
            priority=5))

    if m.n_docs >= 300:
        recs.append(Recommendation(
            reference="references/02-semantic-spaces-embeddings-and-topics.md",
            patterns=[
                "Pattern 1: Embedding-Space Diagnostic Battery — semantic structure audit",
                "Pattern 4: Soft-Membership Topic Workspace — topic refinement",
            ],
            rationale=(f"large corpus ({m.n_docs} docs): semantic spaces and topic models "
                       "scale to this volume"),
            priority=6))

    if not recs:
        recs.append(Recommendation(
            reference="references/01-corpus-profiles-and-lexical-eda.md",
            patterns=[
                "Pattern 1: Staged Corpus-Validation Pipeline — validate before visualizing",
                "Pattern 2: Corpus Abstraction & Facet-First EDA — facet inventory",
                "Pattern 5: Lexical Summary Charts — n-gram clouds, chords, bubbles",
            ],
            rationale=("no strong structural signal detected: start with corpus profiling "
                       "and lexical EDA, then re-run the profiler after enrichment"),
            priority=9))
    return sorted(recs, key=lambda r: r.priority)


# ---------------------------------------------------------------------------
# Report rendering
# ---------------------------------------------------------------------------


def render_report(m: CorpusMetrics, recs: list[Recommendation],
                  as_json: bool) -> str:
    if as_json:
        payload = {
            "path": m.path, "format": m.format, "n_docs": m.n_docs,
            "volume": {
                "total_chars": m.total_chars, "total_words": m.total_words,
                "mean_words": round(m.mean_words, 1),
                "median_words": m.median_words, "min_words": m.min_words,
                "max_words": m.max_words, "p25_words": m.p25_words,
                "p75_words": m.p75_words, "length_buckets": m.length_buckets,
            },
            "lexical": {
                "unique_tokens": m.unique_tokens,
                "global_ttr": round(m.global_ttr, 4),
                "mean_doc_ttr": round(m.mean_doc_ttr, 4),
                "root_ttr": round(m.root_ttr, 2),
                "hapax_ratio": round(m.hapax_ratio, 4),
                "top_words": m.top_words,
            },
            "metadata": {
                "columns": m.columns, "text_column": m.text_column,
                "date_column": m.date_column,
                "date_span": [m.date_min, m.date_max, m.date_span_days],
                "label_columns": m.label_columns,
                "sentiment_like_columns": m.sentiment_like_columns,
                "speaker_columns": m.speaker_columns,
                "thread_columns": m.thread_columns,
                "categorical_columns": m.categorical_columns,
            },
            "entity_hints": {
                "proper_noun_ratio": round(m.proper_noun_ratio, 4),
                "url_count": m.url_count, "email_count": m.email_count,
                "hashtag_count": m.hashtag_count, "mention_count": m.mention_count,
                "digit_ratio": round(m.digit_ratio, 4),
            },
            "recommendations": [
                {"reference": r.reference, "patterns": r.patterns,
                 "rationale": r.rationale} for r in recs
            ],
        }
        return json.dumps(payload, indent=2, ensure_ascii=False)

    lines: list[str] = []
    add = lines.append
    add("=" * 72)
    add("TEXT EDA PROFILER — corpus triage for exploratory-text-analysis")
    add("=" * 72)
    add(f"Corpus: {m.path}  (format: {m.format}, text column: '{m.text_column}')")
    add("")
    add("--- VOLUME ---------------------------------------------------------")
    add(f"Documents:            {m.n_docs}")
    add(f"Total chars / words:  {m.total_chars:,} / {m.total_words:,}")
    add(f"Words per document:   mean {m.mean_words:.1f} | median {m.median_words:.0f} | "
        f"min {m.min_words} | max {m.max_words:,}")
    add(f"Quartiles (words):    p25 {m.p25_words:.0f} | p75 {m.p75_words:.0f}")
    add("Length distribution:")
    for bucket, count in m.length_buckets.items():
        bar = "#" * min(40, round(40 * count / max(m.n_docs, 1)))
        add(f"  {bucket:<16} {count:>6}  {bar}")
    add("")
    add("--- LEXICAL RICHNESS -----------------------------------------------")
    add(f"Unique tokens:        {m.unique_tokens:,}")
    add(f"Global TTR:           {m.global_ttr:.4f}  (lower = larger corpus effect)")
    add(f"Mean per-doc TTR:     {m.mean_doc_ttr:.4f}")
    add(f"Root TTR (V/sqrt N):  {m.root_ttr:.1f}")
    add(f"Hapax ratio:          {m.hapax_ratio:.4f}  (share of seen-once types)")
    add("Top words (stopwords removed):")
    for word, count in m.top_words:
        add(f"  {word:<16} {count:>8,}")
    add("")
    add("--- STRUCTURE & METADATA -------------------------------------------")
    if m.columns:
        add(f"Columns ({len(m.columns)}): {', '.join(m.columns)}")
    else:
        add("Columns: none (plain text source)")
    if m.date_column:
        add(f"Date column:         '{m.date_column}' — parsed "
            f"{m.date_parsed_fraction:.0%} of docs; span {m.date_min} to {m.date_max} "
            f"({m.date_span_days} days)")
    else:
        add("Date column:         NOT DETECTED (no temporal analysis without one)")
    add(f"Label columns:        {', '.join(m.label_columns) if m.label_columns else 'none'}")
    add(f"Sentiment-like:       "
        f"{', '.join(m.sentiment_like_columns) if m.sentiment_like_columns else 'none'}")
    add(f"Speaker columns:      {', '.join(m.speaker_columns) if m.speaker_columns else 'none'}")
    add(f"Thread columns:       {', '.join(m.thread_columns) if m.thread_columns else 'none'}")
    if m.categorical_columns:
        cats = ", ".join(f"{c} ({k} levels)" for c, k in m.categorical_columns.items())
        add(f"Categorical (2-12):   {cats}")
    add("")
    add("--- ENTITY & SOCIAL HINTS ------------------------------------------")
    add(f"Proper-noun ratio:    {m.proper_noun_ratio:.4f}  (capitalized mid-text tokens)")
    add(f"URLs / emails:        {m.url_count:,} / {m.email_count:,}")
    add(f"Hashtags / mentions:  {m.hashtag_count:,} / {m.mention_count:,}")
    add(f"Digit ratio:          {m.digit_ratio:.4f}")
    add("")
    add("--- RECOMMENDED ROUTE ----------------------------------------------")
    add("Primary recommendation (open these files, in order):")
    for i, rec in enumerate(recs, start=1):
        tag = "PRIMARY" if i == 1 else f"alt {i - 1}"
        add(f"  [{tag}] {SKILL_ROOT.name}/{rec.reference}")
        add(f"          why: {rec.rationale}")
        for pattern in rec.patterns:
            add(f"          - {pattern}")
    add("")
    add("Next step: read SKILL.md's diagnostic matrix, then open the referenced")
    add("module and follow its pattern sections. Re-run this profiler after any")
    add("corpus enrichment (new columns, filters, sampling).")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="text_eda_profiler",
        description=("Inspect a text corpus (CSV, JSONL, or TXT) and report volume, "
                     "length, lexical richness, metadata/timestamp presence, and entity "
                     "hints, then recommend an exploratory-text-analysis reference module "
                     "and visual patterns."),
        epilog="Examples: python text_eda_profiler.py reviews.csv --text-col review "
               "| python text_eda_profiler.py posts.jsonl --json",
    )
    parser.add_argument("path", help="corpus file (.csv/.jsonl/.txt) or directory of .txt files")
    parser.add_argument("--text-col", default="",
                        help="column/field holding the text (auto-detected if omitted)")
    parser.add_argument("--json", action="store_true",
                        help="emit machine-readable JSON instead of the text report")
    args = parser.parse_args(argv)

    path = Path(args.path)
    if not path.exists():
        parser.error(f"path does not exist: {path}")

    metrics = compute_metrics(path, args.text_col)
    recs = build_recommendations(metrics)
    print(render_report(metrics, recs, as_json=args.json))
    return 0


if __name__ == "__main__":
    sys.exit(main())
