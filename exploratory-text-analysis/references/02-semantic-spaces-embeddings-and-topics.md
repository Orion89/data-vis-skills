# 02 — Semantic Spaces, Embeddings & Topics

This module covers the discovery of LATENT semantic structure: what a corpus means collectively, once word counts are not enough. It spans the two engines that produce semantic structure — (a) embedding spaces (static word vectors or modern sentence transformers) and (b) topic/clustering models (LDA, NMF, and their modern descendants) — plus the diagnostics that validate either before use, the 2D maps that make high-dimensional similarity readable, and the human-in-the-loop refinement loops that turn automatic structure into analyst-vetted structure. **Open this file when:** you have embeddings (or need them) and must audit their sanity/bias/redundancy; you need topic models or clusters and want the analyst to shape them; you must map semantic similarity spatially at scale; you need user-defined concepts scored transparently; or you must triage pseudo-labels and ranking uncertainty.

## Pattern index

| # | Pattern | Visual idiom | Best for | Evidence |
|---|---------|--------------|----------|----------|
| 1 | Embedding-Space Diagnostic Battery | Word lists + histograms + covariance heatmap | Auditing any embedding matrix before downstream use | `glove-embeddings-eda-techniques` (2023) |
| 2 | Interactive Lexicon Building & Concept Scoring | Clustered word recommendations + highlighted ranked retrieval | Custom-domain concepts; transparent steerable scoring | `conceptvector-interactive-lexicon-building-word-embedding` (2018) |
| 3 | Semantic Similarity Maps at Scale | Distance-based 2D map + density/label/scatter view modes | Hundreds–10k+ items; landscape overviews | `vosviewer-bibliometric-distance-maps` (2010); derivative: `conceptvector-interactive-lexicon-building-word-embedding` |
| 4 | Soft-Membership Topic Workspace | Cluster-aware node-link map + editable keyword weights + change tracer | Interactive, human-vetted topic refinement | `ivisclustering-interactive-lda-document-clustering` (2012); `semi-supervised-nmf-interactive-topic-modeling` (2013) |
| 5 | Pseudo-Label Triage Triptych | Dual-confidence squash plot + neighbor-colored glyphs + explainer bars | Auditing bootstrapped/semi-supervised labels | `interactive-co-training-mislabel-inspection` (2016) |
| 6 | Uncertainty-Aware Multi-Entity Retrieval Map | Density graph + bent box-plot glyphs + bundled propagation flows | Curating social-media samples; auditing rankings | `mutualranker-uncertainty-aware-microblog-retrieval` (2016) |
| 7 | Taxonomy-Driven Collection Explorer | Keyword cloud + radial motif hierarchy over curated metadata | Unknown/unique collections too noisy for auto-NLP | `speculative-wanderverse-literary-collection-explorer` (2016) |

---

## Pattern 1: Embedding-Space Diagnostic Battery

**Visual idiom:** "The embedding space as a map you interrogate" — words are points; questions are vector operations; answers come back as WORD LISTS (top-10 nearest/farthest, largest/smallest magnitude, most masculine/feminine, cluster members, component extremes) plus three chart forms: a magnitude histogram, a 2D PCA scatter colored by k-means cluster, and a dimension×dimension covariance heatmap. Every number is anchored by printing the actual words — tables/heatmaps are navigation, the words are the findings.

**Evidence:** `glove-embeddings-eda-techniques` — Dalvi 2023, "Diving into Word Embeddings with EDA" (TDS blog; no DOI). GloVe 6B.300d; bias method follows Bolukbasi et al. 2016.

**When to use / When NOT to use:**
- *Use when:* you inherited or selected an embedding matrix and must understand its structure, sanity, biases, and redundancy before fine-tuning or retrieval work; you need cheap, model-agnostic diagnostics; you teach linear-algebra intuitions about semantic spaces.
- *Avoid when:* you need a production EDA dashboard (these are one-shot analyses); embeddings are contextual/transformer-based and dynamic per token (static-file assumptions break — though the battery transfers to mean-pooled sentence vectors); the research question requires formal bias METRICS rather than exploratory inspection (cite dedicated debiasing literature); stakeholder-facing visuals are required (text-list EDA doesn't present well without rendering).

**Data prerequisites:** a word→vector matrix (demo: 40,000 words × 300 dims, loaded as top 10% of lines from glove.6B.300d for speed). No labels, no timestamps required. Minimum sample: not specified; k-means/PCA need enough vectors for stable structure (demo uses 40K).

**NLP preprocessing pipeline:**
1. Load the embedding file (word + d components); subsample (top 10% or frequency filter) when 40K+ vectors slow exploration.
2. Implement cosine similarity AND Euclidean distance in NumPy; build nearest/farthest-k lookup with a `reverse` flag (higher Euclidean distance = LOWER similarity); run SANITY probes on known words (does "Boston Red Sox" appear under unrelated words? does verb "share" behave like a verb?).
3. Test analogy arithmetic (A − B + C) under BOTH metrics; report similarity scores for expected vs actual winners (source negative results: king−man+woman fails under cosine — queen 0.78 vs king 0.66; works only with Euclidean+reverse).
4. Compute vector norms; rank largest/smallest; histogram them (expect common words LOW magnitude, rare/specific HIGH; source range 2.6–17, ≈ normal); interpret extremes by printing words.
5. Build concept directions as MEAN-DIFFERENCE vectors over curated contrast pairs (he−she, man−woman, …); rank corpus words by projection; run a BIAS TEST with a theoretically neutral word (nurse–man vs nurse–woman cosine gap; calibrate against a known unrelated pair — 0.45 ≈ cat–leopard).
6. Run k-means (generous k, e.g., 300 for 40K words; FIXED SEEDS — k-means is non-deterministic); write an inspector: given a word, print its cluster members + nearest/farthest clusters (source: bird cluster → DISEASE words, because the corpus discusses bird flu — corpus-bias discovery with no visual cue).
7. Fit PCA; for each of the first ~10 components print top positive/negative loadings as word lists (component 9: Middle Eastern/South Asian/Southeast Asian ↔ North American/British terms; component 3: decimal numbers).
8. Project to 2-D, color by cluster; judge readability HONESTLY — source verdict: "a total mess" except two pockets (names near top, decimal numbers bottom-left). Do not present the scatter as a semantic map.
9. Compute the 300×300 feature covariance matrix; heatmap it; near-uniform blank field = dimensions nearly uncorrelated (GOOD — little redundancy); investigate every off-diagonal outlier (components 9 & 276, covariance 0.308) by printing loadings in BOTH sign directions (both track function words + ubiquitous numbers).

**Visual encoding specification:**
- *Magnitude histogram:* x = vector norm, y = frequency.
- *PCA 2-D scatter:* x/y = first two principal components; COLOR = k-means cluster id — the overlay is the key encoding decision.
- *Covariance heatmap:* rows/columns = embedding dimensions; cell shade = covariance; strong self-correlation diagonal expected.
- *Nearest/farthest lists:* rank order = similarity rank; reverse mode exposes ANTIPODES (cheap negative-space probe).
- Interpretation discipline: every quantitative result paired with its word evidence.

**Interaction & exploration mechanics:** no linked interactive views; the loop is computational: pick a word → nearest/farthest lists → pick a concept pair → difference vector → rank → pick a word → cluster + nearest clusters → pick a PCA component → extreme loadings → covariance outlier → basis-vector similarities both directions. Operators: similarity ranking with reverse, cluster inspection with cluster-distance context, sign-reversal loading inspection, bias hypothesis testing, magnitude distribution checking (Q-Q plot suggested for rigor). NEGATIVE-RESULT REPORTING IS A FEATURE: several probes fail (naive analogy under cosine, 2D PCA unreadable) — the battery documents what does NOT work.

**Scale limits & anti-patterns:** sklearn k-means/PCA on 40K×300 is fine; the subsample trades coverage for speed; k-means non-determinism requires fixed seeds; 2-D PCA of 300-d embeddings is mostly uninterpretable (only pockets); bias-direction quality is bounded by curated contrast pairs; results reflect the TRAINING CORPUS, not language in general (GloVe verb artifacts); no interactive visualization — terminal/report style.

**Modern implementation stack:** the battery is embedding-agnostic: for modern contextual embeddings, mean-pool `sentence-transformers` token vectors per word/type, or run the identical probes on sentence embeddings; replace PCA with `umap-learn` for projection (but keep the honest-readability judgment — UMAP neighborhoods are more readable yet still not metric); replace k-means with `hdbscan` when cluster count is unknown; `plotly` scatter for the colored projection, `seaborn` heatmap for covariance. Keep NumPy cosine/Euclidean probes — they remain the cheapest sanity layer.

**Gotchas & validation:** fixed seeds everywhere; report metric-sensitivity of analogy results instead of abandoning the probe; calibrate bias gaps against known-unrelated pairs; always print the words behind a number; treat "corpus says X" findings (bird→disease) as discoveries about the training corpus, not about semantics.

---

## Pattern 2: Interactive Lexicon Building & Concept Scoring

**Visual idiom:** "Concepts as LENSES you grind yourself" — a concept is three keyword sets (positive Lp, negative Ln, IRRELEVANT Li); seed words in, the embedding space presents recommended words in semantic CLUMPS (k-means groups + t-SNE neighborhood map), you approve/reject chunks; the corpus is then viewed THROUGH the lens: ranked retrieval with the score-driving words HIGHLIGHTED IN YELLOW, a temporal concept-strength view, and a BRUSHABLE two-concept score scatterplot with binned, space-filling dots.

**Evidence:** `conceptvector-interactive-lexicon-building-word-embedding` — Park et al. 2018 (IEEE TVCG, InfoVis 2017), DOI 10.1109/TVCG.2017.2744478. Validated: 15-person study vs WordNet/Thesaurus.com (precision 0.64 vs 0.31/0.38, p<.01); Spearman ≈0.8 vs Hedonometer gold ranking (GloVe+KDE best, >0.4 with <200 seeds; KDE beats logistic regression above ~300 seeds); expert review vs Empath.

**When to use / When NOT to use:**
- *Use when:* analyzing a custom-domain corpus (comments, tweets, reviews, transcripts) where generic lexicons misfire on context-shifted words (source: Empath's blind application to Clinton/Trump tweets put Trump's mocking "lightweight" in 'alcohol', "bush" in 'plant' — and the significant differences VANISHED after lexicon repair); you need USER-DEFINED bipolar/unipolar concepts with transparent steerable scoring; analysts must explain WHY a document matched.
- *Avoid when:* you need latent topic DISCOVERY rather than user-specified concepts (complementary — Pattern 4); context-sensitive semantics beyond keyword sets matter (negation scope, sarcasm, anaphora); the corpus is too small for reliable embedding neighbors; false-negative auditing is the goal (highlighting only exposes present words); fully automated pipelines are required (human-in-the-loop by design); non-English without suitable pretrained embeddings.

**Data prerequisites:** documents + a word-embedding space (source: GloVe trained on 171,729 Wikipedia articles; 142,275 keywords after dropping non-alphanumerics and <10 occurrences). Concepts need seed words (bipolar = Lp+Ln non-empty; unipolar = empty Ln). Demo scale: ~3,000 tweets per candidate; NYT comments from articles with >300 comments.

**NLP preprocessing pipeline:**
1. Model each CONCEPT as three keyword sets (Lp, Ln, Li); make "mark irrelevant" first-class — it encodes corpus-specific meaning shifts (polysemy, nicknames, sarcasm) without rebuilding the lexicon.
2. Recommend lexicon candidates by embedding nearest-neighbor expansion of the seed sets; cluster recommendations with k-means (k≈5) and show a t-SNE 2D map — chunk-level accept/reject is dramatically faster than word-level, irrelevant fillers self-group, and OUTLIER SEED TERMS become visually detectable (P1 removed an overly broad seed after seeing it as an outlier in t-SNE).
3. Score word→concept relevance with a KERNEL-DENSITY Bayesian model over embedding vectors: p(q|L) = mean Gaussian-kernel similarity to each set (bandwidth σ = strictness knob: small σ = narrow concept, large σ = broad); priors p(L) = |L|/(|Lp|+|Ln|+|Li|); final signed score r(q,C) = (1−p(Li|q))·(p(Lp)·p(q|Lp) − p(Ln)·p(q|Ln)) ∈ [−1,1]; irrelevant words pull scores to 0; document score = mean of word scores.
4. Close the loop in ONE interface: apply concept → ranked list with yellow highlights → notice an unexpected highlighted word ('disaster', 'storm') → promote/demote in situ → rankings recompute live. Cache one-to-all embedding distances INCREMENTALLY (LRU ~10k pairs) since edits are word-at-a-time — real-time interaction is a design requirement.
5. Multi-concept exploration: two-concept score scatterplot, both dimensions binned with space-filling dots (outliers AND density visible), brushing filters the ranked list, per-concept weight sliders for combined ranking (NYT Picks: brush comments high on 'tidal flooding' AND negative-'economy').
6. Add a temporal view of concept strength to catch signal evolution.
7. Choose the embedding training corpus to MATCH the analysis corpus and surface the dependency (fiction-trained embeddings produced 'shipping'/'readers' for politics seeds; Wikipedia-trained produced legalese for 'grievance').

**Visual encoding specification:**
- *Concept-building view:* recommendations grouped into k-means clusters (text lists per cluster) + t-SNE scatter (positions = semantic similarity; seed-term consistency checkable); color distinguishes newly recommended vs existing words (expert critique: still hard to TRACK changes as inputs evolve).
- *Document analysis view:* ranked retrieval ordered by concept relevance; YELLOW HIGHLIGHTING of score-contributing words = transparency ("why is this document relevant?"); polarity legible from score sign.
- *Concept-score scatterplot:* X/Y = relevance to two user-selected concepts; modified scatterplot — binned dimensions, dots scaled to fill space; brush → filter; sliders → combined ranking.
- *Selection states:* New/Accepted/Rejected/Picked tabs; selected point ↔ comment text linked (orange highlight).
- Legend needs: cluster membership colors, highlight color meaning, state colors.

**Interaction & exploration mechanics:** concept-building loop: seeds → inspect clusters + t-SNE → add individually/whole clusters/mark irrelevant (rejects like 'katrina', 'storm', 'raging' to keep 'tidal flooding' general vs instance-specific) → iterate. Analysis loop with in-situ refinement (not separate modes — fluid switching). Validation triad to replicate for any lexicon tool: human study vs existing resources (precision/recall/size, time caps, within-subjects), algorithmic validation vs a crowdsourced gold ranking (Spearman vs seed count — report the k at which quality becomes acceptable), expert comparative review vs state of the art.

**Scale limits & anti-patterns:** false negatives undetectable; polysemy/context disambiguation unsolved; embedding-corpus mismatch changes recommendations materially; ground-truth rankings unreliable mid-range; document score = word-score mean ignores sentence structure/negation beyond the irrelevant set; KDE beats logistic regression above ~300 seeds but LogiReg cannot even use the irrelevant set — the irrelevant set is the model's reason to exist; flat (unclustered) recommendation lists overwhelm (Empath critique).

**Modern implementation stack:** replace static GloVe neighbors with `sentence-transformers` (mean-pooled or per-sentence) for both recommendation and KDE scoring; keep the three-set concept model and the closed-form KDE-Bayesian score — it stays transparent and steerable, unlike an LLM judge. When semantics beyond keywords matter, add an LLM pass (few-shot label + rationale) but retain highlighting/irrelevant-set mechanics for trust. Cluster recommendations with k-means or HDBSCAN; layout with `umap-learn` (t-SNE's strong neighborhood effects are what make similarity legible — keep that rationale); render with Plotly (brushing via `selection_spec`) or Streamlit/Panel for the analysis loop; `scripts/vis_data_prep.py embed-nn` produces nearest-neighbor substrates.

**Gotchas & validation:** sanity-check seeds for consistency in the t-SNE view before scoring; test concepts on hand-labeled examples; remember highlighting catches false positives but NOT false negatives; suggested extension from the source: show words INTERPOLATING between the two poles (AxisSketcher-style) to sanity-check bipolar concepts; evaluate embedding model versions WITH the tool (P2's suggestion).

---

## Pattern 3: Semantic Similarity Maps at Scale

**Visual idiom:** the distance-based map — Euclidean distance encodes dissimilarity, clusters emerge as spatial groupings, item importance drives size, cluster identity drives color; a relatively empty center separates unrelated fields. Four switchable view modes over the SAME coordinates: label view, density view (Gaussian KDE → RGB ramp, red=highest), cluster-density view (per-cluster KDE blended with background), scatter view (labels off). Zoom-dependent label disclosure keeps thousands of items readable.

**Evidence:** `vosviewer-bibliometric-distance-maps` — van Eck & Waltman 2010 (Scientometrics), DOI 10.1007/s11192-009-0146-3. Derivative idiom use: `conceptvector-interactive-lexicon-building-word-embedding` (2018, DOI 10.1109/TVCG.2017.2744478) — t-SNE neighborhood map as seed-consistency instrument; `semi-supervised-nmf-interactive-topic-modeling` (2013, DOI 10.1109/TVCG.2013.212) — cluster-shrunk t-SNE as refinement canvas.

**When to use / When NOT to use:**
- *Use when:* visualizing co-citation/co-word/co-occurrence or embedding-similarity structure of journals, authors, keywords, documents at scale (hundreds to tens of thousands of items); publication-quality, reproducible, interpretable maps with cluster overlays and density heatmaps; systematic-review landscape analysis; checking whether seed terms are consistent before concept scoring.
- *Avoid when:* you need explicit pairwise relations as edges (graph-based view — reference 06), temporal evolution of the field, quantitative distance reading (axes are unitless), or >2 dimensions; item counts below ~100 (simple scatter suffices).

**Data prerequisites:** a similarity/association matrix (source demo: 232 journals from 5 subject categories with ≥25 co-citations; large-scale demo: ~17.5M Web of Science citations → source-normalized → top 5,000 journals → co-citation matrix A·Aᵀ). Weights per item (occurrences/co-citations) are first-class — they drive size AND density intensity.

**NLP preprocessing pipeline:**
1. Build the co-occurrence matrix; source-normalize counts (weight each outgoing citation by 1/m) before aggregating — corrects field-level citation-practice differences.
2. Convert to similarity with ASSOCIATION STRENGTH s_ij = c_ij/(w_i·w_j) — observed/expected ratio under independence (preferred over cosine/Jaccard by the source).
3. Lay out with a weighted-stress objective: minimize Σ s_ij·‖x_i−x_j‖² subject to average pairwise distance = 1 (anti-collapse constraint); solve by majorization/SMACOF with multiple random restarts.
4. CANONICALIZE the solution (translate to origin → rotate via PCA maximizing horizontal variance → reflect by median sign) so the same matrix always yields the same orientation — reproducibility is a design feature.
5. Compute clustering (the viewer's own technique or external) for color overlay.
6. Render the four view modes; implement zoom-dependent label disclosure via a collision-avoidance algorithm (deeper zoom ⇒ more labels).

**Visual encoding specification:**
- *Spatial X/Y:* map coordinates from the layout optimization — proximity = high association strength; NO axis units (qualitative distances).
- *Color:* (a) categorical cluster hue per item; (b) density view — RGB KDE heatmap D(x) = Σ w_i·K(‖x−x_i‖/(d̄·h)) with Gaussian kernel, h=0.125 default, weights = item importance, d̄ = mean pairwise distance, computed on a grid and interpolated; (c) cluster-density — per-cluster densities mixed as density-weighted average of cluster colors, blended with black/white by total density.
- *Size:* label font size and circle radius ∝ item importance.
- *Links:* deliberately NONE — distance-based maps avoid edge clutter; relation strength is read from distance.
- Legend needs: cluster color key, density ramp, size meaning.

**Interaction & exploration mechanics:** density/scatter views give global structure (source example: circular arrangement of scientific fields); label view gives detail; zoom progressively reveals labels; search jumps to an item (zooming into the CS–economics interface exposes AI/ML, OR, statistics, transportation journals). Operators: four view tabs, zoom+scroll, search, external similarity/coordinate file import (any 2D distance-based technique: MDS from SAS/SPSS/R, VOS), save/export.

**Scale limits & anti-patterns:** constructs maps of several thousand items easily, displays >10,000; KDE on a grid with interpolation for speed; only 2D in the viewer; NO time dimension (temporal maps like HistCite explicitly out of scope — reference 03); distance-based maps have uneven item distribution (dense clusters + empty gaps help cluster detection but starve labels in sparse regions); density interpretation is RELATIVE, not quantitative.

**Modern implementation stack:** Python: build similarity with `sklearn.metrics.pairwise` (cosine on embeddings, or custom association strength), lay out with `umap-learn` (metric='cosine') or `sklearn.manifold.MDS` (VOS-style stress objective via `smacof`/`scale` packages); canonicalize with PCA rotation + sign reflection as in the source; cluster with `hdbscan`; render interactive maps with Plotly (zoom-dependent label disclosure via custom hover/label logic), Datashader for the KDE-density mode at 10k+ points, or Bokeh/holoviews. Keep VOSviewer itself when the domain is bibliometrics — it remains the reference implementation. UMAP is the modern default for readability; remember Pattern 1's honesty rule: projections show pockets, not the whole space.

**Gotchas & validation:** fix random seeds (UMAP/MDS restarts); state that distances are qualitative; verify cluster overlays against keyword content; use the map for LANDSCAPE orientation and hypothesis generation, not for precise similarity queries (compute those in vector space).

---

## Pattern 4: Soft-Membership Topic Workspace (Interactive Topic Refinement)

**Visual idiom:** a cluster-aware 2D document map (node-link or scatter) where POSITION encodes high-dimensional topic similarity and COLOR encodes hard cluster membership, paired with: editable keyword-weight views per topic, ranked keyword summaries, membership-strength "X-ray" grids, parallel coordinates of soft memberships, and a k×k change-tracer heatmap that shows exactly which documents moved after each edit. Two engine variants of one idiom — LDA-based (θ/β matrices) and NMF-based (W/H matrices) — with the same operator set: filter noise → refine keywords → sub-cluster/merge → audit movers.

**Evidence:** `ivisclustering-interactive-lda-document-clustering` — Lee et al. 2012 (Computer Graphics Forum, Pacific Graphics), DOI 10.1111/j.1467-8659.2012.03108.x (foundational: seven coordinated views over LDA's θ and β). `semi-supervised-nmf-interactive-topic-modeling` — Choo et al. 2013 (UTOPIAN, IEEE TVCG), DOI 10.1109/TVCG.2013.212 (derivative engine: replaces sampling-based LDA with semi-supervised NMF for deterministic, real-time interaction).

**When to use / When NOT to use:**
- *Use when:* organizing a medium-size document corpus into topics where cluster MEANINGS must be human-vetted (literature reviews, newsgroup triage, catalog cleanup); you need to iteratively purify clusters (noise filtering, sub-clustering, merging) and audit assignments with evidence; you want deterministic runs attributable to specific interventions (NMF) with sub-second feedback; interpretability matters as much as quality.
- *Avoid when:* you need the full generative/probabilistic semantics of LDA (per-word topic posteriors, Dirichlet priors); the corpus is huge/streaming (offline batch tool; no parallel NMF in source); precise quantitative topic-probability reading is required; the task is pure document reading rather than iterative refinement; you only need topic TREND evolution over time (reference 03 lineage fits better).

**Data prerequisites:** documents + bag-of-words term-document matrix (stemming + stopword removal; IDF weighting + column-wise L2 normalization for NMF). Demo scale: 454 InfoVis/VAST papers (titles+abstracts); 20-newsgroups subsets of 100 docs × 8 topics; UTOPIAN tested 110–2,211 docs up to 23,604 words. A topic count k must be chosen/experimented by the user.

**NLP preprocessing pipeline:**
1. Choose the ENGINE by interaction requirements: sampling-based LDA is inconsistent across runs, shows no empirical convergence (10–15% of documents change topic membership every iteration even after 20k iterations), and runs ~10 min vs NMF's 48 s; NMF is deterministic, early-converging (membership changes → ~0 by ~60 of 389 iterations), and non-negative (interpretable, unlike LSI/p-LSI negative weights). Keep the interaction layer algorithm-agnostic — it consumes only the two native matrices (θ document–topic + β topic–term for LDA; W term–topic + H topic–document for NMF).
2. HARD-view assignment: argmax over membership for coloring; SOFT view: full membership vector for parallel coordinates/uncertainty.
3. Noise marker: uniformly LOW membership across all topics = noise → filter via threshold slider.
4. Supervision as reference matrices (SS-NMF): penalties ‖(W−V)M_W‖² + ‖(H−G·D_H)M_H‖² added to ‖X−WH‖²; diagonal mask entries = 0 → no supervision, larger → stronger pull; interactions map to matrix construction: keyword refinement (edit w_l → v_l), topic merging (sum two topics' h_i over hard-clustered exemplars → g_i), topic splitting (initialize v_a=v_b=w_l, differentiate by keyword refinement), document-induced topic creation (g_i = zero vector with 1 in new slot for exemplars), keyword-induced creation (v_l = 1 at selected keywords). Offer BOTH template-based (edit current output) and from-scratch (zero vector) paths, and the keyword-vs-document duality.
5. Cluster-aware reduction: for document pairs in the same hard cluster, shrink input distance d_ij → α·d_ij (default α=0.4, user slider) BEFORE t-SNE to compact clusters and reduce overlap; draw neighborhood edges for pairs closer than a user threshold.
6. After every semantic edit, RE-RUN inference and show CONSEQUENCES: k×k Document Tracer transition counts, clickable down to moved documents; local edits ripple globally (source scenario: decreasing "disease"/"pain" weights in the religion cluster indirectly improved other topics).
7. Real-time rendering: multi-thread model computation vs visualization; warm-start t-SNE from its previous output to avoid view jumps; render intermediate iterations.

**Visual encoding specification:**
- *Spatial X/Y:* t-SNE/force-directed embedding — distance approximates topical relatedness; cluster-shrinkage makes same-topic groups compact.
- *Color:* cluster hue is the MASTER key, reused on document borders, parallel-coordinate polylines, document-view term highlights, summary-node borders, X-ray spectrum; X-ray grid LUMINANCE = membership strength (dark = strong); cluster-relatedness spectrum below the grid = proportional colored areas per other cluster.
- *Size:* cluster summary node size/count ∝ cluster size; k-slider gates highlighted terms.
- *Shape/glyph:* SPLIT-CIRCLE glyph during cluster transitions (left half old color, right half new) makes membership change explicit; circles = documents; color-bordered rectangles = cluster summaries.
- *Links:* invisible spring edges bind summary nodes to members (tunable spring-length = gatheredness); neighborhood edges reinforce intra-cluster cohesion; boundary documents with many cross-cluster edges flagged as mixed candidates.
- *Motion:* smooth animated transitions between iterations preserve the mental map.
- *Parallel coordinates:* X = topic index axes, Y = membership probability; multi-peak polylines = mixtures; uniformly low lines = noise; thick black line = hovered document.

**Interaction & exploration mechanics:** the explicit 5-step procedure: (1) automatic clustering with chosen k; (2) filter noisy documents (θ threshold in PC view); (3) cluster-level surgery (merge similar, sub-cluster mixed, delete uninteresting — DELETED DOCS ARE RETAINED for later discovery); (4) refine cluster MEANINGS via Term-Weight edits → re-inference → Document Tracer shows who moved → inspect movers in Document View (topic-colored term highlights, k-slider: start small, grow to see which color dominates ⇒ strong belonging); (5) data-level fine-tuning (review/move/remove boundary documents). Cluster Tree View = hierarchy as workspace (delete/merge/move by drag, re-cluster with new k, sub-cluster, user folders, naming). Operators: similarity-edge threshold, spring-length, lock toggles, hover X-ray, click/right-click routing, term-weight sliders and right-click edits, Tracer cell click.

**Scale limits & anti-patterns:** force-directed graph + full-text view degrade on very large corpora (edge thresholding helps; swap in GMM/NMF as the base model — the interaction layer only needs θ/β); initial clustering quality still matters (garbage-in shows up as mixed clusters needing surgery); k must be experimented with; keyword summaries are single terms (phrases left to future work); no streaming; usage scenarios only — no controlled user study at publication; English BoW preprocessing limits language portability.

**Modern implementation stack:** for DISCOVERY at modern scale: BERTopic (`sentence-transformers` + UMAP + HDBSCAN + Class-TF-IDF labeling) replaces LDA/NMF — but it is not natively interactive, so pair it with this pattern's refinement loop by re-fitting on edited seed/label sets. For INTERACTIVE refinement today: `sklearn.decomposition.NMF` (deterministic; wrap refine/merge/split as reference-matrix edits per the SS-NMF construction), `umap-learn` with pre-shrunk distance inputs (implement the α shrinkage on the distance matrix before calling UMAP with metric='precomputed'), Plotly/Bokeh for the node-link map with animated transitions, `pandas` + Plotly heatmap for the Document Tracer. Keep soft memberships (predict_proba-style outputs) — hard assignments hide exactly what analysts need to audit.

**Gotchas & validation:** verify consistency across runs AND empirical membership-change convergence, not just algorithmic objective; show consequences of every edit (tracer) or the loop breaks; retain deleted documents; watch for INDIRECT ripple effects of local edits (validate them, don't assume); name clusters as you go — the tree is a taxonomy workspace.

---

## Pattern 5: Pseudo-Label Triage Triptych (Human-in-the-Loop Label Audit)

**Visual idiom:** a diagnostic triptych for auditing machine-assigned labels: (1) a squash-plot OVERVIEW over two calibrated confidence axes (one per model/classifier — each instance drawn once per axis as a small square glyph, stacked in bins so density is visible but individuals remain selectable), each square COLORED BY AN INDEPENDENT SIGNAL (neighbor label distribution in feature space); (2) a per-instance EXPLAINER (diverging centered feature-importance bars, positive right/negative left + raw text with importance-highlighted spans); (3) a persistent sortable instance-state TABLE.

**Evidence:** `interactive-co-training-mislabel-inspection` — Han et al. 2016 (KDD IDEA'16 workshop; no DOI in source records). Demo: WebKB-Course, 788 web pages, 12 seeds (3 positive + 9 negative per Blum & Mitchell), 776 unlabeled; linear SVMs with Platt scaling; ~70 transferred instances per round; interactive approach overtook classical co-training error rate early (final ~0.035 vs ~0.055) with ~20 raw-text readings per session.

**When to use / When NOT to use:**
- *Use when:* building/auditing co-training or ANY bootstrapping/semi-supervised pseudo-labeling pipeline (email filtering, web-page classification, entity-role labeling); you need cheap, fast human triage of thousands of auto-labels with per-decision explanations; trust in the final classifier matters.
- *Avoid when:* labels are free to obtain (just label everything); models produce uncalibrated scores that can't be compared across models/rounds; classes are numerous without a binary decomposition (multiclass needs 1-vs-n extension); the feature space has no meaningful neighborhood structure (the color cue fails); per-instance text is so long that raw-data inspection dominates (aggregate views needed instead).

**Data prerequisites:** documents with TWO feature views (natural splits — image vs text description, header vs body — or a random feature split); a small seed set of human labels; two base classifiers producing COMPARABLE confidence scores. Demo scale: 788 documents, 70-instance review batches.

**NLP preprocessing pipeline:**
1. Split features into two views; train one linear classifier per view (source: Liblinear SVMs; SVM error ≤ Naive Bayes across 39 iterations in their benchmark).
2. CALIBRATE confidences (Platt scaling) so scores are comparable across classifiers and rounds — mandatory before display.
3. Each co-training round, transfer the most-confident instances (~70/round); compute per-instance neighbor label distribution via Euclidean distance in the classifiers' feature space (ratio of positive vs negative neighbor labels → linear color interpolation between class colors).
4. Feature importance = linear model weights (generalizes: NB class-conditional probabilities; LIME-style per-instance explanations for kernel methods).
5. Bin the confidence axis range; stack instances per bin (squash-plot) for the overview.
6. Human corrects mislabels via control panel → next round retrains; evaluate error-rate-per-iteration against the automatic baseline with COMPENSATING advantages (source gave the baseline 20 extra seeds) under a time budget, reporting user effort (raw readings) alongside accuracy.

**Visual encoding specification:**
- *Overview:* X = Classifier 1 confidence, Y = Classifier 2 confidence (two parallel axes; each instance = one small square glyph per axis); disagreement region = off-diagonal areas; decision-threshold reference lines (red) on both axes.
- *Color:* square color = neighbor label distribution (blue-ish = mostly positive neighbors, orange = mostly negative; linear interpolation) — deliberately ORTHOGONAL to axis positions so "labeled positive but surrounded by negative neighbors" pops pre-attentively. This neighbor-consistency cue is the core triage heuristic.
- *Identity stitching:* hover halo around the hovered square + spline connecting the same instance's two squares across the axes.
- *Explainer:* diverging centered bars (length ∝ feature weight, sorted by importance) + raw data with importance-highlighted spans.
- *Table:* id, title, label state (color-coded orange/blue/gray); sortable; current round's manual changes highlighted.

**Interaction & exploration mechanics:** after each round, scan the overview for color–position anomalies (positive label in negative-colored neighborhood, or lying in the disagreement band); hover → halo + spline + explainer sync; read ranked feature bars for decision evidence; ONLY IF DOUBT REMAINS read raw text with highlighted spans (fall-back); correct mislabels → next round. Observed behavior: users inspected only obviously suspicious instances and rarely needed full raw-text reading. Operators: click feature bar → raw text scrolls to that feature's first occurrence (repeated clicks cycle); SHIFT-click feature bar → highlights all instances containing that feature in overview + table (spreadsheet-style provenance query); sort table; load seeds; save selection; label-selection-as-relevant/irrelevant buttons.

**Scale limits & anti-patterns:** binary classification only; overview updates per round (not live); 70 instances/round is the designed review batch; experiments on one dataset with 2 users — limited validity; feature-importance availability depends on classifier type; neighbor computation assumes a meaningful feature-space metric.

**Modern implementation stack:** `sklearn.calibration.CalibratedClassifierCV` for Platt/isotonic calibration; `shap` or LIME for per-instance explanations when base models aren't linear; neighbor distributions via kNN in a UMAP-reduced or raw feature space (`sklearn.neighbors.NEARESTNeighbors`); render the dual-axis squash plot with Plotly (bin stacking via custom bars/rects; spline stitching via `go.Scatter` lines) or D3/Observable Plot; keep the persistent state table as a dataframe with a label-state column. For LLM-era pseudo-labeling: apply the SAME triad — calibrated confidence per model, neighbor-consistency color, explanation spans (LLM rationales) — the pattern is model-agnostic.

**Gotchas & validation:** never display uncalibrated scores (cross-model comparison becomes meaningless); the color cue must stay independent of position or the pre-attentive pop dies; give baselines compensating advantages when evaluating; report effort (raw readings/session) alongside accuracy.

---

## Pattern 6: Uncertainty-Aware Multi-Entity Retrieval Map

**Visual idiom:** "Uncertainty-aware search results as a living map" — a hierarchical density graph (stacked-tree/Bayesian-Rose-Tree hierarchy over representative nodes + KDE density mass, Voronoi cluster territories) where each node wears its statistical doubt as a LINE-BASED BOX-PLOT GLYPH bent around the node's upper boundary, and doubt itself flows along the graph as BUNDLED propagation paths when requested.

**Evidence:** `mutualranker-uncertainty-aware-microblog-retrieval` — Liu et al. 2016 (IEEE TVCG, InfoVis 2015), DOI 10.1109/TVCG.2015.2467554. Validated: top-n precision beats the matrix baseline on 5.1M shutdown and 1.4M Ebola tweets; five analyst edits measurably improved retrieval and auto-demoted an irrelevant #ebt cluster.

**When to use / When NOT to use:**
- *Use when:* curating social-media research samples (content-analysis coding, crisis/event studies, brand perception) where you must rank posts+users+hashtags TOGETHER, audit approximate rankings, and inject domain knowledge incrementally; any heterogeneous retrieval problem with mutual-reinforcement dimensions and expensive ground truth; building trust in ML rankings by exposing score doubt and its graph propagation.
- *Avoid when:* you need real-time/streaming retrieval (not supported); the audience is non-expert (glyph complexity — experts suggested a simplified binary indicator); the data has no natural multi-dimension structure (single-entity ranking doesn't need the mutual-reinforcement graph); exact global rankings are required (Monte Carlo approximates; important items converge fast, tail items may lag); privacy constraints forbid user-level graph analysis.

**Data prerequisites:** a query-collected corpus with multiple entity types (demo: 5,132,510 tweets → posts, users, hashtags) + typed relations: TFIDF-cosine similarity (posts — identified as the best microblog similarity measure), follower links (users), co-occurrence (hashtags), authorship + containment cross-edges. Prior-saliency vectors per dimension (content quality / social influence / popularity).

**NLP preprocessing pipeline:**
1. Build the MUTUAL REINFORCEMENT GRAPH: one graph per entity type + typed cross-edges; PageRank-style fixed point R = dMR + (1−d)W with block affinity matrices M_xy, balance weights α_xy, damping d=0.85, prior-saliency vectors W.
2. Solve by MONTE CARLO random walks (stop probability 1−d per step) with saliency folded INTO transition probabilities: m_ij = similarity(i,j)·w_j — fixes the classic "busy low-influence user" over-ranking error.
3. Uncertainty: score = weighted sum of Poisson variables → Poisson mixture; variance ∝ mean makes variance/std-dev misleading ("bigger score = more uncertain" is FALSE) → use VARIANCE-MEAN-RATIO u_j = v_j/r_j; cluster uncertainty u_c = Σ_j (r_j/r_c)·u_j (score-weighted, dominated by important items).
4. Propagation: u_j = Σ m*_ij·u_i (linear Markov chain); aggregate item flows to cluster level.
5. Incremental human edits: only prior-saliency changes (no edges added/removed) → RE-WEIGHT existing walks by P′/P instead of re-sampling: O(l) vs O(nl) — real-time feedback that ripples across ALL entity types.
6. Visual aggregation: cluster hierarchy → representative nodes per cluster, non-representative folded into KDE density map → force-directed cluster layout → Voronoi territories → boundary-repulsion placement → sweep-line word cloud for user context around a selected hashtag.

**Visual encoding specification:**
- *Spatial X/Y:* stacked tree = hierarchy drill; density graph = force-directed/Voronoi positions (cluster proximity = semantic proximity); flow map = propagation paths.
- *Color:* cluster hues repeated across tree, graph, and flows; KDE shading = non-representative node mass; edit feedback = dotted orange circle (previous score) + filled-circle boundary (new score).
- *Size:* node size = SUM of ranking scores of cluster items; word-cloud label sizes = user presence.
- *Glyph:* UNCERTAINTY GLYPH = line-based box plot bent around the node's upper boundary (min 0 → max 1.0 scale, extremes + quartiles). Participatory design lesson: a circular gauge variant was REJECTED because "more filled area" misreads as "focus here" — ink quantity attracts attention; validate glyph semantics with users AND a perception-aware designer.
- *Links/flows:* bundled propagation paths (angle/scale/position edge-compatibility bundling; spring-attraction force so distant paths still bundle).
- *Dimension priority by EDIT IMPACT and COUNT:* users/hashtags (high-impact, low-count) get node-link treatment; posts (low-impact, 10–100× more numerous) get list treatment in the info panel.

**Interaction & exploration mechanics:** browse hashtag overview → spot topic communities → notice high-uncertainty glyphs → drill in, sort items BY UNCERTAINTY → edit scores (1–10) with before/after glyphs → click PROPAGATION to see who else is suspect (#nationalparks receiving uncertainty from three clusters = real relevance; system auto-raises partisan leaders and auto-lowers #ebt) → switch hashtag↔user graphs with smooth transition + word-cloud context → verify edits across dimensions. Operators: hierarchy drill, edge/glyph filters, sort-by-uncertainty, score editing, propagation toggle, dimension switching, context overlay, info-panel tabs (Tweet/Hashtag/User).

**Scale limits & anti-patterns:** sequential Monte Carlo (parallel = future work); batch retrieval only; glyph too complex for novices; score scale is analyst-assigned; case study = 2 experts, 2h, no controlled study; TFIDF-cosine assumes English-ish text; hashtag graph depends on query-driven collection.

**Modern implementation stack:** `networkx` for the mutual-reinforcement graph (typed edges via MultiDiGraph); random walks via `networkx` personalization or manual sampling (modern alternative: bootstrap resampling of the score distribution for the variance-mean-ratio); `plotly` or `pyvis` for the graph with custom glyph annotations (the bent box-plot glyph is a custom SVG/canvas layer — D3/Observable Plot is the natural home); KDE density via `datashader` or `sklearn.kernel_density`; bundling via D3 edge-bundling algorithms or `osmnx`-style simplification. For dense-vector-era retrieval, keep the SAME uncertainty math (variance-mean-ratio over sampler/bootstrap distributions) even when similarity comes from embeddings.

**Gotchas & validation:** never encode uncertainty as variance or std-dev alone; prioritize elements by edit impact, not raw count; show before/after on every edit; verify ripple effects by switching dimensions; evaluate with top-n precision when recall is unlabelable (expert labelers + consensus).

---

## Pattern 7: Taxonomy-Driven Collection Explorer (Expert-Metadata Exploration)

**Visual idiom:** coordinated views over MANUALLY curated metadata when automated text mining is impossible or the collection is too unknown to query: a familiar flat KEYWORD CLOUD (casual entry point) and a RADIAL motif HIERARCHY (expert depth; circular layout deliberately implies NO motif superiority — node distance from center = generality, branch size ∝ item counts), linked by hover-lines instead of permanent labels; plus a symbol/mystery-attribute cluster view, an artifact-image list (collection covers as row backgrounds), and a timeline-as-slider — all driven by one filter set.

**Evidence:** `speculative-wanderverse-literary-collection-explorer` — Hinrichs, Forlini & Moynihan 2016 (IEEE TVCG, PacificVis), DOI 10.1109/TVCG.2015.2467452. "W@nderverse" over the Gibson Anthologies: 72 earliest anthologies, 1,513 items manually read by scholar-student teams; evaluated at two open houses (~50 visitors: 74% learned something, 96% understood, 92% found it easy) and a 1.5-year autobiographical design inside the scholars' own archival workflow.

**When to use / When NOT to use:**
- *Use when:* exploring an untapped or under-described cultural/literary collection whose value is unknown until browsed (OCR-noisy material-bound sources); you need one tool spanning public outreach and expert inquiry; metadata is expert-curated against an established domain taxonomy (source: Bleiler's early-SF motif taxonomy — nine major motifs) so findings compare against canonical classifications; the collection has material/visual identity worth showcasing; you want visualization to SHAPE research questions iteratively.
- *Avoid when:* the corpus is too large for manual metadata (automated NLP + sampling needed — source chose a 72-anthology subset for this reason); the audience is a single expert community with deep analytic tasks; rigorous quantitative claims are the goal (exploratory lens only); OCR-quality digitization already exists and text mining would be cheaper; you need a finished publication "result" rather than a living research process.

**Data prerequisites:** a relational metadata schema designed AROUND an established domain taxonomy (title, author, author gender, publication/reprint year, source magazine, curator symbol, containing anthology, literary form, abstract, keywords); manual extraction effort scales with corpus size (1,513 items read by teams — the explicit trade-off vs 40,000 total items). No embeddings/topics required.

**NLP preprocessing pipeline:**
1. Prefer MANUAL EXPERT metadata extraction over noisy automated pipelines when the corpus is small enough and material-bound; design the schema around an authoritative domain taxonomy for comparability.
2. Store in a relational database; every view queries the SAME filter set (keyword multi-select with intersection, symbol, timeline slider, gender, free-form autocomplete over keywords/authors/anthologies/magazines).
3. Radial tree layout (d3 radial tree): node distance from center = generality; edge weight = number of items under the node; keyword cloud = flat frequency view of the same keywords (hierarchy sacrificed for familiarity).
4. Selection semantics that PREVENT DEAD ENDS: gray out AND disable non-intersecting options; every view updates immediately against active filters.

**Visual encoding specification:**
- *Spatial:* radial tree — angle = branch, radius = depth, branch size ∝ item counts (topical trends emerge from content, not imposed order); timeline — X = year, one rectangle per item; item list grouped by anthology.
- *Color:* selected keyword branch orange; intersecting branches blue; non-intersecting grayed AND unselectable; hover linking line cloud↔hierarchy (replaces permanent labels, kills clutter).
- *Size:* radial edge weight ∝ item count; selected node enlarged; symbol cluster circles ∝ frequencies; BLANK circle = item with no symbol (deliberate or accidental inclusion — respects the data).
- *Shape/identity:* stylized replicas of the curator's handwritten symbols per item (the central research mystery — encoding an open mystery as a data view: counts of 1–2 dots ≫ 3–4 dots substantiated the quality-rating hypothesis); ANTHOLOGY COVER IMAGES as list-row backgrounds — material identity embedded in the data representation, click-to-expand full-screen.
- Legend needs: branch selection states, symbol meanings (or explicit "unknown" handling).

**Interaction & exploration mechanics:** casual path: land on keyword cloud → recognize intriguing keywords ("glassed over cities", "living brains in jars") → filter → browse item list with covers → open abstract/scan. Scholar path: confirm hypotheses (SF-formative peak 1880s–90s; dot-symbol rating hypothesis), refine open questions into parameterized ones (motif + late-19th-century zoom + female-author frequency), discover NEW lenses (periodicals' role in shaping 19th-century SF — unthought-of before the coordinated views), shuttle quantitatively↔qualitatively. Position visualization as PROCESS, not result: iterate prototypes alongside data extraction (they co-evolved), keep a shared research log.

**Scale limits & anti-patterns:** manual metadata extraction does not scale (subset strategy required); taxonomy keywords sometimes don't fit items (free-form/crowdsourced keywords planned as fallback); the hybrid tool cannot replace specialized deep-analysis instruments; evaluation mixes anecdote (open house) with insider logs — no controlled study; digitized coverage partial (52/72 anthologies); material/visual qualities only "scratched the surface" (covers as backgrounds) — the authors call for texture/typography-aware representations.

**Modern implementation stack:** for corpora too large for pure manual work, use a HYBRID: LLM-assisted metadata extraction (structured output schema mirroring the domain taxonomy) with human spot-audit on a sample — the source's manual-first principle survives as "human-vetted metadata", the extraction just gets cheaper. Build the dual cloud+radial-hierarchy view with D3 (radialTree layout) or Observable Plot; filter-driven coordinated views in Panel/Streamlit/Dash; store metadata in SQLite/Postgres; artifact imagery via image URLs in the list view. For learned-structure alternatives at scale, the same explorer skeleton accepts embedding clusters or topic labels (Pattern 4 output) in place of the expert taxonomy.

**Gotchas & validation:** design the metadata schema BEFORE extraction; keep an explicit "unknown/none" state for every attribute (blank symbols); disable impossible filter combinations; evaluate with BOTH audiences (public usability + expert autobiographical logs) when the tool serves a continuum; treat discovered lenses as research output, not decoration.

---

## Cross-references

- **references/01-corpus-profiles-and-lexical-eda.md** — corpus validation and OOV analysis BEFORE embedding work (Pattern 1 step 4: diff corpus vocabulary against the embedding dictionary); lexicon polarity as the cheap precursor to Pattern 2's concept scoring.
- **references/03-temporal-evolution-and-event-streams.md** — when semantic structure must be tracked over time: topic-strength temporal views (Pattern 2), topic evolution, concept-strength timelines.
- **references/04-document-profiles-and-close-reading.md** — drilling from cluster membership back to individual document reading (Document View / X-ray evidence).
- **references/05-sentiment-opinion-and-stance.md** — sentiment as a concept score; bipolar concept semantics (positive↔negative) connect to aspect-based sentiment.
- **references/06-networks-entities-and-conversation.md** — when Pattern 3's edge-free distance maps must show explicit pairwise relations, or Pattern 6's mutual-reinforcement graphs need full network construction/format guidance.
- **references/07-comparison-and-alignment.md** — two-concept score scatterplots (Pattern 2) generalize to cross-corpus/category comparison idioms (ScatterText, data portraits).