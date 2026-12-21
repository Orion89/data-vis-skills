#!/usr/bin/env python3
"""vis_data_prep.py — visualization-data helpers for exploratory-text-analysis.

Reusable preparation helpers that turn a raw text corpus (CSV, JSONL, or TXT
files/directory) into analysis-ready tables for the visual patterns documented
in the skill's `references/` modules:

  ngrams        n-gram frequency tables (lexical summary charts, ref 01)
  tfidf         TF-IDF vectors + dimensionality reduction (ref 02 semantic spaces)
  lda           deterministic topic modeling with per-doc distributions (refs 02/07)
  temporal-bin  time-binned term counts, the Arabica-style baseline (ref 03)
  cooccur       word co-occurrence matrices / edge lists (refs 06/07)
  sentiment     lexicon-based sentiment scores with negation handling (ref 05)

Every subcommand writes CSV tables (via pandas) and prints a short summary,
so outputs can be fed straight into Plotly/Altair/D3 pipelines.

Dependencies: pandas + numpy are required for most subcommands; scikit-learn
for `tfidf`; gensim for `lda`; `sentiment` uses a built-in starter lexicon
(no external package needed). Heavy imports are lazy so `--help` works
everywhere. Install extras as needed:
    pip install pandas numpy scikit-learn gensim

Usage:
    python vis_data_prep.py SUBCOMMAND [options]
    python vis_data_prep.py --help
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Sequence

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

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")
SENTENCE_RE = re.compile(r"[.!?\n]+")

DATE_FORMATS: Sequence[str] = (
    "%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%dT%H:%M:%SZ", "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d",
    "%d-%m-%Y", "%d %b %Y", "%b %d, %Y", "%Y-%m", "%Y",
)

TEXT_COLUMN_CANDIDATES: Sequence[str] = (
    "text", "body", "content", "description", "review", "comment",
    "message", "post", "tweet", "document", "doc", "paragraph",
)
DATE_COLUMN_CANDIDATES: Sequence[str] = (
    "date", "timestamp", "datetime", "time", "published", "created",
    "pub_date", "publication_date", "day", "week", "month",
)

# ---------------------------------------------------------------------------
# Starter sentiment lexicon (for smoke tests and baselines ONLY)
# ---------------------------------------------------------------------------
# Reference 05's Pattern 4 lesson applies: adapt any lexicon to the domain
# (remove universal terms, add domain terms, handle negation, ignore case)
# before trusting affective features. This compact starter is a floor, not
# a production sentiment model.

POSITIVE_WORDS: frozenset[str] = frozenset(
    """
    amazing excellent fantastic wonderful great good best love loved loving
    perfect perfectly beautiful happy happiness delighted delight satisfied
    satisfaction pleased pleasure awesome superb outstanding brilliant
    enjoyable enjoyment favorite quality value reliable recommend recommended
    impressed fast quick efficient helpful helpfulness friendly generous
    triumph success successful succeed celebrate clean convenience convenient
    affordable bargain bonus
    """.split()
)

NEGATIVE_WORDS: frozenset[str] = frozenset(
    """
    awful terrible horrible bad worse worst hate hated hateful poor waste
    wasted disappointed disappointing disappointment frustrated frustrating
    angry annoyed annoying broken break broke damage damaged defective fail
    failed failing fails fault faulty useless slow sloppy rude unhelpful
    expensive overpriced ripoff scam misleading confusing problem complaints
    complain complained delay delayed late lost lose mislead nightmare sadly
    unfortunate trash garbage junk worthless
    """.split()
)

NEGATION_WORDS: frozenset[str] = frozenset(
    """
    not no never none nobody nothing neither nor cannot cant wont dont
    doesnt didnt isnt arent wasnt werent hardly barely scarcely without
    """.split()
)

INTENSIFIERS: frozenset[str] = frozenset(
    """
    very extremely really quite highly completely absolutely remarkably
    exceptionally surprisingly intensely extraordinarily
    """.split()
)

DAMPENERS: frozenset[str] = frozenset(
    """
    slightly somewhat mildly partly nearly almost fairly marginally
    """.split()
)


def tokenize(text: str, *, lowercase: bool = True) -> list[str]:
    tokens = TOKEN_RE.findall(text)
    return [t.lower() for t in tokens] if lowercase else tokens


def parse_date(value: str) -> datetime | None:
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


def load_records(path: Path, text_col: str) -> list[dict[str, Any]]:
    """Load a corpus as a list of dicts; one record per document."""
    if path.is_dir():
        records = []
        for file in sorted(path.glob("*.txt")):
            records.append({"text": file.read_text(encoding="utf-8", errors="replace"),
                            "source_file": file.name})
        return records
    suffix = path.suffix.lower()
    if suffix == ".csv":
        with path.open(newline="", encoding="utf-8-sig", errors="replace") as handle:
            return [dict(row) for row in csv.DictReader(handle)]
    if suffix == ".jsonl":
        records = []
        with path.open(encoding="utf-8", errors="replace") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                record = json.loads(line)
                records.append(record if isinstance(record, dict) else {"text": str(record)})
        return records
    if suffix == ".txt":
        return [{"text": path.read_text(encoding="utf-8", errors="replace"),
                 "source_file": path.name}]
    raise SystemExit(f"error: unsupported format '{suffix}' (use CSV, JSONL, or TXT).")


def resolve_text_column(records: list[dict[str, Any]], override: str) -> str:
    if override:
        return override
    columns: list[str] = []
    for record in records:
        for key in record:
            if key not in columns:
                columns.append(key)
    lowered = {c.lower(): c for c in columns}
    for candidate in TEXT_COLUMN_CANDIDATES:
        if candidate in lowered:
            return lowered[candidate]
    best_col, best_score = "", -1
    for col in columns:
        score = sum(1 for r in records
                    if isinstance(r.get(col), str) and r.get(col, "").strip())
        if score > best_score:
            best_col, best_score = col, score
    if best_score <= 0:
        raise SystemExit("error: no usable text column found (use --text-col).")
    return best_col


def require(module_name: str, pip_hint: str) -> Any:
    """Lazy import with a clear, actionable error message."""
    try:
        return __import__(module_name)
    except ImportError as exc:
        raise SystemExit(
            f"error: the '{module_name}' package is required for this subcommand "
            f"({pip_hint}). Original error: {exc}"
        ) from exc

# ---------------------------------------------------------------------------
# Subcommand: ngrams
# ---------------------------------------------------------------------------


def cmd_ngrams(args: argparse.Namespace) -> int:
    records = load_records(Path(args.path), "")
    text_col = resolve_text_column(records, args.text_col)
    counter: Counter[str] = Counter()
    doc_freq: Counter[str] = Counter()
    for record in records:
        tokens = tokenize(str(record.get(text_col) or ""))
        seen_in_doc: set[str] = set()
        for n in range(args.n_min, args.n_max + 1):
            if len(tokens) < n:
                continue
            for grams in zip(*(tokens[i:] for i in range(n))):
                gram = " ".join(grams)
                # Drop n-grams containing any stopword (Arabica-style cleanup).
                if any(tok in STOPWORDS for tok in grams):
                    continue
                counter[gram] += 1
                seen_in_doc.add(gram)
        doc_freq.update(seen_in_doc)
    import pandas as pd

    frame = pd.DataFrame(
        [(gram, count, doc_freq[gram]) for gram, count in counter.most_common(args.top_k)],
        columns=["ngram", "count", "doc_freq"],
    )
    frame.to_csv(args.out, index=False)
    print(f"ngrams: {len(counter)} distinct -> {args.out} "
          f"(top {min(args.top_k, len(counter))} rows; n={args.n_min}..{args.n_max})")
    return 0


# ---------------------------------------------------------------------------
# Subcommand: tfidf (+ dimensionality reduction)
# ---------------------------------------------------------------------------


def cmd_tfidf(args: argparse.Namespace) -> int:
    try:
        from sklearn.decomposition import PCA, TruncatedSVD
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.manifold import TSNE
    except ImportError as exc:
        raise SystemExit(
            "error: the 'scikit-learn' package is required for this subcommand "
            f"(pip install scikit-learn). Original error: {exc}"
        ) from exc
    records = load_records(Path(args.path), "")
    text_col = resolve_text_column(records, args.text_col)
    texts = [str(record.get(text_col) or "") for record in records]

    vectorizer = TfidfVectorizer(
        max_features=args.max_features,
        ngram_range=(args.n_min, args.n_max),
        min_df=args.min_df,
        lowercase=True,
    )
    matrix = vectorizer.fit_transform(texts)
    vocabulary = vectorizer.get_feature_names_out()

    n_components = max(2, min(args.components, matrix.shape[1] - 1))
    method = args.method.lower()
    if method == "svd":
        reducer = TruncatedSVD(n_components=n_components, random_state=args.seed)
        reduced = reducer.fit_transform(matrix)
    elif method == "pca":
        reducer = PCA(n_components=n_components, random_state=args.seed)
        reduced = reducer.fit_transform(matrix)
    elif method == "tsne":
        # t-SNE's PCA init rejects sparse input; fall back to random init there.
        from scipy.sparse import issparse
        init = "random" if issparse(matrix) else "pca"
        reducer = TSNE(n_components=n_components, perplexity=args.perplexity,
                       init=init, random_state=args.seed)
        reduced = reducer.fit_transform(matrix)
    elif method == "umap":
        umap = None
        try:
            import umap as umap_module
            umap = umap_module
        except ImportError:
            raise SystemExit(
                "error: method 'umap' requires the 'umap-learn' package "
                "(pip install umap-learn); use --method svd|pca|tsne otherwise."
            )
        reducer = umap.UMAP(n_components=n_components, random_state=args.seed)
        reduced = reducer.fit_transform(matrix)
    else:
        raise SystemExit(f"error: unknown method '{args.method}' (use svd, pca, tsne, umap).")

    import numpy as np
    import pandas as pd

    comp_names = [f"component_{i + 1}" for i in range(reduced.shape[1])]
    docs_frame = pd.DataFrame(reduced, columns=comp_names)
    docs_frame.insert(0, "doc_id", range(len(records)))
    docs_frame[text_col] = texts
    docs_frame.to_csv(args.out_docs, index=False)

    # Top terms per component (works for SVD/PCA components_; t-SNE/UMAP have
    # none, so we report the highest-TF-IDF terms of the corpus instead).
    term_rows: list[tuple[int, str, float]] = []
    if hasattr(reducer, "components_"):
        for comp_index in range(reducer.components_.shape[0]):
            row = reducer.components_[comp_index]
            top_idx = row.argsort()[::-1][: args.terms_per_component]
            for idx in top_idx:
                if row[idx] != 0:
                    term_rows.append((comp_index + 1, str(vocabulary[idx]), float(row[idx])))
    else:
        totals = np.asarray(matrix.sum(axis=0)).ravel()
        order = totals.argsort()[::-1][: args.terms_per_component]
        for idx in order:
            term_rows.append((1, str(vocabulary[idx]), float(totals[idx])))
    pd.DataFrame(term_rows, columns=["component", "term", "weight"]).to_csv(
        args.out_terms, index=False)
    print(f"tfidf: matrix {matrix.shape[0]} docs x {matrix.shape[1]} terms -> "
          f"{method} reduction to {reduced.shape[1]} dims; "
          f"wrote {args.out_docs} and {args.out_terms}")
    return 0


# ---------------------------------------------------------------------------
# Subcommand: lda (deterministic topic modeling)
# ---------------------------------------------------------------------------


def cmd_lda(args: argparse.Namespace) -> int:
    gensim = require("gensim", "pip install gensim")
    records = load_records(Path(args.path), "")
    text_col = resolve_text_column(records, args.text_col)
    corpus_tokens = [tokenize(str(record.get(text_col) or "")) for record in records]
    corpus_tokens = [[t for t in tokens if t not in STOPWORDS] for tokens in corpus_tokens]

    dictionary = gensim.corpora.Dictionary(corpus_tokens)
    dictionary.filter_extremes(no_below=args.min_df, no_above=args.max_df)
    corpora = [dictionary.doc2bow(tokens) for tokens in corpus_tokens]

    # Determinism matters for comparative runs (ref 06 Pattern 7 lesson):
    # a fixed seed makes the topic structure reproducible across executions.
    model = gensim.models.LdaModel(
        corpora,
        id2word=dictionary,
        num_topics=args.num_topics,
        passes=args.passes,
        random_state=args.seed,
        alpha=args.alpha,
        eta=args.eta,
    )

    import pandas as pd

    topic_rows: list[tuple[int, int, str, float]] = []
    for topic_id in range(args.num_topics):
        for rank, (term, weight) in enumerate(model.show_topic(topic_id, topn=args.terms_per_topic)):
            topic_rows.append((topic_id, rank + 1, term, float(weight)))
    pd.DataFrame(topic_rows, columns=["topic", "rank", "term", "weight"]).to_csv(
        args.out_terms, index=False)

    doc_rows: list[dict[str, Any]] = []
    for doc_id, bow in enumerate(corpora):
        row: dict[str, Any] = {"doc_id": doc_id, text_col: str(records[doc_id].get(text_col) or "")}
        for topic_id, weight in model.get_document_topics(bow, minimum_probability=0.0):
            row[f"topic_{topic_id}"] = float(weight)
        for topic_id in range(args.num_topics):
            row.setdefault(f"topic_{topic_id}", 0.0)
        doc_rows.append(row)
    pd.DataFrame(doc_rows).to_csv(args.out_docs, index=False)
    print(f"lda: {args.num_topics} topics over {len(corpora)} docs (seed={args.seed}, "
          f"deterministic) -> wrote {args.out_docs} and {args.out_terms}")
    return 0


# ---------------------------------------------------------------------------
# Subcommand: temporal-bin (Arabica-style time-binned term counts)
# ---------------------------------------------------------------------------


def cmd_temporal_bin(args: argparse.Namespace) -> int:
    records = load_records(Path(args.path), "")
    text_col = resolve_text_column(records, args.text_col)
    date_col = args.date_col
    if not date_col:
        columns: list[str] = []
        for record in records:
            for key in record:
                if key not in columns:
                    columns.append(key)
        lowered = {c.lower(): c for c in columns}
        for candidate in DATE_COLUMN_CANDIDATES:
            if candidate in lowered:
                date_col = lowered[candidate]
                break
    if not date_col:
        raise SystemExit("error: no date column detected (use --date-col).")

    pandas = require("pandas", "pip install pandas")
    parsed_dates = []
    unparsed = 0
    for record in records:
        moment = parse_date(str(record.get(date_col) or ""))
        if moment is None:
            unparsed += 1
            parsed_dates.append(None)
        else:
            parsed_dates.append(moment)
    if unparsed:
        print(f"temporal-bin: warning: {unparsed} documents lack a parseable date "
              "and are skipped")

    freq = args.freq.lower()
    if freq == "total":
        bin_key = lambda moment: "all"  # noqa: E731 - single-bin mode
    else:
        offsets = {"day": "D", "week": "W", "month": "MS", "quarter": "QS", "year": "YS"}
        if freq not in offsets:
            raise SystemExit(f"error: unknown freq '{args.freq}' "
                             "(use day, week, month, quarter, year, total).")

        def bin_key(moment: datetime, offset: str = offsets[freq]) -> str:
            anchor = moment
            if offset == "D":
                return moment.strftime("%Y-%m-%d")
            if offset == "W":
                year, week, _ = moment.isocalendar()
                return f"{year}-W{week:02d}"
            if offset == "MS":
                return moment.strftime("%Y-%m")
            if offset == "QS":
                return f"{moment.year}-Q{(moment.month - 1) // 3 + 1}"
            return moment.strftime("%Y")

    bin_counter: Counter[tuple[str, str]] = Counter()
    for record, moment in zip(records, parsed_dates):
        if moment is None:
            continue
        key = bin_key(moment)
        tokens = [t for t in tokenize(str(record.get(text_col) or ""))
                  if t not in STOPWORDS]
        bin_counter.update((key, token) for token in set(tokens))

    rows: list[tuple[str, str, int]] = []
    for (bucket, term), count in bin_counter.items():
        rows.append((bucket, term, count))
    frame = pandas.DataFrame(rows, columns=["bin", "term", "count"])
    if len(frame):
        # Keep only the top-k terms per bin for a readable Arabica baseline.
        frame["rank"] = frame.groupby("bin")["count"].rank(method="first",
                                                           ascending=False)
        frame = frame[frame["rank"] <= args.top_k].drop(columns="rank")
        frame = frame.sort_values(["bin", "count"], ascending=[True, False])
    frame.to_csv(args.out, index=False)
    n_bins = frame["bin"].nunique() if len(frame) else 0
    print(f"temporal-bin: freq={freq}, {n_bins} bins, top {args.top_k} terms/bin -> {args.out}")
    return 0


# ---------------------------------------------------------------------------
# Subcommand: cooccur (co-occurrence matrix / edge list)
# ---------------------------------------------------------------------------


def cmd_cooccur(args: argparse.Namespace) -> int:
    records = load_records(Path(args.path), "")
    text_col = resolve_text_column(records, args.text_col)
    pair_counter: Counter[tuple[str, str]] = Counter()

    for record in records:
        text = str(record.get(text_col) or "")
        tokens = [t for t in tokenize(text) if t not in STOPWORDS]
        if args.window == "sentence":
            units = [u for u in SENTENCE_RE.split(text) if u.strip()]
            unit_token_lists = [[t for t in tokenize(u) if t not in STOPWORDS]
                                for u in units]
        elif args.window == "doc":
            unit_token_lists = [tokens]
        else:
            window_size = int(args.window)
            if window_size < 2:
                raise SystemExit("error: --window as integer must be >= 2.")
            unit_token_lists = [tokens[i:i + window_size]
                                for i in range(0, max(len(tokens) - window_size + 1, 1))]
        for unit_tokens in unit_token_lists:
            unique = list(dict.fromkeys(unit_tokens))
            if args.directed:
                for i, first in enumerate(unit_tokens):
                    for second in unit_tokens[i + 1:]:
                        if first != second:
                            pair_counter[(first, second)] += 1
            else:
                for i, first in enumerate(unique):
                    for second in unique[i + 1:]:
                        pair_counter[(first, second)] += 1

    import pandas as pd

    edges = [(a, b, count) for (a, b), count in pair_counter.items()
             if count >= args.min_count]
    edges.sort(key=lambda row: (-row[2], row[0], row[1]))
    edge_frame = pd.DataFrame(edges[: args.top_n],
                              columns=["source", "target", "weight"])
    edge_frame.to_csv(args.out_edges, index=False)

    matrix_path = ""
    if args.matrix_top_n > 0:
        pairs = edge_frame.head(args.matrix_top_n)[["source", "target"]].to_numpy()
        keep = {str(node) for pair in pairs for node in pair}
        nodes = sorted(keep)
        index = {node: i for i, node in enumerate(nodes)}
        matrix = [[0] * len(nodes) for _ in nodes]
        for source, target, weight in edges:
            if source in index and target in index:
                matrix[index[source]][index[target]] = weight
                if not args.directed:
                    matrix[index[target]][index[source]] = weight
        matrix_frame = pd.DataFrame(matrix, index=nodes, columns=nodes)
        matrix_frame.index.name = "node"
        matrix_frame.to_csv(args.out_matrix)
        matrix_path = f" and {args.out_matrix}"
    print(f"cooccur: window={args.window}, directed={args.directed}, "
          f"{len(pair_counter)} pairs -> {len(edge_frame)} edges (>= {args.min_count})"
          f"{matrix_path}")
    return 0

# ---------------------------------------------------------------------------
# Subcommand: sentiment (starter lexicon with negation + intensifiers)
# ---------------------------------------------------------------------------


def score_text(text: str) -> dict[str, Any]:
    """Lexicon sentiment with negation flipping and intensifier/dampener scaling.

    Rules (documented, deliberately simple):
      - each positive token contributes +1, each negative token -1;
      - a negation word within the previous 3 tokens flips the sign;
      - an intensifier within the previous 2 tokens multiplies by 1.5;
      - a dampener within the previous 2 tokens multiplies by 0.5;
      - shout_ratio = share of alphabetic characters that are uppercase
        (ForAVis-style 'shouting' heuristic, per post).
    """
    tokens = tokenize(text, lowercase=True)
    raw_tokens = TOKEN_RE.findall(text)
    alpha_chars = [ch for ch in text if ch.isalpha()]
    upper_chars = [ch for ch in alpha_chars if ch.isupper()]
    shout_ratio = len(upper_chars) / len(alpha_chars) if alpha_chars else 0.0

    score = 0.0
    pos_hits = 0
    neg_hits = 0
    for i, token in enumerate(tokens):
        if token in POSITIVE_WORDS:
            base = 1.0
            pos_hits += 1
        elif token in NEGATIVE_WORDS:
            base = -1.0
            neg_hits += 1
        else:
            continue
        window = tokens[max(0, i - 3):i]
        if any(tok in NEGATION_WORDS for tok in window):
            base = -base
        recent = tokens[max(0, i - 2):i]
        if any(tok in INTENSIFIERS for tok in recent):
            base *= 1.5
        if any(tok in DAMPENERS for tok in recent):
            base *= 0.5
        score += base
    if score > 0:
        label = "positive"
    elif score < 0:
        label = "negative"
    else:
        label = "neutral"
    return {"score": round(score, 2), "label": label,
            "pos_hits": pos_hits, "neg_hits": neg_hits,
            "shout_ratio": round(shout_ratio, 3)}


def cmd_sentiment(args: argparse.Namespace) -> int:
    records = load_records(Path(args.path), "")
    text_col = resolve_text_column(records, args.text_col)
    import pandas as pd

    rows: list[dict[str, Any]] = []
    for doc_id, record in enumerate(records):
        text = str(record.get(text_col) or "")
        result = score_text(text)
        row: dict[str, Any] = {"doc_id": doc_id}
        if args.include_text:
            row[text_col] = text
        row.update(result)
        rows.append(row)
    frame = pd.DataFrame(rows)
    frame.to_csv(args.out, index=False)
    positive = int((frame["label"] == "positive").sum())
    negative = int((frame["label"] == "negative").sum())
    neutral = int((frame["label"] == "neutral").sum())
    print(f"sentiment: {len(frame)} docs scored with the starter lexicon "
          f"(+{positive} positive / {negative} negative / {neutral} neutral) -> {args.out}")
    print("reminder: adapt the lexicon to your domain before trusting these "
          "scores (see references/05-sentiment-opinion-and-stance.md, Pattern 4).")
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vis_data_prep",
        description=("Prepare visualization-ready tables from a text corpus: "
                     "n-grams, TF-IDF + dimensionality reduction, deterministic "
                     "topics, time-binned term counts, co-occurrence matrices, "
                     "and starter-lexicon sentiment."),
        epilog="Run any subcommand with --help for its options.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def add_common(sp: argparse.ArgumentParser, with_date: bool = False) -> None:
        sp.add_argument("path", help="corpus file (.csv/.jsonl/.txt) or directory of .txt files")
        sp.add_argument("--text-col", default="",
                        help="column/field holding the text (auto-detected if omitted)")
        if with_date:
            sp.add_argument("--date-col", default="",
                            help="column/field holding the date (auto-detected if omitted)")

    sp = sub.add_parser("ngrams", help="n-gram frequency table")
    add_common(sp)
    sp.add_argument("--n-min", type=int, default=1)
    sp.add_argument("--n-max", type=int, default=2)
    sp.add_argument("--top-k", type=int, default=50)
    sp.add_argument("--out", default="ngrams.csv")
    sp.set_defaults(func=cmd_ngrams)

    sp = sub.add_parser("tfidf", help="TF-IDF vectors + dimensionality reduction")
    add_common(sp)
    sp.add_argument("--n-min", type=int, default=1)
    sp.add_argument("--n-max", type=int, default=1)
    sp.add_argument("--max-features", type=int, default=5000)
    sp.add_argument("--min-df", type=float, default=2)
    sp.add_argument("--method", default="svd", choices=["svd", "pca", "tsne", "umap"])
    sp.add_argument("--components", type=int, default=10)
    sp.add_argument("--perplexity", type=float, default=30.0,
                    help="t-SNE perplexity")
    sp.add_argument("--terms-per-component", type=int, default=10)
    sp.add_argument("--seed", type=int, default=42)
    sp.add_argument("--out-docs", default="tfidf_docs.csv")
    sp.add_argument("--out-terms", default="tfidf_terms.csv")
    sp.set_defaults(func=cmd_tfidf)

    sp = sub.add_parser("lda", help="deterministic LDA topic modeling (gensim)")
    add_common(sp)
    sp.add_argument("--num-topics", type=int, default=8)
    sp.add_argument("--passes", type=int, default=10)
    sp.add_argument("--min-df", type=int, default=2)
    sp.add_argument("--max-df", type=float, default=0.5)
    sp.add_argument("--alpha", type=float, default=0.1)
    sp.add_argument("--eta", type=float, default=0.01)
    sp.add_argument("--terms-per-topic", type=int, default=10)
    sp.add_argument("--seed", type=int, default=42)
    sp.add_argument("--out-docs", default="lda_docs.csv")
    sp.add_argument("--out-terms", default="lda_terms.csv")
    sp.set_defaults(func=cmd_lda)

    sp = sub.add_parser("temporal-bin", help="time-binned term counts (Arabica baseline)")
    add_common(sp, with_date=True)
    sp.add_argument("--freq", default="month",
                    help="day | week | month | quarter | year | total")
    sp.add_argument("--top-k", type=int, default=10,
                    help="terms kept per bin")
    sp.add_argument("--out", default="temporal_bins.csv")
    sp.set_defaults(func=cmd_temporal_bin)

    sp = sub.add_parser("cooccur", help="co-occurrence edge list and matrix")
    add_common(sp)
    sp.add_argument("--window", default="sentence",
                    help="'sentence', 'doc', or an integer word-window size")
    sp.add_argument("--directed", action="store_true",
                    help="keep mention order (directed edges)")
    sp.add_argument("--min-count", type=int, default=2)
    sp.add_argument("--top-n", type=int, default=500)
    sp.add_argument("--matrix-top-n", type=int, default=50,
                    help="dense matrix for the top-N nodes (0 to skip)")
    sp.add_argument("--out-edges", default="cooccur_edges.csv")
    sp.add_argument("--out-matrix", default="cooccur_matrix.csv")
    sp.set_defaults(func=cmd_cooccur)

    sp = sub.add_parser("sentiment", help="starter-lexicon sentiment scores")
    add_common(sp)
    sp.add_argument("--include-text", action="store_true",
                    help="copy the text column into the output")
    sp.add_argument("--out", default="sentiment.csv")
    sp.set_defaults(func=cmd_sentiment)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
