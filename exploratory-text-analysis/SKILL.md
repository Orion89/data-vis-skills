---
name: exploratory-text-analysis
version: 1.0.0
license: MIT
description: "Design, select, and implement exploratory data analysis for text corpora: profile any CSV, JSONL, or TXT corpus, then route to evidence-based visual idioms (streamgraphs, word trees, sentiment maps, topic coins, fingerprint strips, storylines, network views, vocabulary explorers) with NLP pipelines, interaction mechanics, scale limits, and modern Python and D3 implementation stacks. Use when the user asks to explore, analyze, profile, visualize, compare, or build dashboards for text data such as news corpora, reviews, transcripts, long documents, manuscripts, social media posts, or video transcripts, or mentions text EDA, corpus analysis, topic model visualization, sentiment visualization, authorship style comparison, or interactive text dashboards."
---

# Exploratory Text Analysis

A production-grade router for exploratory data analysis (EDA) applied to text. It synthesizes 56 extracted design patterns from the text-visualization literature into seven modular reference files, plus two utility scripts. The skill's job: take a raw corpus and an analytic question, and produce a defensible route from data to visualization to implementation — with the encoding rules, interaction mechanics, scale limits, and failure modes that the literature already paid for.

## When to use this skill

Use it whenever the deliverable is understanding, not prediction: exploring a corpus, comparing groups, profiling documents, monitoring a topic over time, auditing style, or designing an interactive text dashboard. Typical triggers: "explore this text corpus", "what topics/themes are in these documents", "how does sentiment evolve", "compare these two groups of texts", "build a visualization of this dataset", "which documents are outliers", "who discusses what in this transcript", "visualize topic models", "EDA for my reviews/news/tweets".

Do NOT use it for: training predictive classifiers as the end goal (though its feature-triage views support classifier design), streaming real-time pipelines (the patterns assume batch or snapshot analysis), or purely numeric data without a text component.

## The universal pipeline: EDA then visual idiom then implementation

Every engagement follows four phases. Do not skip phase 1 — every pattern in the references assumes its data prerequisites, and the profiler checks them for you.

### Phase 1 — Profile the corpus

Run the profiler on the raw corpus:

```
python scripts/text_eda_profiler.py CORPUS [--text-col COL] [--json]
```

It reports volume and length distributions, lexical richness (TTR variants, hapax ratio, top words), metadata presence (date columns, label columns, speaker/thread columns, categorical columns), and entity/social hints (URLs, hashtags, mentions, proper-noun ratio, digit ratio). It then recommends reference modules and patterns, ranked by structural signal:

- single or very few long documents (median 1500+ words) → close-reading module (reference 04);
- parseable date column spanning 14+ days over 50+ documents → temporal module (reference 03);
- sentiment-like label values → sentiment module (reference 05);
- speaker/thread columns or dense hashtags/mentions → networks-and-conversation module (reference 06);
- a 2–4-level categorical column over 60+ documents → comparison module (reference 07);
- 300+ documents → semantic-spaces module (reference 02);
- otherwise → start with corpus profiling and lexical EDA (reference 01), then re-run after enrichment.

Treat the recommendation as a hypothesis, not a verdict: read the metrics yourself (a 3-day span kills temporal analysis even when a date column exists; a label column with values outside the sentiment set is not a sentiment label).

### Phase 2 — Prepare visualization-ready tables

Use the prep helpers; every subcommand writes CSVs ready for Plotly, Altair, or D3:

```
python scripts/vis_data_prep.py ngrams CORPUS --n-max 2 --top-k 50 --out ngrams.csv
python scripts/vis_data_prep.py tfidf CORPUS --method svd --components 10
python scripts/vis_data_prep.py lda CORPUS --num-topics 8
python scripts/vis_data_prep.py temporal-bin CORPUS --freq month --top-k 10
python scripts/vis_data_prep.py cooccur CORPUS --window sentence --min-count 2
python scripts/vis_data_prep.py sentiment CORPUS --include-text
```

Notes: `tfidf` supports svd (default, fast, works on sparse), pca, tsne (random init on sparse), and umap (requires umap-learn). `lda` is deterministic with a fixed seed — keep that property when comparing runs. `temporal-bin` is the Arabica-style baseline: time bins by day/week/month/quarter/year with top-k terms per bin. `cooccur` supports sentence, document, or fixed word windows, directed or undirected, and emits both an edge list and a dense matrix for the top-N nodes. `sentiment` uses a clearly-labeled starter lexicon with negation flipping and intensifier/dampener scaling — adapt the lexicon to the domain before trusting scores (reference 05, Pattern 4).

### Phase 3 — Select the visual idiom (diagnostic matrix)

Route by three keys: **granularity** (what one record is), **data properties** (what columns/metadata exist), and **analytic goal** (what the analyst must conclude). The matrix below maps each combination to canonical patterns; open the cited reference file and follow that pattern's full specification (data prerequisites, NLP pipeline, encoding spec, interaction mechanics, scale limits, modern stack, gotchas).

### Phase 4 — Implement, then verify against the pattern contract

Implement with the modern stack named in the pattern (Python: pandas, scikit-learn, gensim, Plotly/Altair; JS: D3, Observable Plot). Then run the verification checklist at the bottom of this file. Two rules override everything: every abstraction must be drillable back to raw text (the literature's most repeated expert request), and every encoding decision must respect the pattern's stated scale limits.

## Diagnostic matrix: granularity + properties + goal → pattern + reference

| Granularity (one record =) | Data properties | Analytic goal | Visual pattern(s) | Reference |
|---|---|---|---|---|
| One long document | section structure | navigate, skim, gist | Colored-Line Listing (SeeSoft); Word Tree; Radial Gist-Icon profile | 04 — Patterns 3, 5, 1 |
| One long document | hierarchy (chapters/verses) | style anomalies, composition audit | Stylometric Fingerprint Strips (block-wise measures) | 07 — Pattern 4 |
| One long document | section boundaries | per-section key terms | Document Cards with section-aware chi-square scoring | 04 — Pattern 2 |
| Small corpus (under 200 docs) | plain text | first lexical overview | Staged Corpus-Validation Pipeline; Lexical Summary Charts (n-gram clouds, chords, bubbles) | 01 — Patterns 1, 5 |
| Corpus with dates (50+ docs, 14+ day span) | text + timestamp | evolution, trends, baselines | Time-Binned N-gram Baseline; Stacked-Area Streamgraph; Burst Detection + Time-Sliced Networks | 03 — Patterns 1, 2, 6 |
| Corpus with dates + event markers | text + timestamp + place | event detection, spike context | Decluttered Event Timelines; Spatio-Temporal Tag Maps | 03 — Patterns 5, 9 |
| Corpus + sentiment/label column | text + labels | opinion baseline, triage | Aggregate Sentiment Geography; Feature-Sentiment Streams; Sentiment-Aware Search | 05 — Patterns 1, 5, 6 |
| Corpus + aspect vocabulary | text + aspects/attributes | aspect-based opinion, stance | Aspect-Based Opinion Mining Suite (TFICF); Stance Fingerprint Lanes | 05 — Patterns 4, 8 |
| Large corpus (300+ docs) | plain text | semantic structure, topics | Embedding-Space Diagnostic Battery; Soft-Membership Topic Workspace; Semantic Similarity Maps | 02 — Patterns 1, 4, 3 |
| 2–3 labeled document classes | text + crisp class labels | exclusive / shared / common content | Discriminative Topic-Coin Map (DiTop-View) | 07 — Pattern 2 |
| Two categories + a grammatical sentence class | text + category | evidenced vocabulary contrast | Two-Category Vocabulary Explorer (POS-matcher + ScatterText) | 07 — Pattern 3 |
| Parallel sequences (versions, witnesses) | aligned variants + fixed order | agreement, divergence, contamination | Force-Directed Storylines | 07 — Pattern 5 |
| Speaker turns (transcript) | speaker + timestamp | who leads/follows topics, stance | Topic-Space Discussion Floor; Entity-Pair Linked-View Explorer | 06 — Patterns 7, 3 |
| Forum threads / tickets | hierarchy (thread, author) | stakeholder exploration, hot discussions | Forum Chromogram Workbench | 06 — Pattern 8 |
| Geotagged social posts around an event | posts + geo + users | echo chambers, credibility triage | Mention-Graph Echo-Chamber Dashboard | 06 — Pattern 6 |
| Entity-rich corpus or conversations | NER output / mentions | relations, bridges, dynamics | Text-Network Construction Framework; Network Plot Formats (Circos/Hive/Matrix); Fingerprint Matrix (within one document); Split-Triangle Ambiguity Matrix (NER cleanup) | 06 — Patterns 1, 2, 4, 5 |
| Corpus describing a physical subject | entity vocabulary + 3D model | spatial-region queries, part comparison | d-NPR 3D Entity Exploration | 06 — Pattern 10 |
| Heterogeneous aggregated sources (monitoring product) | news + social + web | brand/policy monitoring dashboard | Media-Monitoring Coordinated Dashboard (webLyzard six-area architecture) | 06 — Pattern 9 |
| Video episodes + transcripts | time-synchronized modalities | style signatures, scene/plot detection | Multimodal Signature Stack (color + dialogue) | 07 — Pattern 7 |
| User profiles (social) | per-user topic distributions | diversity-aware exploration, filter-bubble mitigation | Data Portrait for Diversity-Aware Exploration | 07 — Pattern 6 |
| Two topic models of one corpus | term-document matrix | model selection / tuning | Topic-Model Comparison Workbench | 07 — Pattern 1 |

Reading rule: match granularity first, then filter by properties, then confirm the goal. When two rows match, prefer the one whose reference also covers the others via its Cross-references section (every reference ends with explicit hand-off pointers).

## Reference file guide

- **references/01-corpus-profiles-and-lexical-eda.md** — start here for any new corpus: staged validation, facet-first EDA, annotate-filter-rank pipelines, hypothesis testing on text proportions, lexical summary charts. Five patterns.
- **references/02-semantic-spaces-embeddings-and-topics.md** — embedding diagnostics, interactive lexicon building, similarity maps at scale, soft-membership topic workspaces, pseudo-label triage, uncertainty-aware retrieval, taxonomy-driven collection exploration. Seven patterns.
- **references/03-temporal-evolution-and-event-streams.md** — the time module: Arabica baseline, ThemeRiver-lineage streamgraphs, shape-strip pulses, falling-block streams with thread arcs, decluttered event timelines, burst detection with time-sliced networks, socially-bounded event detection, hierarchical topic rivers, spatio-temporal tag maps. Nine patterns.
- **references/04-document-profiles-and-close-reading.md** — the single-document module: gist icons, document cards, SeeSoft listings, distortion thumbnails, word trees, clause-frames, multi-region views, typographic channel encoding, writing-history DAGs. Nine patterns.
- **references/05-sentiment-opinion-and-stance.md** — the affect module: sentiment geography, hedonometer scoring with word-shift explanations, entity-mention triage posters, aspect mining (TFICF), feature-sentiment streams with certainty, sentiment-aware search, unit-representation browsers, stance fingerprint lanes, humanistic sentiment metaphors. Nine patterns.
- **references/06-networks-entities-and-conversation.md** — the relations module: network construction framework, Circos/Hive/Matrix plot formats, entity-pair explorers (NEREx), fingerprint matrices for character dynamics, split-triangle ambiguity matrices, echo-chamber dashboards, discussion floors, forum chromograms, media-monitoring dashboards, d-NPR 3D exploration. Ten patterns.
- **references/07-comparison-and-alignment.md** — the differences module: topic-model comparison workbenches, topic-coin maps, two-category vocabulary explorers, stylometric fingerprint strips, force-directed storylines, data portraits, multimodal signature stacks. Seven patterns.

## Script guide

- **scripts/text_eda_profiler.py** — Phase 1 triage. `--text-col` overrides text detection; `--json` for machine-readable output. Re-run after every corpus enrichment (new columns, filters, sampling). Exit codes: 0 success, argparse errors otherwise.
- **scripts/vis_data_prep.py** — Phase 2 tables. Subcommands: `ngrams`, `tfidf`, `lda`, `temporal-bin`, `cooccur`, `sentiment` (each with `--help`). Requires pandas + numpy; scikit-learn for `tfidf`; gensim for `lda`; umap-learn only for `--method umap`. Outputs are long-format CSVs designed to join on `doc_id` or `bin`.

## Cross-cutting design rules (from the literature, always apply)

1. **Reading order is sacred**: text-derived layouts fill left-to-right, top-to-bottom, maximum upper-left; print row-start anchors in large bar sets.
2. **One shared color language**: sentiment hue scales, class hues, and speaker colors stay consistent across every view of a dashboard; learn-once, read-everywhere.
3. **Drill-through is mandatory**: every aggregate (coin, glyph, bubble, pixel) must reach raw text — experts' first request in every study.
4. **Discrete beats continuous for accuracy**: bin skewed features (equi-depth classes), use discrete color bins for score channels, label endpoints.
5. **Pre-attentive first**: hot values get warm colors; thickness/brightness carry strength (border thickness, node brightness); double-encode critical channels (color AND angle/size).
6. **Absence is information**: render zero/empty states explicitly (empty boxes, gray crosses, faded options) — "no variation" must be visible, not missing.
7. **Determinism for comparison**: fixed seeds, same term-document matrix, same preprocessing on both sides of any comparison; never compare incommensurable value ranges numerically.
8. **Scale ceilings are real**: roughly 30 nodes before network density management; matrices stay readable to about 100 nodes; pixel strips to 10^4–10^5 blocks; word clouds cap near 300 terms; force layouts are the usual bottleneck, matrices the fallback.
9. **Modernize the NLP layer, keep the visual contract**: classical methods (TF-IDF, LDA, lexicons, median-cut) remain valid baselines; dense embeddings + UMAP/HDBSCAN and LLM extraction replace them where the pattern's Modern Implementation Stack says so — but encoding mappings, interaction mechanics, and validation disciplines transfer unchanged.
10. **Honest evaluation**: when no user study exists, report scenario walkthroughs and negative results as the sources do; name planned summative evaluations rather than overclaiming.

## Verification checklist (run before delivering any visualization)

- [ ] Data prerequisites of the chosen pattern are met (column presence, minimum volume, label crispness).
- [ ] Preprocessing followed the pattern's pipeline (including its cleaning quirks: contraction expansion, domain lexicon adaptation, stopword policy).
- [ ] Encoding channels match the pattern's specification (which channel carries which variable; rejected channels stay rejected).
- [ ] Interaction mechanics implemented (linked selection, hover-vs-click, freeze, filter chains — whichever the pattern names).
- [ ] Scale within the pattern's stated limits; density management applied if above them.
- [ ] Anti-patterns of the pattern avoided (read its Scale Limits section).
- [ ] Drill-through to raw text works for at least one sampled aggregate.
- [ ] Color accessibility checked (adjustable maps; colorblind-safe palettes where the pattern specifies them).
- [ ] Comparison views normalize the comparison target (same matrix, same seed, shared color scale).

## Progressive disclosure map

This file is the router; the depth lives in the references. Open exactly one reference per analytic branch (plus its Cross-references hand-offs), and only the pattern sections your matrix rows selected. Scripts produce the tables; references specify the drawings. When in doubt, re-run the profiler — corpus properties, not intuition, choose the idiom.
