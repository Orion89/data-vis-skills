# 01 — Corpus Profiles & Lexical EDA

This is the entry module of any text-EDA engagement: before topic models, networks, or dashboards, you validate the corpus and profile its lexical behavior. It covers the staged decision pipeline that turns raw text into evidence for engineering choices (preprocessing, representation, model class), corpus-abstraction shortcuts that eliminate EDA boilerplate, cheap annotator-derived features (POS profiles, polarity), the statistical-rigor layer that turns text-derived quantities into testable claims (proportions, confidence intervals, sensitivity checks), and the lexical-summary chart idioms (n-gram clouds, chords, bubbles) with their precision caveats. **Open this file when:** you have a new text collection and no idea what is in it; you need to decide cleaning/tokenization/representation; you must compare document groups with statistical honesty; or you need quick frequency summaries for a report.

## Pattern index

| # | Pattern | Visual idiom | Best for | Evidence |
|---|---------|--------------|----------|----------|
| 1 | Staged Corpus-Validation Pipeline | Repurposed tabular charts on text-derived features | First pass on any corpus; representation decisions | `text-eda-practitioner-pipeline` (2020) |
| 2 | Corpus Abstraction & Facet-First EDA | Facet-parallel frequency/length charts + phrase queries | Labeled-facet corpora; rapid repeated EDA | `textdata-library-text-eda-shortcuts` (2022) |
| 3 | Annotate→Filter→Rank→Plot per Facet | Category-filtered word bars + polarity boxplots | Which KIND of word carries signal; tone checks | `intermediate-text-eda-pos-sentiment` (2022) |
| 4 | Hypothesis Testing on Text Proportions | Sorted proportion bars + confidence-interval plots | Group comparisons you must defend statistically | `news-corpus-climate-coverage-hypothesis-testing` (2019) |
| 5 | Lexical Summary Charts | N-gram clouds, chord wheels, packed bubbles | Phrase summaries, small-set relations, storytelling | `advanced-ngram-cloud-chord-bubble-tutorials` (2022) |

---

## Pattern 1: Staged Corpus-Validation Pipeline

**Visual idiom:** No exotic encodings — text EDA is "90% feature engineering + 10% standard charts". Every chart is a repurposed tabular idiom (histogram, rank table, bar chart) applied to a text-derived feature, and each pipeline step outputs evidence for a specific engineering decision. The innovation is the FEATURE EXTRACTION layer, not new chart types.

**Evidence:** `text-eda-practitioner-pipeline` — Hadar 2020, "Exploratory Data Analysis for Text Data" (BigPanda Engineering blog; no DOI). CRISP-DM-framed pipeline demonstrated on Donald Trump tweets (Kaggle).

**When to use / When NOT to use:**
- *Use when:* starting ANY new text-mining project (tweets, tickets, reviews, logs) and you need fast decisions on preprocessing, representation, and model class; you want interpretable semantic features before ML; the data has timestamps you must relate to text volume/content.
- *Avoid when:* the text is very long per document (length-driven steps assume short samples — use the document-level pipelines of reference 04); the question is about a single document's meaning (reference 04); you need deep linguistic analysis (syntax, coreference) — this pipeline is vocabulary/statistics-level; you need publication-grade visual analytics (this is a terminal + matplotlib EDA routine).

**Data prerequisites:** a text column plus, ideally: a timestamp column (enables the text×time coupling step; otherwise defer to reference 03) and/or label columns (enables facet analysis, Pattern 2). Input granularity: short documents / stream items. Minimum sample size: not specified in sources; demo corpora range from ~1,500 to 142,000 documents — below a few hundred, frequency tables and topic word-lists become noise.

**NLP preprocessing pipeline:**
1. **Step 0 — LOOK AT THE DATA first.** Read raw examples and answer a fixed question list before any code: does text need special preprocessing? What artifacts exist (hashtags, @-usernames, URLs)? Are labels derivable from text or do they need domain knowledge? What visible patterns exist? How do texts connect to other columns?
2. **Length statistics.** Word count per document (`str.split().apply(len)`) → `describe()` + histogram. Map the result to representation decisions: TF-IDF too sparse for short texts; average Word2Vec too noisy for long texts; LSTM > vanilla RNN on long texts (source demo: mean 17 words, <10% under 5 words). RECORD the decision.
3. **Term frequencies.** CountVectorizer with English stop words PLUS domain-specific ones (source added `com`, then `http`/`https` iteratively). Top-50 unigrams, then top-50 BIGRAMS (`ngram_range=(2,2)`). Bigrams surface signature phrases ("crooked Hillary") and named entities/competitors, which already hint at differential sentiment toward them.
4. **Unknown-word (OOV) analysis.** Clean text (drop @/# tokens, strip non-alphanumerics, lowercase); count tokens NOT in an external reference word list (source used dwyl/english-words); sort by frequency. Feeds three decisions: (a) add frequent-but-uninformative tokens to domain stop words; (b) fused names/bigrams → upgrade the tokenizer; (c) stemming/lemmatization can reduce unknowns. CRITICAL when pre-trained embeddings or networks will be used: diff corpus vocabulary against the pre-trained resource's dictionary.
5. **Feature engineering.** Extract structured features (regex hashtag extraction → frequency → bar chart; entity types; sentence sentiment). Principle: once text yields FEATURES, all tabular EDA charts become applicable again.
6. **Semantic grouping (hand-off).** LDA topic modeling with per-topic top-10 word lists and argmax document assignment belongs to reference 02 — this pipeline stops at "features exist".
7. **Text × time coupling (hand-off).** If timestamps exist, per-topic weekly resampling (`resample('7D').size()`) and burst/seasonality reading belong to reference 03.

**Visual encoding specification:**
- *Length histogram:* x = word-count bins, y = document counts — a representation/model selection instrument, not decoration.
- *Frequency rank tables:* rank order = frequency; the domain stop-word list is the filter knob; bigram tables double as entity-attitude signals.
- *OOV table:* rank = out-of-vocabulary frequency; the measured quantity is the GAP between corpus vocabulary and reference dictionary.
- *Engineered-feature bar charts:* x = feature category (e.g., hashtag), y = count (top-20).
- *Topic-word lists (hand-off views):* per-topic top-10 words, rank = LDA weight — textual "legend" for each cluster.
- Legend needs: minimal — rank tables are self-labeling; histograms need bin edges stated.

**Interaction & exploration mechanics:** overview-to-detail: raw samples (qualitative feel) → aggregate statistics → vocabulary coverage → engineered features → semantic grouping → per-topic drill-down (topic composition chart → pick a topic → sample its raw documents, e.g. `data[data.topic==0].text.sample(5)` → topic time series → spot anomaly week → return to raw tweets of that week). The chain aggregates and disaggregates between MODEL OUTPUT and RAW TEXT at every level. Operators: domain stop-word refinement, n-gram order switching (unigram↔bigram), topic-count selection, per-topic document sampling, time resampling granularity. EDA credibility comes from this aggregation↔raw-text loop: keep every aggregate view one step from raw text.

**Scale limits & anti-patterns:** CountVectorizer/LDA scale to hundreds of thousands of short documents; small corpora make frequency lists and topic word-lists noisy; OOV analysis depends on the reference dictionary's coverage (plain-English lists inflate OOV on social-media jargon); platform artifacts require per-platform cleaning rules; LDA topic count is a judgment call (source itself was inconsistent: text said 10 topics, code instantiated 20); argmax topic assignment discards mixed-topic documents; the routine is static charts/tables (no linked views) — fine for EDA, not for publication analytics; never compare raw counts across unequal-volume groups without Pattern 4's proportions.

**Modern implementation stack:** pandas + `sklearn.feature_extraction.text.CountVectorizer`/`TfidfVectorizer`; matplotlib or Plotly/Altair for histograms and bars. Modern upgrades where the source used 2020-era choices: spaCy `nlp.pipe` for tokenization/NER feature extraction (faster, production-grade); `sentence-transformers` embeddings + UMAP when you need semantic (not lexical) coverage checks; `hdbscan`/BERTopic instead of raw LDA when topics are the goal (reference 02). The bundled script `scripts/text_eda_profiler.py` automates steps 1–5 (inventory, duplicates, length quantiles + histogram, vocabulary/TTR/hapax, vocabulary growth curve, quality flags, per-label discriminative terms, property-driven recommendations) — run it first on any new corpus.

**Gotchas & validation:** iterate the stop-word list as the OOV report reveals noise tokens; accept minor artifacts (source's top-words list contained "u" from U.S./U.N. acronyms) instead of over-cleaning when decisions don't depend on them; validate every statistical view against raw text or domain facts (the source cross-checked topic time series against the election calendar).

---

## Pattern 2: Corpus Abstraction & Facet-First EDA

**Visual idiom:** "Facet-parallel frequency charts" — the SAME chart type rendered once per labeled subset (sentiment class, category, time bucket) with shared binning, placed side by side so differences pop; plus phrase-level document-frequency queries as a search-style probe. The design lesson is pairing (identical chart per facet, shared binning), not novel channels.

**Evidence:** `textdata-library-text-eda-shortcuts` — Koráb 2022, "Exploratory Data Analysis of Text Data – Do it Faster with TextData" (Towards Data Science blog; no DOI). Library review of the Python package `text_data` on a cleaned 5,000-review IMDb subset.

**When to use / When NOT to use:**
- *Use when:* rapid first-pass EDA on document collections WITH labeled facets; you repeatedly need the same five questions (how big is the corpus? frequent terms/n-grams per facet? length distributions per facet? which documents match a phrase? how do facets compare?); teaching EDA where API brevity matters.
- *Avoid when:* production analytics (the demoed library is early-stage/possibly unmaintained — the PATTERNS transfer, the package may not); large corpora (in-memory n-gram indexes); you need rich text graphics (clouds/networks/topics are out of scope); you need brushing/linking (static renders only). The durable takeaway is explicit in the source: write your OWN thin Corpus helper once your helper module exists.

**Data prerequisites:** documents with at least one categorical label (facet) — sentiment, category, time bucket; facets are derived from labels BEFORE analysis so every method is automatically facet-aware. Input granularity: documents. Demo scale: 5,000 documents; in-memory indexes grow with corpus size.

**NLP preprocessing pipeline:**
1. Wrap the collection in a Corpus-like object exposing: `vocab_size` (49,539 in the demo), `num_words` (611,098), `doc_lengths`, `most_common(k)`, n-gram indexes, document-match queries.
2. Implement **facet slicing by document-index sets** (`corpus.slice(set_of_indices)`) so all methods work unchanged on subsets.
3. Provide BOTH `search_document_count(phrase)` (absolute; source: "excellent movie" → 195 matches) and `search_document_freq(phrase)` (relative; 3.9% of subset) — the relative form enables cross-corpus comparison.
4. Build n-gram indexes per order lazily and cached (`add_ngram_index(n=2)` → `ngram_indexes[2].most_common(10)` per facet; also n=3).
5. Offer **log-odds ratio** per facet as a first-class method — it turns "most common per facet" into "most DIFFERENTIAL per facet", the sharper EDA question (the source lists it as a library capability not yet exercised in the demo).

**Visual encoding specification:**
- *Facet-parallel bigram/term bar charts:* y = term label (categorical), x = frequency — ALWAYS sort categorical axes by value (the source documents a real usability bug: unordered labels).
- *Facet-parallel length histograms:* x = length bins (shared binning, `max_bins=20`), y = document count; the side-by-side comparison IS the analysis (source finding: negative reviewers write longer reviews — "write their hearts out").
- *Phrase query results:* count + percentage — a textual table, not a chart.
- *Implied library views:* heatmap and frequency-map for term co-occurrence/distribution.
- Legend needs: facet identity via panel titles, not color.

**Interaction & exploration mechanics:** corpus summary → per-facet most-common lists (words, bigrams, trigrams) → distribution check → phrase query → sample documents by facet slice. Query methods double as drill-down: from an aggregate finding, immediately count or frequency-rank its supporting documents. Operators: index-set slicing, phrase search (count/freq modes), n-gram order selection, `most_common(k)` depth, bin control. No brushing/linking (static Altair output).

**Scale limits & anti-patterns:** in-memory n-gram indexes don't scale to very large corpora; unordered categorical axes mislead; percentage form is mandatory when corpora differ in size; the abstraction adds an indirection layer — keep it thin or replace with your own helpers; sentiment labels are required for the facet workflow as demoed.

**Modern implementation stack:** the bundled `scripts/vis_data_prep.py` provides the equivalent one-liners without the library: `ngrams` (frequency tables per order), `category-freq` (per-label frequencies + ratio vs rest — the log-odds-adjacent discriminative measure), `temporal` (facet = time bin). For rendering, Altair or Plotly with facet columns (`alt.Chart(df).mark_bar().encode(y="term:N", x="count:Q", color="facet:N")`); pandas `groupby` + `value_counts` replaces Corpus internals. For discriminative vocabulary at scale, modern equivalents of log-odds: chi-square, pointwise mutual information, or classifier log-odds with `sklearn.feature_extraction.text` + `LogisticRegression` coefficients (reference 07 covers ScatterText-style two-category exploration).

**Gotchas & validation:** pre-clean consistently (the demo subset had numbers/stopwords/special characters removed — state your cleaning); keep the full data when using balanced/subset slices for iteration; be explicit about coverage gaps in any library review (the source honestly lists missing expectations, e.g., no word cloud).

---

## Pattern 3: Annotate→Filter→Rank→Plot per Facet (Intermediate Features)

**Visual idiom:** "Annotated word portraits" — frequency-ranked words WITHIN a grammatical category per label facet (horizontal bar panels), plus tone as a position on a −1..1 axis boxplotted per label. One template governs both: ANNOTATE every token/sentence with a model output → FILTER/AGGREGATE by category → RANK → PLOT per facet. The annotator is swappable; the skeleton is fixed.

**Evidence:** `intermediate-text-eda-pos-sentiment` — Monigatti 2022, "Intermediate Data Analysis Techniques for Text Data" (TDS Archive blog; no DOI). Balanced 450+450 subset of women's e-commerce clothing reviews; nltk universal POS + TextBlob.

**When to use / When NOT to use:**
- *Use when:* mid-level EDA on labeled corpora (reviews, tickets, feedback): you want part-of-speech profiles per class and a quick tone check; you need explainable, dependency-light features before modeling; teaching NLP-adjacent EDA.
- *Avoid when:* lexicon sentiment is inadequate (irony, domain jargon, non-English — use a contextual model); you need syntactically deep analysis (dependencies, coreference) — POS is coarse; huge corpora without sampling (per-document tagging cost); the goal is topic discovery rather than class comparison (reference 02).

**Data prerequisites:** labeled documents (the source balanced 450 five-star + 450 one-star reviews — balanced, column-minimal subsets are faster to iterate and clearer to teach; keep full data for final analysis). Input granularity: documents + sentences.

**NLP preprocessing pipeline:**
1. Tokenize; POS-tag with a COARSE tagset (universal POS — 12 tags; robust across domains and taggers, avoids fine-grained tagset confusion; source: `nltk.pos_tag(tokens, tagset="universal")`).
2. **Tag-parametric ranking:** keep tokens whose tag == target (e.g., ADJ) AND not in stop words → `Counter.most_common(10)` → repeat per label facet. Repeat for each category of interest (ADJ, NOUN, VERB) to profile how each class differs between facets.
3. **Sentiment polarity:** per-sentence polarity, document polarity = MEAN of sentence polarities (scale −1..+1; worked example: "I love the cut" = 0.5, "I hate the color" = −0.8, combined = −0.15 — mixed sentences land near zero; multi-sentence [0.5, 0.0, 0.5] exposes a neutral middle sentence).
4. Store both as dataframe columns; keep annotators swappable (any POS tagger, any lexicon/model) — the skeleton is the durable artifact.

**Visual encoding specification:**
- *Category-filtered bar charts:* y = word label (sorted by frequency), x = count; one panel per label facet. The insight comes from reading the category-filtered ranking (source: adjectives "small/fit/big/large" dominate negative reviews → the complaint theme is FIT, not quality — the EDA output is a testable domain claim).
- *Polarity boxplots:* x = label facet (categorical), y = polarity distribution (−1..1); boxplot (not bar-of-means) shows spread/median.
- *POS-tagged example sentence (teaching visual):* categorical hue = grammatical class — makes the annotation layer visible.
- Legend needs: facet labels on panels; tag-color mapping when showing tagged text.

**Interaction & exploration mechanics:** term-frequency tables (fundamental tier) → pick a grammatical category → rank its top words per facet → interpret as domain hypothesis; separately: polarity per document → distribution per class → verify the cheap lexicon AGREES WITH HUMAN LABELS (boxplot separation validates both annotator and labels). Operators: tag selection (ADJ↔NOUN↔VERB), stopword filtering, `most_common(k)` depth, facet switching, sentence-vs-document granularity.

**Scale limits & anti-patterns:** nltk `pos_tag` on a joined corpus is slow and memory-hungry — tag per document instead; lexicon polarity is English-only, misses sarcasm/context, coarse; mean-of-sentences aggregation hides intra-document tone shifts; balanced subsets discard class priors (report this caveat); NON-separation of polarity distributions between label classes is a red flag for lexicon/label quality — treat sentiment here as EDA VALIDATION, not the end product.

**Modern implementation stack:** spaCy POS tagging (`nlp.pipe`, `token.pos_`/`token.tag_`) is faster and production-grade vs nltk; for sentiment, choose by register: `vaderSentiment` (social media), TextBlob (simple lexicon, as in source), or a transformer model (`transformers` pipeline `text-classification`, or LLM extraction with a fixed label schema) when irony/domain jargon/non-English matter — state which annotator you used, since the boxplot's validity depends on it. `scripts/vis_data_prep.py sentiment --engine auto|textblob|vader` computes per-document polarity with optional per-group aggregation; plotting with seaborn/Altair boxplots and sorted horizontal bars.

**Gotchas & validation:** always sanity-check annotator output on 5–10 hand-labeled examples before batch-applying; remember the averaging semantics (document polarity = mean of sentence polarities — inspect sentence-level values when a document's polarity seems flat); use the facet-parallel layout so differences are visible without computation.

---

## Pattern 4: Hypothesis Testing on Text Proportions (Statistical Rigor Layer)

**Visual idiom:** sorted proportion bars against a corpus baseline + confidence-interval plots per group comparison — plain pandas/matplotlib bars and histograms whose analytical value lives in the DERIVED quantities (proportions, CIs), not the chart forms. "Corpus vitals then group comparisons."

**Evidence:** `news-corpus-climate-coverage-hypothesis-testing` — Thompson 2019, "Tutorial: Text Analysis in Python to Test a Hypothesis" (Dataquest blog; no DOI). 142,000+ articles from 15 US outlets (mostly 2016–2017); climate-change coverage hypothesis. Further reading cited by source: Olteanu et al. 2015 (ICWSM).

**When to use / When NOT to use:**
- *Use when:* testing whether a lexically-identifiable topic's prevalence differs across document groups (outlets, departments, platforms, periods); you can hand-curate group metadata; you need statistically honest comparisons rather than raw count rankings; publishing findings that must survive scrutiny.
- *Avoid when:* the topic has no reliable lexical signature (use topic modeling + classification, reference 02); groups number in the hundreds (metadata curation won't scale — use automatic classification); per-document prediction is the goal; temporal dynamics are the question (dates were deprioritized in the source — reference 03); publication requires multiple-testing corrections (add them — the source does not).

**Data prerequisites:** documents + a group-defining metadata table (hand-collected with CITED sources: ownership type — independent/non-profit/corporate/private-LLC; political slant from Wikipedia, allsides.com, mediabiasfactcheck.com-type sources); a timestamp column is optional but usually present. Input granularity: documents. Demo scale: 142K documents, 15 outlets, three CSVs merged into one DataFrame.

**NLP preprocessing pipeline:**
1. **Write the null hypothesis FIRST** ("population proportions equal between groups") before touching data; collect group metadata by hand with cited sources — this human layer is what turns text analysis into a testable study.
2. Merge multi-file corpora into one DataFrame; verify against the dataset's own summary chart (article counts per outlet) to catch missing data early.
3. Corpus-validation EDA (Pattern 1 steps): cleaning (lowercase, punctuation removal), `num_wds` and `uniq_wds` (set-based unique count — set semantics drop duplicates), empty-article removal, groupby(publication) aggregates, stopword-filtered Counter frequencies with `most_common(k)`.
4. **Regex topic detection with ambiguity discipline:** prefer stems with bounded-gap alternation over bare keywords (source: stem "chang" followed by "climate" within 1–5 words OR reverse order, implemented with `(?:\w+\W+){1,5}?` + `|`); EXPLICITLY exclude polysemous keywords ("environment", "sustainability", bare "climate"); TEST the pattern against true mentions AND false-positive contexts before batch-applying; store the result as a boolean column per article.
5. **Proportions, never raw counts:** per group, flag-sum ÷ group size (outlets publish unequal volumes); compute the corpus-wide baseline proportion (source: 3.1%) as reference.
6. **95% confidence intervals on p1−p2** (point estimate ± critical value × standard error; helper functions per piece); decision rule: interval excluding zero → reject H0. Report EVERY pair, including non-significant ones (source: private vs non-profit [−0.3%, 0.5%] contains zero — the null result is part of the finding; significant results: Left−Right [1.8%, 2.1%], LLC vs corporation [0.3%, 0.7%], non-profit vs LLC [0.6%, 1.2%]).
7. **Sensitivity analysis:** re-assign subjective/borderline labels (source: re-slanted Business Insider, NY Post, NPR to "center") and report whether conclusions survive.

**Visual encoding specification:**
- *Article-count bar charts:* x = publication, y = count; two sort orders = two readings (lookup-by-name vs magnitude-ranking).
- *Length/diversity histograms:* x = binned counts, y = articles; skewness reading guides whether means are outlier-driven (explicit motivation for visualizing distributions rather than trusting averages; word counts skewed, unique-word counts closer to Gaussian).
- *Groupby bar charts:* x = publication or bias group, y = aggregated measure (count, mean words, mean unique words).
- *Coverage-proportion bars:* x = outlet/group sorted by value (Vox 8% max → NY Post 0.7% min), y = proportion; baseline as reference line.
- *CI plots:* interval per group pair on p1−p2; zero-exclusion is the significance visual.
- Legend needs: baseline reference, significance markers on CIs.

**Interaction & exploration mechanics:** each stage gates the next — EDA validates the corpus before hypothesis testing touches it; regex refinement loops against examples; group definitions are stress-tested via variants; results narrative: significant contrasts (right-leaning outlets cover the topic ~2pp less; corporations/LLCs less than non-profits) plus honest nulls. Operators: sorting toggles (name vs value), groupby re-aggregation, stopword filtering, regex pattern refinement, group re-definition, pairwise CI computation.

**Scale limits & anti-patterns:** regex detection has recall limits (misses articles ABOUT the topic without the phrase — topic models would catch more, as the article acknowledges); hand-collected metadata doesn't scale beyond ~15 groups; proportion CIs assume independent documents (same-outlet correlation can inflate significance); no multiple-testing correction across the many pairwise comparisons (add Bonferroni/BH when publishing); comparing raw counts across unequal groups is the central anti-pattern; single-topic focus.

**Modern implementation stack:** pandas for merges/groupbys; `statsmodels.stats.proportion` or `scipy.stats` for two-proportion CIs/tests; `re` with named groups for topic patterns. Modern equivalents for the detection layer when regex recall is insufficient: zero-shot classification (`transformers` zero-shot pipeline or an LLM with a yes/no prompt schema) to flag topic membership, then apply the SAME proportion/CI statistics — the statistical layer is annotation-agnostic. Plotly/Altair for sorted bars and CI error bars; `scripts/vis_data_prep.py category-freq` gives the per-group frequency substrate, and `scripts/text_eda_profiler.py --label-col` gives per-label distributions + discriminative terms.

**Gotchas & validation:** test regex on examples before batch application; remove empty documents and re-measure; plot distributions before relying on averages; stress-test subjective metadata; correct a common misunderstanding — significance is about the INTERVAL excluding zero, not about "proving" a difference; cite metadata sources so readers can audit the human layer; accept minor frequency artifacts ("u" from acronyms) rather than over-cleaning when the hypothesis doesn't depend on them.

---

## Pattern 5: Lexical Summary Charts (N-gram Clouds, Chords, Bubbles)

**Visual idiom:** three presentation-grade lexical summaries, each positioned by ANALYTIC ROLE: n-gram word cloud = "phrase-sized typography" (a bigram is ONE token, not two words) for phrase-level frequency summary; chord diagram = "a wheel of relationships" (entities on a rim, arcs inside sized by co-occurrence strength); packed bubble chart = "a cluster of coins" (area = frequency, position purely space-filling). Chart choice is driven by the question (frequency vs relation vs presentation), not fashion.

**Evidence:** `advanced-ngram-cloud-chord-bubble-tutorials` — Text Mining Stories editors (Koráb) 2022, "Advanced Visualisations for Text Data Analysis" (TDS blog; no DOI). Python implementations on the IMDb 50K cleaned subset; references: Data Visualisation Catalogue (chord), Tableau docs (packed bubble).

**When to use / When NOT to use:**
- *Use when:* phrase-frequency summaries of announcements/titles/abstracts (n-gram clouds); many-to-many relationship discovery among a SMALL entity set, including fraud-ish patterns like shared email/discount abuse (chords); data storytelling and stylized-fact introductions (bubbles).
- *Avoid when:* you need interactive exploration of large corpora (all three are static snapshots); chord node count is large (arc spaghetti — aggregate/filter first, or use reference 06's network formats); you need precise value reading (clouds and bubbles are comparative, not exact — use bar charts); color must carry meaning (the source leaves it decorative — encode it deliberately when the data supports it).

**Data prerequisites:** documents with a frequency/n-gram layer; for chords, a defined node set (entities/keywords/phrases — e.g., movie qualities, titles, verbal ratings) and integer co-occurrence counts within documents; for bubbles, a top-k frequency measure. Demo scale: cleaned 5,000-document subset. Minimum metadata: a categorical facet (e.g., sentiment) for comparative clouds.

**NLP preprocessing pipeline:**
1. **N-gram cloud:** tokenize → extract bigrams with collocation filtering (`collocations=True`, `collocation_threshold=2` removes spurious pairs) → count → render; for trigrams+, build a frequency dictionary and use `generate_from_frequencies(trigrams_dict)`; split by facet and render side-by-side clouds for comparison.
2. **Chord:** define nodes + edge weights (co-occurrence within the same document; source example: "bad movie" bigram mentioned 40× with "special effects") → build NetworkX graph → compute node degrees (candidate sizing/labeling signal) → render CircosPlot (nxviz) or D3 chord layout.
3. **Bubbles:** top-k items with frequency measure → dimensions (labels) + measures (size) → compactness-optimized packing with a `bubble_spacing` parameter.
4. The co-occurrence substrate is exactly what `scripts/vis_data_prep.py cooc --scope sentence --window 2` produces (term1, term2, count); apply frequency/collocation thresholds at CONSTRUCTION time as the dynamic-filtering idea.

**Visual encoding specification:**
- *N-gram cloud:* size = n-gram frequency; spatial arrangement = packing algorithm (NO semantic position); color = free/optional (not semantically encoded in the source — flag: make it meaningful when possible); grouping = separate clouds per facet.
- *Chord:* angle/position on rim = entity identity (categorical, no metric ordering implied); arc length/thickness = co-occurrence strength; radial layout places all entities equidistant (circos convention).
- *Bubble:* area = frequency; position = compactness-optimized packing (carries NO data — never encode data in bubble position); color = decorative in the source (a legitimate but weak choice — fine for presentation, unusable for analysis).
- Legend needs: clouds are self-labeling; chords need entity labels on the rim; bubbles need direct labels.

**Interaction & exploration mechanics:** no built-in interaction (static); the exploration path is upstream: compute n-grams → inspect dominant phrases → build the co-occurrence graph → read chords for surprising pairings (source: Bond rated poorly due to acting vs Hobbit praised for special effects) → summarize via bubbles for presentation. Operators: comparative facet splitting, construction-time threshold filtering, degree computation. No brushing/zoom/tooltips in the static implementations.

**Scale limits & anti-patterns:** n-gram clouds degrade when the n-gram space explodes (frequency/collocation thresholds are mandatory); chords become unreadable beyond a few dozen nodes; bubbles are pure presentation; all static — no brushing/zoom/tooltips; pinned older dependencies in the source (nxviz 0.6.3).

**Modern implementation stack:** Python: `wordcloud` (collocations, `generate_from_frequencies`), `networkx` + Plotly chord (`go.Chord`) or D3 chord layout / `pycircos` (modern replacement for nxviz), matplotlib `BubbleChart` or D3 pack layout. JS: Observable Plot / D3 for interactive chords and packs (hover tooltips restore the lost interaction layer). For larger relational sets, hand off to reference 06 (circos/hive/matrix formats with the hairball rule beyond ~30 nodes).

**Gotchas & validation:** always sort any categorical axis; state collocation thresholds; verify chord arc weights against the underlying edge table before presenting; remember clouds/bubbles support COMPARATIVE reading only — never present them as precise-value instruments.

---

## Cross-references

- **references/02-semantic-spaces-embeddings-and-topics.md** — when frequency profiling is not enough: LDA/NMF topic modeling with interactive refinement, embedding EDA battery, distance maps, clustering.
- **references/03-temporal-evolution-and-event-streams.md** — when a timestamp column exists: time-binned n-gram baselines (the Arabica pattern generalizes Pattern 1's step 7), topic evolution, burst detection, event streams.
- **references/04-document-profiles-and-close-reading.md** — when documents are long or the question is per-document rather than corpus-level.
- **references/05-sentiment-opinion-and-stance.md** — when Pattern 3's lexicon polarity is too coarse: feature-based sentiment, aspect mining, stance, contextual models.
- **references/06-networks-entities-and-conversation.md** — when Pattern 5's chord outgrows a few dozen nodes: full network construction, circos/hive/matrix formats.
- **references/07-comparison-and-alignment.md** — when Pattern 4's group comparison needs discriminative vocabulary at scale: ScatterText-style two-category explorers, data portraits.