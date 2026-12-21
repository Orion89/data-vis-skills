# 05 — Sentiment, Opinion & Stance

This module covers the visualization of AFFECTION AND ATTITUDE in text: geographic sentiment overviews (marker maps, tile maps, choropleths with volume co-encoding), lexicon-based valence scoring with word-shift explanation (the hedonometer lineage), entity-mention × sentiment triage posters, aspect-based opinion mining suites (extraction → mapping → matrix/cluster/correlation views), streaming feature-sentiment with explicit uncertainty and temporal pattern detection, sentiment-aware search interfaces, unit-card browsers for many entities, stance fingerprints for long documents, and humanistic metaphor displays for casual audiences. **Open this file when:** your data has opinions (reviews, social media, news, surveys, transcripts) and you need polarity/stance/aspect visualization; you must compare sentiment methods or validate a text-derived sentiment metric; you monitor feedback streams for emerging negative issues; or you must present sentiment to non-technical audiences. Sentiment SCORING methods (which model, which lexicon) are upstream — this file is about the VISUAL layer and its trust mechanics. For time-series foundations see reference 03; for aspect extraction against a counterbalance corpus see Pattern 4's TFICF.

## Pattern index

| # | Pattern | Visual idiom | Best for | Evidence |
|---|---------|--------------|----------|----------|
| 1 | Aggregate Sentiment Geography | Emoji-marker maps, dual-encoded tile maps, choropleths + method-comparison lines | Where is the public happy/perceiving what; event sentiment mapping | `geo-sentiment-smiley-map-place-reviews` (2014), `royal-birth-2013-dual-approach-sentiment-framework` (2013) |
| 2 | Hedonometer Scoring + Word-Shift Explanation | Valence choropleths/point maps + word-shift bars + clustergrams + correlation panels | Population-scale well-being proxies from word use; explaining regional variation | `geography-of-happiness-hedonometer-word-shift` (2013) |
| 3 | Entity-Mention & Sentiment Triage Poster | Frequency bars + diverging co-mention matrix + year-grouped sentiment bars + proxy-correlation line | Rapid triage of a moderate email/document corpus by salient entities | `email-country-mention-correlation-sentiment` (2016) |
| 4 | Aspect-Based Opinion Mining Suite | Summary matrix (valence × volume) + cluster-profile thumbnails + circular correlation map | Review corpora: what is praised/complained about, by whom, vs scores | `visual-opinion-analysis-customer-feedback-attribute-mining` (2009) |
| 5 | Feature-Sentiment Streams with Certainty & Density | Sequential sentiment tracks + self-normalized density curves + pixel-map calendars + pattern overlays | Streaming feedback: when are negative comments about feature X accumulating | `feature-based-visual-sentiment-streams-time-density-patterns` (2012) |
| 6 | Sentiment-Aware News Search | Emoji tone spectrum on a SERP: filters, distribution bar, badges, colored chips | Perspective-diversity search; fake-news candidate flagging | `newstone-sentiment-ranked-news-search` (2018) |
| 7 | Unit-Representation Sentiment Browser | Ranked entity cards + evidence panels + drag-to-Time-Plot | Many entities (stocks, brands), business users fluent in web search | `unit-representation-sentiment-blog-browser` (2010) |
| 8 | Stance Fingerprint Lanes | Per-category scatterplot lanes over document position + non-intrusive text glyphs | Stance/rhetoric inside one long document; genre fingerprints | `dosvis-document-stance-distant-close-reading` (2018) |
| 9 | Humanistic Sentiment Metaphors | Growing trees, woven tapestry grids, sentiment wheels | Brand-facing/public casual sentiment displays; trust & transparency | `sentiment-metaphors-casual-banking` (2012) |

---

## Pattern 1: Aggregate Sentiment Geography

**Visual idiom:** Sentiment painted onto geography at two scales: place-level aggregates as map markers or tiles, and administrative regions as choropleths — always with VOLUME as a separate channel (marker size / tile size) so tiny-but-extreme regions never masquerade as signal. Two refinements from the evidence: redundant emoji-glyph markers for instant non-technical decoding, and dual-encoding tile maps where tile SIZE = tweet volume and COLOR = normalized sentiment.

**Evidence:** `geo-sentiment-smiley-map-place-reviews` — Cresci, D'Errico, Gazzè, Lo Duca, Marchetti & Tesconi 2014, "Tour-pedia: A Web Application for Sentiment Visualization in Tourism Domain" (LREC 2014 workshop; no DOI). 550,000+ places, 4 categories, 7 cities + Tuscany; per-review 0–100 rates from an OpeNER pipeline aggregated per place. `royal-birth-2013-dual-approach-sentiment-framework` — Nguyen, Varghese & Barker 2013, "The Royal Birth of 2013: Analysing and Visualising Public Sentiment in the UK Using Twitter" (IEEE BigData 2013), DOI 10.1109/BigData.2013.6691669. ~1M geotagged tweets over 3 days (~5 GB); dictionary (SentiStrength word counts) vs ML (Naive Bayes on unigrams, distant supervision, >70% accuracy) run in parallel; Wales' steady PSS rise during the birth window inferred as genuine positivity; inter-method correlation >80% for England but divergent for Wales/Scotland/N. Ireland.

**When to use / When NOT to use:**
- *Use when:* consumer-facing "at-a-glance" geographic sentiment over many small geo-located entities (tourism, retail, services); multi-source aggregation is a selling point; rapid post-hoc or near-real-time mapping of an unfolding event across administrative geographies; audiences need instant, non-technical decoding; you must justify or compare two sentiment methods on the same data.
- *Avoid when:* precise sentiment distributions or per-review evidence matter (use histograms/text views); entities lack geolocation; you need temporal trend analysis as the primary axis (use Pattern 5 or reference 03); marker density exceeds readable thresholds without clustering; true real-time sub-second visualization (ML paths are slow); the geography is not administrative (tile maps assume polygon→tile mapping); you need semantic/contextual sentiment (both Nguyen methods are bag-of-words era: no negation/sarcasm).

**Data prerequisites:** geo-located text items (reviews with place entities; lat/long-tagged tweets — a sparse subset of traffic) mapped to administrative units via a spatial database (source: GADM shapefiles); a per-item sentiment score (0–100 rate or polarity class); aggregation function from items to places/regions. Input granularity: review/tweet → place → city/region.

**NLP preprocessing pipeline:**
1. Score each item: source pipelines ran language ID → tokenizer → POS → per-term polarity tagger → opinion detector (OpeNER), or SentiStrength lookup / Naive Bayes unigram classifier (Nguyen). Any modern sentiment scorer plugs in here.
2. Aggregate per geographic unit into ONE score + a COUNT. Nguyen's volume-invariant score contract: PSS = count(positive)/count(negative) at unit × time-frame, then min-max normalize to NPSS ∈ [0,1] — ratios are robust to stream-size changes and normalize to a fixed comparison range.
3. Define discrete sentiment bands for marker displays (majority positive → green, negative → red, intermediate → intermediate hues, zero reviews → white).
4. KEEP SUB-UNIT aggregates (counties under countries): aggregation hides exactly the variation analysts care about (worked example: a country PSS of 2.4 masks a happy county at 5.0 vs a sad county at 0.66).
5. When two methods exist, compute their inter-method correlation RATIO per region — it rises with data volume (England >80%) and serves as a cheap built-in reliability gauge: high agreement + high volume = trust; divergence = investigate.
6. Run aggregation offline/batch when entity opinion drifts slowly (Cresci); add on-the-fly processing only when freshness matters.

**Visual encoding specification:**
- *Spatial X/Y:* real-world geography (map projection) for marker maps and choropleths; tile maps position units as grid tiles by rough geography.
- *Color:* aggregated polarity — emoji mood + hue for bands (green positive → red negative, white = no reviews); choropleth gradient per NPSS; tile color red (lowest) → green (highest); line color = method identity (blue dictionary / red ML), constant across subplots.
- *Size:* emoji glyph size ∝ review count (count = confidence proxy); TILE SIZE = number of tweets from that unit — volume and value are separate channels.
- *Shape/glyph:* smiley/emoji markers reinforce the color channel redundantly for instant decoding; uniform square tiles (position carries geography).
- *Links/containment:* info windows floating over the map (no layout shifts) with name, address, website links, review count, numeric polarity (0–100), links to individual reviews, photo.
- Legend needs: band legend for emoji/color; explicit note that size = volume, color = sentiment.

**Interaction & exploration mechanics:** macro: whole-city emoji map or three-day choropleth snapshots give the area-level gestalt; micro: click marker/tile → info window or sub-unit decomposition (England into Greater London boroughs); embedded search bar; category browsing; pan/zoom. Temporal layer: hour-by-hour line small-multiples per country with EVENT MARKERS annotated on the time axis (announcement 07:37, birth 16:24 BST) to find window-localized trends instead of whole-period averages. Method toggle rendered as OVERLAY (both always visible) rather than switch — direct comparison. Ranking flips across days (England #1 → #3) are reported as open questions, not conclusions; volume spikes can masquerade as sentiment shifts, so always read sentiment against the volume channel.

**Scale limits & anti-patterns:** 550k+ places require pre-aggregation; emoji markers occlude in dense areas at high zoom (no clustering described in the source); sentiment bands are coarse (no per-review distribution view); ML path too slow for real-time (offline/post-hoc only); ~5 GB/2 days stresses traditional DBMSs (authors call for Hadoop-style processing); no uncertainty bands on line graphs (point estimates); geo-mapping needs lat/long-tagged items (sparse); English-only lexicons in both sources.

**Modern implementation stack:** Python: transformer sentence-level sentiment (e.g., a fine-tuned transformer or VADER for short posts) instead of OpeNER/SentiStrength; GeoPandas for GADM-style polygon joins; tile grids via `h3` or `etile`. JS: Mapbox GL / Leaflet / kepler.gl for marker + choropleth layers; D3 for tile-grid cartograms with size=color-independent dual encoding; small-multiples event timelines with Plotly or Observable Plot. Keep the source's two invariants regardless of engine: volume always encoded separately from valence, and both sentiment methods overlaid (never averaged — divergence needs investigation, not blending).

**Gotchas & validation:** validate band thresholds per dataset (a generally-positive corpus needs recomputed neutral points); scrub naming artifacts before place-level scoring (see Pattern 2's bias rules); check marker occlusion at default zoom and add clustering when density demands; treat low-volume regions' extremes as hypotheses; report the scrub's and method's sensitivity numerically (the sources' honesty patterns).

---

## Pattern 2: Hedonometer Scoring + Word-Shift Explanation

**Visual idiom:** Places as word-use portraits. A crowdsourced word-valence lexicon scores any text as the frequency-weighted mean happiness; the score landscape is shown as choropleths/point maps, but the EXPLANATION layer is the signature: WORD SHIFT GRAPHS rank the words responsible for each place's deviation from a reference average, clustergrams group places by word-use fingerprint, and correlation panels attribute usage to survey covariates — every statistic panel embeds r and p inline ("statistics-as-visual-language").

**Evidence:** `geography-of-happiness-hedonometer-word-shift` — Mitchell, Frank, Harris, Dodds & Danforth 2013, "The Geography of Happiness: Connecting Twitter Sentiment and Expression, Demographics, and Objective Characteristics of Place" (PLOS ONE 8(5):e64417), DOI 10.1371/journal.pone.0064417. 10M+ geotagged 2011 tweets, 80M+ words, 373 TIGER urban areas; LabMT lexicon (~10,000 words rated 1=sad..9=happy via Mechanical Turk; neutral 4≤h≤6 dropped; state names and "HI" stripped). Findings: Hawaii 6.16 happiest / Louisiana 5.88 saddest (all within 0.15 of the US mean 6.01); Cleveland↔Detroit word-use r=0.995; profanity dominates Louisiana's deviation; 'café'↔bachelor's r=0.481; obesity↔happiness r=−0.339; gun violence r=−0.664.

**When to use / When NOT to use:**
- *Use when:* estimating real-time population-level sentiment/well-being proxies for places; explaining regional variation via word-use fingerprints; correlating language with health/economic surveys (any regional covariate plugs in); building "kindred place" taxonomies; quick convergent validation of a text metric against independent survey indices.
- *Avoid when:* per-document or small-text sentiment accuracy is needed (aggregation-only method); context-sensitive semantics matter (irony, negation, code-switching); the population's social-media usage is unknown/uneven (representativeness unquantified — Twitter ≠ population: 15% adult usage, 18–29 and minorities over-represented); causal claims are required; non-English or low-resource languages (no equivalent crowdsourced lexicon); fine-grained temporal prediction (untested).

**Data prerequisites:** large volume of geotagged text per place (the method's reliability comes from aggregation volume, not per-word accuracy — the "temperature analogy": individual particles noisy, large averages durable); a word-valence resource (crowdsourced ratings, or any lexicon with per-word valence); place boundaries (TIGER/GADM-style); optional survey covariates (census ACS categories; Gallup MSA obesity).

**NLP preprocessing pipeline:**
1. Build/choose a word-valence lexicon: top-frequent words from diverse corpora (LabMT: union of 5,000-most-frequent from Google Books, song lyrics, NYT, Twitter) with pairwise human ratings 1–9; DROP mid-range neutral words (4≤h≤6) to balance sensitivity/robustness.
2. Score each text: h_avg(T) = Σ h(w_i)·p_i (frequency-normalized word scores). NO context/meaning modeling — a deliberate, stated design choice (cheap, impartial, no a-priori decisions about which words are emotional).
3. SCRUB naming artifacts before place-level scoring: own place names, postal codes, self-references (state names, "HI"), and REPORT the scrub's impact (removing 'HI' changed Hawaii's score by 0.2% — lexical bias is the main validity threat).
4. Aggregate to place-level word-frequency vectors; compute per-place happiness.
5. Explanation computations: word shift graphs rank words by contribution to a place's deviation from the reference mean; cross-correlate word-frequency vectors (all city pairs r>0.8 — a correlation FLOOR to report); agglomerative average-linkage clustering on the correlation matrix; census attributes filtered by coverage (≥75%) and grouped by complete-link hierarchical clustering (outcome-independent); Spearman r between per-city normalized word frequency and each attribute.

**Visual encoding specification:**
- *Choropleth:* geographic polygons shaded by place/state score; tight color scale mandatory — state variation is tiny (±0.15) and a wide scale misleads.
- *Point maps:* one point per tweet colored by LOCAL happiness (blue sad ↔ red happy diverging); minimum-support rule: ≥200 LabMT words within 500m or the point stays BLACK — an explicit "insufficient data" treatment.
- *Word-shift graph:* words ordered by contribution to the score difference — the auditable decomposition of "Louisiana is saddest" into "profanity frequency".
- *Clustergram:* red = correlated / blue = dissimilar word-use; dendrogram brackets enclose city clusters; report the most/least typical members (Indianapolis most typical, Minneapolis most unique) so groupings are interpretable.
- *Attribute-correlation panels:* X = correlation strength, Y = attribute, grouped into columns by clustering; significant clusters pop out without p-hacking per attribute; scatter-matrix points colored by p-value (insignificant >0.01 in red); r and p printed inline in every cell.
- *Word tables:* top-N word↔attribute correlations in both directions (positives stronger than negatives — note the asymmetry).
- Legend needs: valence scale; black-point rule stated; inline r/p removes most legend burden.

**Interaction & exploration mechanics:** analytic narrative chain: national/state choropleth (coarse landscape) → clustergram (word-use kinships; Southern block; D.C./Alaska/Hawaii outliers) → per-city tweet maps (within-city spatial texture) → word-shift graphs (responsible words) → census correlation panels (socioeconomic clusters explain) → word-level tables ('mcdonalds/wings/ham/eat/hungry'↔obesity; long employment/abstract words↔education, short family words↔low education) → kindred-city dendrogram regroups by WORD USE alone (Austin/Tampa defy the north-south split). Validation patterns: scatter-plot matrix against five independent wellbeing indices (convergent validity); robustness checks (scrub sensitivity, frequency perturbation); findings with transferable shape (happiness↔wealth aligns with the Easterlin paradox's first half; coffee/restaurant-dining words negatively correlate with obesity as wealth proxy).

**Scale limits & anti-patterns:** geotagged items are a small, demographically skewed subset; lexicon is English-only and context-free; the correlation-floor effect (all r>0.8) compresses fingerprint distances — report it; MSA vs TIGER boundary mismatch limits comparability; single-year data (temporal dynamics deferred); predictive validity untested; tiny state-level variation demands tight color scales.

**Modern implementation stack:** Python: `vaderSentiment`/transformer valence models as drop-in scorers (keep the frequency-weighted-mean aggregation and the neutral-band drop); the word-shift computation is a subtraction of reference-normalized word frequencies — implement directly with pandas; clustering via `scipy.cluster.hierarchy` + `sklearn.manifold.MDS`; validation scatter matrix with inline stats via seaborn or Plotly. JS: Observable Plot for shift bars and correlation panels; deck.gl/kepler.gl for the point maps with the black-point rule as a data filter. The pattern's durable assets are engine-independent: crowdsourced/transparent valence resource, bias scrubbing WITH reported sensitivity, minimum-support point rule, word-shift decomposition, inline statistics, and convergent validation against independent surveys.

**Gotchas & validation:** never present place-level scores without the scrub disclosure and the aggregation-volume caveat; validate any text-derived measure against independent indices before claiming it measures anything; remember the correlation floor when reading clustergrams as "distance"; treat word↔attribute correlations as associations, not causes.

---

## Pattern 3: Entity-Mention & Sentiment Triage Poster

**Visual idiom:** A four-panel visual-analytics question chain on one poster: "WHO is talked about" (frequency bars, max highlighted) → "WHO is talked about TOGETHER" (lower-triangle co-mention correlation heatmap, diverging scale) → "HOW do they feel about it, per year" (year-grouped sentiment bars) → "can we PREDICT missing content" (yearly proxy-feature correlation line). Each view answers exactly one question.

**Evidence:** `email-country-mention-correlation-sentiment` — Dehiya & Mueller 2016, "Analyzing Hillary Clinton's Emails" (PacificVIZ-style poster, Stony Brook/SUNY Korea; no DOI). 7,945 redacted State Department emails (Kaggle-cleaned, Aug 2015): Iran 119 / Iraq 118 / Afghanistan 103 / China 97 / Pakistan 89 mentions; co-mention correlations ≈ −0.2..+0.6 over the top ~30 countries; Korea–Japan and Afghanistan–Iraq strongly positive; Honduras/Qatar/Cuba negatively correlated with almost everything (= discussed in isolation); sentiment↔length correlation turning point 2010→2011 (2009: 0.011, 2010: −0.367, 2011: 0.841, 2012: 0.949) justifying redaction-content prediction from surviving signals.

**When to use / When NOT to use:**
- *Use when:* moderate email/document corpus with heavy redaction or missing fields needing quick geopolitical/thematic triage (frequency + co-occurrence + sentiment-over-time + a predictable proxy feature); stakeholder posters where each view answers one question; sentiment spikes need anchoring to external world events for narrative validation (2009 India defense pact ↔ positive; 2010 Israel-policy condemnation ↔ negative).
- *Avoid when:* deep semantic understanding (irony, negation, stance) beyond lexicon counts is needed; entity lists are large (matrix clutter without axis reordering — no sorting/clustering of axes was described); the corpus is streaming (no incremental design); precise causal claims about missing content are required (correlation≠causation; the length–sentiment correlation emerged only in 2011–2012 and may be a release artifact).

**Data prerequisites:** documents with sender/receiver/timestamp metadata; a salient entity type extractable by name (here: country names) with a per-email mention database; a polarity lexicon for net-sentiment scoring; email-specific noise handling (strip HTML tags/attachments, tolerate short informal text, acronyms, spelling noise; class distributions drift over time). Input granularity: email → entity mentions → per-entity-per-year aggregates.

**NLP preprocessing pipeline:**
1. Extract entity mentions (country-name database match over email text); build per-unique-email mention records.
2. View 1 data: mention-frequency counts per entity.
3. View 2 data: pairwise co-mention correlations over the top-N entities (values ≈ −0.2..+0.6); interpret isolated-vs-coupled entities (near-universal negative correlation = discussed alone).
4. View 3 data: lexicon sentiment per email = (# positive terms − # negative terms) RESTRICTED TO CONTENT REFERING TO A GIVEN ENTITY; aggregate net sentiment per entity per year (range ≈ −400..+400).
5. View 4 data: per-year correlation between the cheap surviving feature (email length) and sentiment (Pearson-style); plot the yearly series to find structural turning points.
6. Anchor spikes to external events for narrative validation.

**Visual encoding specification:**
- *View 1 bars:* x = categorical entity (alphabetical/frequency order), y = frequency; single highlight color (yellow) for the max.
- *View 2 heatmap:* same entity list on both axes; LOWER-TRIANGLE layout to avoid duplicated pairs; x labels rotated 45°; diverging scale — red/hatched = negative, cyan = near-zero, blue (darker = stronger) = positive; hatching distinguishes the negative region.
- *View 3 grouped bars:* per entity, side-by-side bars per year; year-coded colors (orange 2009, yellow 2010, green 2011, brown 2012); value labels printed on top for exact reading; sparse years visible as gaps.
- *View 4 line:* x = year, y = correlation coefficient; the 2010→2011 turning point is the story.
- Legend needs: diverging-scale anchor (−1/0/+1 or observed range); year color key.

**Interaction & exploration mechanics:** static poster-style overview (no live interaction described): scan for max/min bars, extreme heatmap cells; CROSS-VIEW REASONING is the analytic move — heatmap + length-correlation together suggest a redacted email's country topic and sentiment; year filtering implicit via per-year color groups.

**Scale limits & anti-patterns:** lexicon sentiment is crude for diplomatic nuance; sparse years (2011–2012) undermine per-year statistics; the ~30-entity matrix renders exhaustively but larger entity sets need axis reordering (unaddressed); poster format means no interactive refinement; redaction-prediction is correlational, not causal.

**Modern implementation stack:** Python: spaCy NER (or a country lexicon via `countryinfo`/`pillow`) for mention extraction; VADER or transformer sentence sentiment restricted to entity-referring sentences (coreference resolution needed to scope "it" — a modern upgrade the 2016 lexicon approach lacked); `scipy.cluster.hierarchy` for future axis ordering; seaborn/Plotly heatmaps with lower-triangle masks and diverging scales; grouped bars via Plotly or Altair (facet by entity). The four-panel question chain is the reusable asset — rebuild each panel with modern scorers but keep one-question-per-view discipline and printed value labels.

**Gotchas & validation:** state the lexicon's crudeness when conclusions carry diplomatic weight; check per-year sample sizes before reading drift (sparse years are artifacts); treat isolated-entity findings (negative correlations with everything) as "discussed alone", not "disliked"; validate event anchors against the actual world calendar.

---

## Pattern 4: Aspect-Based Opinion Mining Suite

**Visual idiom:** Three complementary lenses on one feature-vector table (documents × aspects, +1/−1/0 per aspect): (1) SUMMARY MATRIX — rows = products/sub-types, columns = aspects, COLOR = positive-comment percentage (quantile-shaded blue/red), INNER-RECTANGLE SIZE = share of customers commenting on that aspect (attention channel independent of valence); (2) CLUSTER THUMBNAILS — customer segments positioned by an opinion-specific distance, each drawn as a mini per-aspect pos/neg bar profile over Voronoi cells; (3) CIRCULAR CORRELATION MAP — aspect semicircle, document IDs, central score axis, polylines whose color = opinion, width = stacked count, enabling drill-through to raw reviews.

**Evidence:** `visual-opinion-analysis-customer-feedback-attribute-mining` — Oelke, Hao, Rohrdantz, Keim, Dayal, Haug & Janetzko 2009, "Visual Opinion Analysis of Customer Feedback Data" (IEEE VAST 2009), DOI 10.1109/VAST.2009.5333919. Amazon printer reviews (1,876 analyzed) + notebook-store feedback with user scores; accuracy 0.72 → 0.83 after manual lexicon repair; 5-expert blind attribute study: TFICF terms 31/40 useful vs 21/40 for top-frequency (9 vs 4 unanimous). Case findings: "software" on printer 1 = large rectangle + dark red (severity via size×color jointly); score=1 drill shows service/time/order as thick RED lines — a hot topic in low scores, not a universal defect (high scorers also praise service).

**When to use / When NOT to use:**
- *Use when:* analyzing review corpora for aspect-level strengths/weaknesses across multiple products or sub-products; segmenting customers by opinion profile; correlating aspects with quantitative scores (CSAT, stars) to explain low ratings; you have (or can construct) a counterbalance corpus for clean attribute extraction; analysts must drill from aggregate patterns to raw quotes.
- *Avoid when:* the domain has heavy irony/idiom/sarcasm (error class ~22%+ irreducible without deeper NLP); aspects are implicit or need world knowledge ("camera is too small" → size; 2% of errors, flagged as future work); reviews are long documents with multi-sentence aspect spans (sentence-level mapping breaks); opinion TIME dynamics are needed (no time dimension — hand off to Pattern 5); only overall sentiment matters (a bar chart suffices); non-English text without a polarity lexicon.

**Data prerequisites:** customer reviews (short/medium, sentence-structured) possibly with user-given scores; a free polarity dictionary (±1 words); a COUNTERBALANCE CLASS (e.g., book reviews vs printer reviews) to filter review-vocabulary noise WITHOUT any ontology; preprocessing: lemmatization, sentence splitting, POS tagging, NP-chunking (multi-word noun phrases as aspect candidates), removal of numbers and <3-char strings. Input granularity: review → sentence → aspect.

**NLP preprocessing pipeline:**
1. **TFICF aspect extraction (the key novel measure):** icf(t) = log(|C| / |{classes where ≥X% of documents contain t}|) — the percentage threshold resists outlier documents; tf = relative within-class frequency; keep terms where tficf(t,Ck) > discrimination-factor · tficf(t,Ci) for all i≠k. Works for ANY domain pair with zero ontology engineering.
2. **RDW aspect-opinion mapping:** opinion signal words map to aspects WITHIN THE SAME SENTENCE with reverse-distance weights — 1.0 within cutoff/2, 0.5 within cutoff=4 words, zero beyond, nearest-word tie-break (prevents long-sentence misattribution); short-range negation inversion (negation word precedes the signal word); σ = Σ rdweight·polarity per sentence; review-level = majority vote → per-review +1/−1/0 feature vector per aspect.
3. **Opinion clustering distance:** r = K/(K+L1+L2)·f + (L1+L2)/(K+L1+L2)·h·w — f = count of OPPOSING opinions on jointly-mentioned aspects (K), h = |positive-ratio₁ − positive-ratio₂| over ONE-SIDEDLY-mentioned aspects (L1, L2), w = balance factor. Rationale: two reviews mentioning disjoint aspects with opposite tones must NOT be distance-0 (the paper's R1/R2 worked example). Complete-linkage clustering + MDS layout.
4. **Error taxonomy for validation:** hand-classify errors into 7 categories — opinion-word-list errors 19.6%; domain-dependency 23.5% ("sharp" good for cameras); aspect-dependency 5.9% ("short" response time good, battery life bad); word combinations 13.7%; idiom/irony 21.6% ("can't put it down" = praise); but-clauses 7.8%; implicit attributes 2.0%. Fix the cheap class (lexicon) first: manual repair gave +15% accuracy.

**Visual encoding specification:**
- *Summary matrix:* rows = products (incl. sub-types), columns = aspects; color = positive tendency in 4 QUANTILE shades (blue positive / red negative) with the threshold = average positive percentage RECOMPUTED PER DATASET (neutralizes generally-positive products); inner-rectangle size = % of reviews commenting on that aspect; volume × valence jointly rank severity.
- *Cluster view:* MDS positions of cluster representatives at a user-selected hierarchy level; Voronoi cells; cell grey tone + thumbnail size = cluster size (non-linear); each thumbnail = per-aspect mini-bars, positive (blue)/negative (red) shares with brightness ∝ share — a cluster is literally drawn as its opinion profile, self-explaining without tooltips.
- *Circular map:* left semicircle = aspects, right = document IDs, center = score axis; polyline per (document, aspect, score) triple; color = stacked-line positive percentage (0→1 red→blue); width = number of stacked lines.
- Legend needs: quantile shade key; rectangle-size meaning (comment share); circular-map color scale.

**Interaction & exploration mechanics:** the notebook case demonstrates the funnel: full circular map (mostly blue = generally positive) → filter score=1 (thick RED lines converge on service/time/order) → select the service subset (NOT all customers dislike it — the line is thick RELATIVE to total score-1 reviews: hot topic, not universal defect) → drill to raw review text (case numbers and avg scores inline). Product-comparison flow: matrix across 5 rows shows print quality is NOT a differentiator (uniformly positive) while negatives cluster on cartridge/ink/month/software; sub-type rows enable family-level weakness analysis. Cluster flow: pick hierarchy level → read thumbnails → each segment suggests different action (marketing vs fix vs targeted improvement). Evaluation mechanics worth reusing: BLIND preference studies (merge both methods' outputs, alphabetize, hide provenance) at multiple vote thresholds; benchmark error taxonomy with before/after repair accuracy.

**Scale limits & anti-patterns:** sentence-level RDW with cutoff 4 handles short/medium sentences poorly with complex syntax (but-clauses, irony, idioms — ~30% of errors); general English-centric lexicon (domain adaptation = manual one-time effort); X% membership threshold and discrimination factor are user-tuned; clustering quality depends on distance weight w; matrix assumes aspects comparable across rows; no time dimension; no anaphora resolution or implicit-aspect detection; buyer-facing views (negative outliers) acknowledged as separate future work.

**Modern implementation stack:** Python: spaCy for sentence splitting/POS/NP-chunks; keep TFICF + RDW as the interpretable lightweight baseline (both are ~50 lines of pandas); modern alternatives for the mapping layer — transformer-based ABSA models or LLM aspect-sentiment extraction with per-aspect confidence — but retain the RDW-style sentence-scoping rule (aspects attributed within sentence/segment boundaries) because it is what keeps attribution auditable. Summary matrix: Plotly imshow with per-column quantile thresholds; clustering: `sklearn AgglomerativeClustering` + MDS; circular map: D3 (arcs + polylines) or Plotly polar lines. The circular map's drill-through-to-raw-text invariant is non-negotiable: every aggregate must be auditable one click deep (same principle as Pattern 7).

**Gotchas & validation:** repair the lexicon before blaming the visuals (error analysis showed list errors are the largest cheap-to-fix class); never use raw top-frequency terms as aspects (the blind study quantified the gap); recompute matrix thresholds per dataset; read cluster thumbnails as PROFILES (which aspects), not as positions (MDS positions carry no metric meaning).

---

## Pattern 5: Feature-Sentiment Streams with Certainty & Density

**Visual idiom:** Two complementary scales: a PIXEL-MAP CALENDAR shows WHERE in time activity happens (one pixel per document; bins sized by worst-case day; hierarchical granularities), and per-feature TIME DENSITY PLOTS show HOW events cluster — an upper SEQUENTIAL sentiment track (one equal-width bar per mentioning document, color = polarity, HEIGHT = certainty) over a lower DENSITY curve (height between consecutive documents = max(0, 1 − timedist/avg_timedist(feature)), self-normalized per feature). Auto-detected NEGATIVE PATTERNS are highlighted with their associated top-10 context terms.

**Evidence:** `feature-based-visual-sentiment-streams-time-density-patterns` — Rohrdantz, Hao, Dayal, Haug & Keim 2012, "Feature-Based Visual Sentiment Analysis of Text Document Streams" (ACM journal article; DOI from papers_bibtex.csv), DOI 10.1145/2089094.2089102. Datasets: ~50,000 customer web-survey responses (2007–2009) + ~16,000 RSS items on the 2008 US election. Top-20 precision 60% / recall 70.6% vs an expert ground truth of 17 issues; ablation: CONTEXT-COHERENCE is the most valuable scoring factor (dropping it costs 20 points precision). The "password" spike (129 comments, uncorrected login outage) was visible ONLY in the density plot; the "grandmother" pattern surfaced a NEW issue (Obama pausing the campaign for his gravely ill grandmother); 7 experts in 20 minutes found ~5 issues each reading ~10 comments per issue (precision 88.1%, all 3 false hits at confidence ≤ 3 — confidence is calibrated).

**When to use / When NOT to use:**
- *Use when:* monitoring time-stamped feedback streams (surveys, support tickets, social media, news wires) for EMERGING NEGATIVE ISSUES on open-ended, unevenly-frequent features; latency matters (live alerting); analysts must verify automatic sentiment against raw text quickly; temporal bursts (incidents, outages, campaign events) are the object of interest.
- *Avoid when:* sentiment must be domain-specific and general lexicons are inadequate; sentences routinely mix opposing entities (compare-and-cite discourse breaks attribution — RSS accuracy dropped to 52.9% at level 2); exact timing/duration is essential (the sequential track discards it — fall back to linear calendars); the corpus is small/static (moving averages meaningless); document-level rather than feature-level analysis is wanted.

**Data prerequisites:** time-stamped text documents (day-to-minute resolution); POS tagging + lemmatization; negation detection with SCOPE (inversion valid until a terminator: ",", "-", "but", "and", "though", "however"); features = ALL nouns and compound nouns (no fixed feature set, no domain lexicons); a bag of context words (adjectives/nouns/verbs) per document for coherence checks. Input granularity: document → feature mention with sentiment + certainty.

**NLP preprocessing pipeline:**
1. **Hybrid sentiment-to-feature mapping with 3 certainty levels (the transferable core):** Level 1 (certainty 1): sentiment word inside a manually defined syntactic reference pattern (only POS tagging needed). Level 2 (certainty 2/3): distance-based mapping MODIFIED to sentence SEGMENTS (borders: "but", "except", ",", "though", "however") with max word distance 10 (tuned on annotated data), single polarity found. Level 3 (certainty 1/3): both polarities in scope → assign the nearer; OR the feature ITSELF is a sentiment word ("problem", "waste", "error") — counted only if no other sentiment word in its window (prevents sentiment-word-features from dominating negativity).
2. **Why not full dependency parsing:** cost explodes with sentence length (Stanford Parser: 0.006s for "It rains" vs 0.824s for a 25-word sentence) — infeasible for live streams; distance-only heuristics too inaccurate → hybrid + explicit uncertainty.
3. Output tuple per document: (timestamp, text, feature-sentiment list, overall sentiment, context-word bag). Document-level sentiment = average of feature sentiments.
4. **Time density normalization:** height(f,a,b) = max(0, 1 − timedist(a,b)/avg_timedist(f)) between consecutive document borders, linearly interpolated; avg via moving averages for live data — relative-to-self density makes frequent AND infrequent features comparable.
5. **Automatic pattern detection:** candidate = maximal run of consecutive gaps all below the feature's average with negative-dominated sentiment, length ≥ 2× the average dense interval; score = DENSITY (avg curve height, compensated by positive fraction) × SMOOTHNESS (penalizes zigzag gap sequences, rewards rise-plateau-decay) × SENTIMENT-NEGATIVITY (Σ −S(x), uncertainty-weighted) × CONTEXT-COHERENCE (Σ log-likelihood-ratio collocation scores of the top-10 terms associated with the pattern's documents — same-issue vs mixed-issue detection); factor weights analyst-adjustable, equal by default.
6. Validate uncertainty levels on a stratified manual annotation sample (201 mentions/dataset: level accuracies 85.7/84.8/80.0% on surveys — monotonic and calibrated); evaluate detection against expert-constructed ground truth with top-k precision-recall and FACTOR-ABLATION sensitivity analysis.

**Visual encoding specification:**
- *Pixel calendar:* x/y = hierarchical time bins (days × years+months; bin size from the max-document day); bin HEIGHT ∝ worst-case day so bins never overflow (empty space is readable — quiet periods); pixel = ONE document, color = overall sentiment (green/yellow/red), filled bottom-to-top, left-to-right in arrival order; selectable granularities; zoomed inset can compare overall sentiment vs one sparse feature.
- *Sequential track:* x = TEMPORAL ORDER ONLY (equal space per document; exact timestamps intentionally dropped — the only loss is the length of boring gaps, stated explicitly); bar color = polarity; bar HEIGHT = certainty (1 / 2/3 / 1/3) so uncertain analyses are visually weaker by design.
- *Density track:* continuous curve aligned with the track above; bursts swell, unrelated gaps flatten to zero — each feature's own average gap normalizes density.
- *Pattern overlay:* top intervals highlighted; associated top-10 log-likelihood terms displayed as the pattern's label.
- *Record-level marks in BOTH views:* every pixel/bar hovers to FULL TEXT + annotated analysis (feature, polarity, certainty) — verification one hover away.
- Legend needs: polarity colors; certainty-height key; density formula stated in UI help.

**Interaction & exploration mechanics:** analysis funnel: calendar (overview + granularities) → pick periods/features → density plot(s) → spot accumulation spikes → verify via tooltips → consult auto-highlighted patterns + terms → optionally live alerts (moving averages need only a limited past window; alert when a feature's score crosses thresholds). Observed expert strategies: start from auto-highlighted intervals; skim-then-deepen; read comments at interval START+END to test persistence; read associated terms FIRST (fewest comments); skip neutral comments. User-requested improvements (roadmap template): keyword search/highlighting with within-vs-outside-interval frequency comparison; COMBINING two features into one plot (intersection queries).

**Scale limits & anti-patterns:** one density plot per feature → hundreds of features make automatic ranking MANDATORY; day-resolution data creates false positives for frequent features (one negative mention/day keeps density alive); implicit sentiments under-detected ("no sentiment" accuracy 19.7% on surveys); entity attribution fails when opposing camps share sentences; 3-level certainty is coarse; no feature-intersection view; experts-only user study.

**Modern implementation stack:** Python: spaCy noun chunks for features; transformer token-level sentiment or VADER-with-negation-scope as the polarity engine — but keep the CERTAINTY-TIERS concept (derivable from matcher type: pattern match > segment distance > ambiguous) as a first-class ordinal signal; `scipy`/pandas for the density formula; pattern scoring as a pure function over (timedist, sentiment, context) tuples. JS: D3/Canvas for sequential tracks at 10⁴+ documents; pixel calendars via Plotly heatmap or custom canvas; streaming via a small event loop with moving-average state. The self-normalizing density formula, the certainty-as-height encoding, and the four-factor pattern score (with context-coherence as the empirically most valuable term) port verbatim to any stack.

**Gotchas & validation:** never hide uncertainty (the whole design exists because automatic sentiment ≠ 100%); check data resolution against feature frequency before trusting patterns; report per-level accuracy on a stratified sample to prove calibration; treat ranking of auto-patterns as a PRESELECTION for human verification, not a conclusion.

---

## Pattern 6: Sentiment-Aware News Search

**Visual idiom:** Sentiment as an emoji-graded tonal spectrum grafted onto a conventional search-results page: 5-step emoji+color tone scale (red frowning → yellow neutral → dark-green very happy) applied CONSISTENTLY across filter checkboxes, a tone-distribution bar, per-result badges, and sentiment-colored related-term chips; verified sources carry green checkmarks; entity disambiguation via Wikipedia categories + prevalence shortcut.

**Evidence:** `newstone-sentiment-ranked-news-search` — Harris 2018, "Searching for Diverse Perspectives in News Articles: Using an LSTM Network to Classify Sentiment" (ESIDA '18, University of Northern Colorado; no DOI; system "NewsTone — searching news with attitude"). 433,175-article collection (84.1% verified sources); LSTM (forget-gate, softsign activation) trained on the Stanford Sentiment Treebank (215,154 phrase labels / 11,855 sentences), Indri retrieval; crowdsourced validation: 293 MTurk workers, 600 HITs, 1,500 articles, ≥3 blind raters, Pearson r = 0.823 (p<0.001); fake-news heuristic: 29 sentiment-outlier articles (≥3-point deviation), 28/29 from unverified sources, corroboration checks (of 31 quotations, 20 existed nowhere else; of 89 facts, 77 uncorroborated).

**When to use / When NOT to use:**
- *Use when:* perspective-diversity search over news for a NAMED ENTITY (person, org, place); sentiment-based filtering/sorting for media monitoring; fake-news candidate flagging via sentiment outliers + source verification; benchmarking sentiment models against crowdsourced human judgment.
- *Avoid when:* queries lack a clear named entity; the corpus is dominated by opinion columns (entity-referent sentiment blurs into author stance); phrase-level precision is required (sentence-level misattribution between adjacent entities); you need BIAS (liberal/conservative) rather than sentiment — orthogonal dimensions; multilingual support (model is English).

**Data prerequisites:** an article collection with verified-source metadata; a named-entity query interface; sentence-level sentiment about the QUERIED entity (anaphora-aware, multi-entity-resolving); Wikipedia disambiguation API access. Input granularity: article → sentence → entity-referent sentiment.

**NLP preprocessing pipeline:**
1. Model sentiment PER ENTITY-SENTENCE (not per document): the classifier resolves which entity a sentence's polarity attaches to, so multi-entity articles don't convolute; anaphora-aware.
2. Represent sentiment as a 2D vector per entity-sentence: polarity (x, −1..1) × subjectivity (y, objective↔subjective); magnitude = vector length; class boundaries are SLANTED — objective terms need stronger polarity to reach extreme classes than subjective ones; calibrate the numeric axis with a row of emoji for intuition.
3. Aggregate entity-relevant sentence vectors into 5 ordinal classes per article; tone distribution per query = article counts per class.
4. Disambiguate entities BEFORE sentiment analysis: Wikipedia disambiguation-page API → categories + prevalence percentages ("this Michael Jackson appears in 91% of all news articles").
5. Fake-news heuristic: sentiment outliers (≥3-point deviation on the 5-point scale) for entities with skewed distributions, cross-checked by whether their quotations/facts appear elsewhere in the collection.
6. Validation protocol (transferable): ≥3 blind raters per article (raters never see model labels), rounded-average ground truth, Pearson correlation, confusion matrix, rusher detection; report usability SEPARATELY from accuracy (source: usability 3.28/5 — too complex — with perceived accuracy 4.54/5).

**Visual encoding specification:**
- *Conceptual sentiment space:* X = polarity (emoji-calibrated), Y = subjectivity; UI layout: query controls left, distribution + results right.
- *Color:* one 5-step emoji+color scale everywhere (checkboxes, distribution bars, badges, chips) — consistency is the decoding contract; green checkmarks = verified sources.
- *Size:* horizontal segmented distribution bar lengths ∝ article counts per tone class (e.g., 491 negative / 503 neutral / 120 slightly positive / 124 positive / 67 very positive) — coverage skew visible BEFORE reading anything.
- *Glyphs:* emoji faces as the universal sentiment glyph; disambiguation modal with photo + category checkboxes.
- *Links:* sentiment-colored term chips click-to-add as query refinements (the system proposes terms AND their tonal baggage); headlines link to sources.
- Legend needs: the emoji row IS the legend (affective calibration of the numeric axis).

**Interaction & exploration mechanics:** query an entity → instant tone distribution shows skew → filter by tone (find sympathetic AND hostile takes = diversity seeking) or restrict to verified sources → click a sentiment-colored related term to refine → sort by sentiment to walk the perspective spectrum → per-article badge gives at-a-glance stance. Operators: boolean-ish "+term" refinement, tone checkboxes, verified-only filter, sort by relevance/date/sentiment/verified, disambiguation modal, article-level feedback overlay (relevance + 5-point emoji tone rating) doubling as evaluation and human-in-the-loop training data.

**Scale limits & anti-patterns:** named-entity queries only; verified-source-heavy collection (correlation may drop on unverified-heavy corpora); sentence-level scoring confuses adjacent entities (phrase-level scoring proposed as fix); UI complexity rated low by users despite accurate model; fake-news detection is a HEURISTIC (outliers + corroboration), not a classifier; the LSTM was trained on an English movie-review-domain treebank (domain shift untested).

**Modern implementation stack:** the source's LSTM is 2018-era: swap in a transformer sentence-encoder fine-tuned on sentiment (SST-2 class models) or an LLM with a 5-class rubric — but KEEP the entity-scoping rule (score sentiment about the queried entity, not the document) and the slanted polarity×subjectivity boundary concept. Entity disambiguation: spaCy EntityLinking + Wikipedia API. Retrieval: any keyword/index engine (the source used Indri for short entity queries). Front-end: the SERP pattern is plain HTML/CSS — emoji scale as CSS custom properties applied to badges/chips/bars uniformly; distribution bar via Plotly or CSS segmented bars. The crowdsourced-validation protocol (blind raters, rounded averages, Pearson, rusher detection) is stack-independent.

**Gotchas & validation:** keep the emoji scale identical across every UI element (inconsistent application destroys the calibration); never average sentiment across entities in one document; treat outlier-flagged articles as CANDIDATES for corroboration checking, not verdicts; report usability and accuracy separately — a complex interface with an accurate model still scores low on usability.

---

## Pattern 7: Unit-Representation Sentiment Browser

**Visual idiom:** Replace the chart-first paradigm with a UNIT REPRESENTATION: a compact per-entity result CARD (logo + name, source/article counts, aggregated opinion on a small signed scale, period-over-period change %) that behaves like a web-search result. Three-panel search-and-evidence layout + an on-demand time axis: filter → ranked card list (re-sortable by any aggregate) → click card → Articles panel (breakdown bars + per-article sentiment dots linking to originals) + Sources panel → DRAG cards into a slide-up Time Plot (unique hue per entity, dotted variance lines showing opinion convergence/divergence).

**Evidence:** `unit-representation-sentiment-blog-browser` — Lee, Ferguson, O'Hare, Gurrin & Smeaton 2010, "Integrating Interactivity into Visualising Sentiment Analysis of Blogs" (1st Int'l Workshop on Intelligent Visual Interfaces for Text Analysis), DOI 10.1145/2002353.2002360. Silverlight prototype over 44,000+ crawled financial-blog articles (170+ sources, since May 2009) matched to S&P 500 companies; 34,000+ article-company matches; topic-based (per-company) sentiment, −3..+3 aggregate scale. Intel example: rising line with shrinking dotted spans = improving AND converging opinions. Design rationale stated: leverage the Web's native search/browse idiom; density deliberately low (top entries + sorting) — scalability "is not an issue" because users sort/filter rather than scan everything.

**When to use / When NOT to use:**
- *Use when:* presenting sentiment/opinion analytics over MANY entities (stocks, brands, politicians, products) to business users already fluent in web search; you need aggregated score + evidence drill-down + simple temporal comparison; query-and-sort fluency matters more than simultaneous comparison.
- *Avoid when:* the task requires seeing ALL entities simultaneously (heatmaps/matrices beat ranked lists); temporal patterns across hundreds of series are the focus (small multiples/ThemeRiver scale better — reference 03); expert analysts want distribution-level statistics (cards hide distributions); real-time streaming monitoring (period snapshots assumed); facet-level sentiment comparison (the card collapses everything into one signed score).

**Data prerequisites:** a continuous crawl or feed matched to an entity list (companies/products); per-article entity-targeted sentiment classification (opinion about company X, not global polarity); per-entity aggregate over a period + delta vs previous period. Input granularity: article → entity match → per-entity aggregate.

**NLP preprocessing pipeline:**
1. Crawl/match: articles → entities (S&P 500 matching in the source).
2. TOPIC-BASED sentiment: classify each article positive/neutral/negative TOWARD THE ENTITY (per-company stance, not document polarity).
3. Aggregate per entity per period: opinion level on a small signed scale (−3..+3) + rate of change vs previous period. (Caveat stated by the source: the scale and aggregation method are system-internal, not validated against user judgment.)
4. No dimensionality reduction — the design sidesteps density: ranked cards + sorting replaces scanning.

**Visual encoding specification:**
- *Card (the Unit):* identity (logo imagery — recognition before reading; name) + evidence volume ("24 articles from 7 websites") + aggregated signed score (+/− icons) + delta (▲ + percentage). Four numbers/icons answer "what, how much, how sure, how changing".
- *Articles panel:* sentiment-breakdown bar chart (cyan/gray/red; lengths ∝ counts per class — e.g., 86 positive / 91 neutral / 21 negative) + chronological/sortable article list with per-article sentiment dots (green/gray/red) beside titles; title click opens the original page (evidence chain all the way to source).
- *Sources panel:* websites with article frequencies (BloggingStocks (258), 24/7 Wall Street (226)).
- *Time Plot:* X = user-specified period, Y = opinion level, one line per dragged entity (unique hue: orange Intel, red HP); vertical DOTTED variance lines at each analysis point — rising line with shrinking spans = improving AND converging opinions; panel slides up/down to trade space with the card list.
- Legend needs: sentiment dot colors; per-entity hues labeled by hover-highlight.

**Interaction & exploration mechanics:** pick category → set period (mini-calendar or week/month/year presets) → GO → scan ranked cards, RE-SORTING by sentiment level, rate of change, name, or article count to reframe the question ("who moved most?" vs "who is most loved?") → click a card → read stats + per-article dots → open originals for evidence → drag 1..N cards into the Time Plot; hover legend entries to highlight lines. Users explore by RE-FRAMING THE SORT ORDER, not by panning a dense chart. Reuse conventional time-series charts where they genuinely fit — the innovation is the surrounding search/browsing scaffolding, not rejecting charts.

**Scale limits & anti-patterns:** prototype-era (Silverlight); informal evaluation only at publication; −3..+3 scale and aggregation unvalidated; low density means many entities require scrolling/sorting rather than simultaneous comparison (only dragged units get the Time Plot); coverage depends on crawl breadth; no multilingual support; 3-class sentiment breakdown only.

**Modern implementation stack:** the card-browser pattern is UI-framework-agnostic: React/Vue card lists or Streamlit/Dash columns for the three-panel layout; Plotly for the Time Plot with variance bands (`add_trace` with error_y for the dotted spans); drag-and-drop via `react-dnd` or Plotly's click-to-add (drag is the source's idiom; click-to-add is the accessible fallback). Entity matching: spaCy + alias tables or LLM extraction. Keep the four invariants: unit card = identity + volume + score + delta; evidence chain one click deep to the original document; re-sortable aggregates; per-point variance (not just the mean trajectory) on the time axis.

**Gotchas & validation:** disclose the aggregate scale's provenance (system-internal, unvalidated — say so in the UI); remember cards hide distributions (offer the breakdown bars, which the source does); period-based snapshots are NOT real-time monitoring; for financial audiences, pair sentiment deltas with the underlying article counts so users can weigh thin evidence.

---

## Pattern 8: Stance Fingerprint Lanes (DoSVis)

**Visual idiom:** "Stance fingerprint" strips: parallel scatterplot LANES (one per label category) running alongside the document, where each lane is a density map of that attitude's occurrences through the text — dot vertical position = utterance position in the document (exact DOM coordinates, 1:1), hue = category, opacity = confidence, exclamation glyphs flag low confidence in the text view; brushing links lanes ↔ text; a viewport rectangle in each lane mirrors the visible text area; drag-and-drop panel stacking poses category-COMBINATION questions (confidence = min of the combo).

**Evidence:** `dosvis-document-stance-distant-close-reading` — Kucher, Paradis & Kerren 2018, "DoSVis: Document Stance Visualization" (IVAPP @ VISIGRAPP '18), DOI 10.5220/0006539101680175. StaViCTA multi-label stance classifier (10-category SVM or 12-category logistic regression; Platt-scaled confidences) on 98–599-page documents (Tableau/Yahoo 2015 annual reports, "The Hound of the Baskervilles", "The Prince", 2017 Economic Report of the President). Findings: uncertainty in ~8% of utterances in BOTH annual reports (concentrated in forward-looking sections); agreement/disagreement/tact/rudeness nearly absent = genre signature; the novel shows far more certainty/disagreement/tact than corporate reports — category overviews act as genre FINGERPRINTS; prediction∧uncertainty combo found only 2 instances in the novel (aggregate statistics would bury them). Web tool: JS + D3.

**When to use / When NOT to use:**
- *Use when:* analyzing stance/rhetoric inside individual LONG documents (annual reports, policy papers, novels, debate transcripts, interviews); comparing rhetorical fingerprints across documents/genres; investigating rare category CO-OCCURRENCES with click-through evidence; ANY multi-label utterance classifier whose output needs human verification under confidence uncertainty.
- *Avoid when:* corpus-level aggregation is needed (per-document tool; corpora/streaming/geospatial stance left to future work); the text is short (social media — overkill); classification confidence is uniformly low (warning glyphs swamp the view); exact layout fidelity matters (PDF conversion noise); interactive latency on 500+ page documents is unacceptable without sectioning (browser layout events bottleneck interaction).

**Data prerequisites:** a long document segmented into UTTERANCES (sentence-level); a multi-label utterance-level classifier producing a JSON array of utterances × categories × confidence scores (the design accepts ANY such label set — stance is just the current instantiation); PDF-to-text conversion quality controlled ("ignore line breaks" option exists for noisy conversions). Input granularity: utterance.

**NLP preprocessing pipeline:**
1. Utterance division of the document.
2. Multi-label classification over a NON-EXCLUSIVE category set (source categories: agreement, certainty, concession_and_contrariness, contrast, disagreement, hypotheticals, need_requirement, prediction, rudeness, source_of_knowledge, fact, uncertainty, tact); confidence via Platt scaling (SVM) or probability estimates (LR).
3. Contract with ANY classifier: JSON array of utterances labelled with results — the visualization is classifier-agnostic.
4. Combination plots computed by set intersection with confidence = MINIMUM over the combo's categories.
5. No dimensionality reduction — the overview axes ARE document structure (positions = HTML element coordinates relative to the text container, so overview↔text mapping is bidirectional and exact); multi-label conflict resolved by DESIGN (one plot per category instead of complex combined glyphs).

**Visual encoding specification:**
- *Lane position (Y):* utterance position in document (pan & zoomable; default zoom fits whole document); horizontal spread = layout within the plot; viewport rectangle = currently visible text region (continuous overview↔detail coupling).
- *Color:* HUE = category (ColorBrewer qualitative), consistent across lane dots, text glyphs, and tooltips; OPACITY = confidence (faint = shaky); below the global threshold dots are HIDDEN entirely; combination plots use dark-grey RECTANGULAR markers to signal "derived view".
- *Shape:* circles = single-category detections; rectangles = combinations; EXCLAMATION-MARK glyph inside text annotations = confidence below the warning threshold (uncertainty made visible, not hidden); yellow sidebar mark = currently highlighted utterance.
- *Size:* not a data channel (uniform marks) — DENSITY carries the frequency signal.
- *Links:* brushing-and-linking both directions; per-lane prev/next-occurrence buttons (converts a density map into a linear audit tool) + hide button; tooltips list per-utterance category + confidence ("utterance #19: contrast 86.7%, hypotheticals 89.1%, need_requirement 62.0%").
- Controls: two confidence sliders (display threshold + warning threshold), warning-symbol toggle, line-break handling, dataset selector.
- Legend needs: category color key + confidence-opacity note + warning-glyph meaning.

**Interaction & exploration mechanics:** distant reading first: scan lanes for density bands (where does this document hedge? predict? assert?) → identify regions or rare categories → click/drag to the text (viewport rectangle keeps orientation) → close-read exact utterances with glyphs + tooltips; prev/next buttons audit every occurrence of a category linearly (e.g., every "uncertainty" in a 180-page report); DRAG two plots together for combination queries ("where do prediction and uncertainty co-occur?") → click through to judge each case. Detail-view annotations are NON-INTRUSIVE (glyphs above utterances, not text highlights) so the original stays readable; color/opacity/threshold semantics shared between overview and text (one mental model).

**Scale limits & anti-patterns:** single-document focus; overplotting in huge documents mitigated only by pan/zoom (semantic zoom proposed); performance degrades on 599-page inputs; stance categories are linguistically defined and classifier-dependent (SVM vs LR give different category sets); no user study at publication (planned with experts); PDF extraction quality is an uncontrolled variable.

**Modern implementation stack:** the classifier contract is the modernization point: LLM multi-label stance tagging (structured output per utterance with confidence/self-rated certainty) slots directly into the JSON contract — the D3 lane renderer is unchanged. Keep the source's implementation notes: web-based JS + D3; place marks by DOM coordinates; for 500+ page documents, section the document or use multi-scale text representations. The transferable assets: one-lane-per-label small multiples (complexity lives in the layout, not the mark), exact text↔visual mapping with viewport mirroring, confidence encoded TWICE (graded opacity + explicit warning glyph above a second threshold), drag-and-drop combination panels as a query language without a query language, and prev/next occurrence navigation.

**Gotchas & validation:** let users make the final judgment — stance classifiers lag in accuracy, so trust calibration (opacity + warning glyphs + thresholds) is the core UX; verify rare combo findings by clicking through to the actual sentences (2 instances in the novel were the finding); compare fingerprints ACROSS documents of the same genre before interpreting cross-genre differences; watch PDF conversion noise on layout-structured documents.

---

## Pattern 9: Humanistic Sentiment Metaphors

**Visual idiom:** Sentiment rendered through culturally embedded, humanistic metaphors instead of analytical charts: MONEY TREES (per-entity growing trees whose leaves shift green→brown with sentiment, tree size/liveliness ∝ positive volume, decay ∝ negative — "money doesn't grow on trees": institutions cultivate customers as living organisms) and EMOTIONAL TAPESTRY (calendar grid, one square per day, per-sentiment-class TEXTURE patterns — smooth undulating waves = positive, sharp vertical zigzag columns = negative, even dashed lines = neutral, zigzag-with-nodes = mixed — whose prominence ∝ class volume, months aggregating from days). A pie/wheel variant (SentiWheel) was REJECTED by users as too analytical.

**Evidence:** `sentiment-metaphors-casual-banking` — Gali, Oliver, Chevalier & Diamond 2012, "Visualizing Sentiments in Business-Customer Relations with Metaphors" (CHI 2012 Extended Abstracts; OCAD University + Royal Bank of Canada), DOI 10.1145/2212776.2223661. (Cards Gali2012.md is the canonical extraction; Gali2012_2.md and Gali2012_3.md are duplicate renderings of the same paper — extraction equivalent.) ~25,000 raw posts over 39 days mentioning five major Canadian banks, pre-processed by an external vendor (Attensity — a black box that itself undermined trust); sketch dataset hand-reduced (39→14 days, every-other-entry, 3 iterations) to ~1,000 entries so designers could sketch from real data; charrette-based iterative design over 3 months with BOTH end-user groups (bank + customers) present throughout.

**When to use / When NOT to use:**
- *Use when:* designing brand-facing or PUBLIC sentiment displays (banking, retail, services) where trust, transparency, and episodic ambient monitoring matter more than analytical precision; two audiences must share one tool; you are choosing between analytical and humanistic metaphors for casual infoviz; customers should see their own criticism reflected (the data responds to user action — a protest outlet).
- *Avoid when:* precise, auditable sentiment measurements for legally/financially liable decisions; the sentiment pipeline is being scrutinized for accuracy (visual metaphors will be blamed for model noise); the entity count is large (metaphor per entity breaks down — five entities fit comfortably, dozens untested); the use case is continuous real-time streaming analytics rather than episodic checking.

**Data prerequisites:** social-media posts mentioning a small set of entities (≤~5–10 for metaphor-per-entity designs); sentiment labels from ANY pipeline (positive/negative/neutral/MIXED — equally pos/neg); daily snapshots per entity; volume = posts per day/entity. A hand-reducible dataset so designers internalize the patterns (the source's 3-iteration reduction protocol).

**NLP preprocessing pipeline:**
1. Harvest posts mentioning target entities (social network site + news service in the source).
2. Run sentiment classification producing FOUR classes including MIXED (equally positive/negative) — mixed sentiment is first-class, not averaged away.
3. Aggregate per entity per day: volume + per-class counts.
4. Treat the extraction model honestly: if it is a vendor black box, DISCLOSE process (principle P1: social transparency) and keep visualizations generic so they can plug into current/emerging models — and let analysts spot model flaws in the visuals.
5. Design methodology (transferable): charrettes with both stakeholder groups from the start; hand-reduce the dataset for sketching; iterate metaphors cheaply on paper before building prototypes; user feedback drives metaphor selection (the analytical pie chart "took more time than anticipated to make sense of relations" and lost).

**Visual encoding specification:**
- *Metaphor choice:* culturally embedded and BIDIRECTIONALLY resonant (tree-cultivation resonates with both bank strategy language and customer care language); test explicitly — humanistic won.
- *Color:* consistent humanistic palette — lively green = positive, brown/murky = negative, cream = neutral, mixed = intermingled greens/browns.
- *Texture (the double encoding):* pattern per sentiment class — smooth undulating waves (positive), sharp vertical zigzag columns (negative), even dashed lines (neutral), zigzag-with-nodes (mixed); pattern prominence ∝ class volume so dominance emerges visually; colorblind and glance viewers get double encoding.
- *Size:* total volume as a first-class DYNAMIC channel (wheel radius grew with crawled posts; tree size ∝ overall health/volume; leaf-cluster size ∝ class count) so activity growth/decline reads without axes; tapestry pattern prominence ∝ class volume.
- *Spatial structure:* trees — identity = entity, leaf positions on branches; tapestry — calendar grid (square = day), months stacked; wheel (rejected) — circular sectors = entities, subdivisions = sentiment shares.
- *Motion:* reserved for ALARMING cells only (a tapestry square that becomes alarming gains motion) — urgency without ambient noise.
- *Links:* keyword-sharing lines connect entities (e.g., "service hours" rated positive at entity 1, neutral at entity 2) answering "what makes certain entities work over others"; planned interactions: expand leaf clusters, track topic/reblog movement, observe sentiment proliferation (a brown leaf followed by more browns — direct influence?).
- Legend discipline: explicit POS/MIX/NEG/NEU color legend + entity color legend alongside any circular or metaphorical diagram.

**Interaction & exploration mechanics:** ambient/episodic glance (principle P3): daily snapshots; trees as a DAMAGE-CONTROL instrument — spot "dying" trees, then determine causes via topic detection; side-by-side instances (multiple wheels/trees) compare activity across days by size+color instead of animation alone; tapestry gives a wider historical overview — "unsightly" squares signal problems; on-demand numerical breakdowns ("Entity 1 shares 32%, 2100 posts on May 19") keep analyst rigor available without dumbing down (principle: accessibility without dumbing down); tapestry squares can be re-criterioned (personalization praised by users); customers influence the display by posting criticism — the visualization doubles as a protest outlet, closing the stakeholder loop (principle P2: sentiment-as-judgment).

**Scale limits & anti-patterns:** sketch-stage design studies (no functional prototype, no controlled evaluation at publication); sentiment mislabeling acknowledged (language nuance); vendor black-box preprocessing; five entities fit the metaphors comfortably — generalization to dozens untested; mixed-sentiment handling is visual intermingling, not quantitative; metaphors can be blamed for model noise when the pipeline is scrutinized.

**Modern implementation stack:** the metaphors are generative-art problems: D3/SVG or Canvas tree growth (leaf color interpolation green→brown driven by daily class shares; tree scale bound to volume); tapestry grids as CSS grid/SVG tiles with per-class SVG `<pattern>` textures (waves/zigzags/dashes) whose opacity ∝ class volume; motion via CSS animations gated on alarm thresholds. Data side: any modern sentiment pipeline (transformers handle the MIXED class by scoring polarity and confidence separately — map low-confidence-split documents to MIXED). Keep the source's four guiding principles as design acceptance criteria: social transparency, sentiment-as-judgment, episodic monitoring, metaphor. For analytics-grade needs, this pattern hands off to Pattern 4 (matrices) or Pattern 1 (geography) — metaphors are for trust, not measurement.

**Gotchas & validation:** test metaphors with BOTH audiences before building (the pie-chart rejection was discovered in charrettes, not code); never let a metaphor replace the on-demand numeric breakdown (accessibility without dumbing down); disclose pipeline opacity honestly — trust comes from design when the model is a black box; watch entity-count scaling (metaphor-per-entity designs collapse beyond ~a dozen); validate texture legibility for colorblind users (the texture channel exists precisely for this).

---

## Cross-references

- **references/01-corpus-profiles-and-lexical-eda.md** — lexicon polarity as a first cheap feature (Pattern 3 there) before committing to any aspect/stance pipeline here.
- **references/03-temporal-evolution-and-event-streams.md** — time-binned baselines and streamgraph idioms when sentiment must be read against corpus-level temporal evolution (Pattern 5 here is feature-level; ThemeRiver-class views are corpus-level).
- **references/04-document-profiles-and-close-reading.md** — Pattern 4's distortion thumbnails accept sentiment scores as DOI functions; Pattern 3's SeeSoft listings accept per-line sentiment statistics; Pattern 6's clause-frames give the syntactic grounding stance lanes assume.
- **references/02-semantic-spaces-embeddings-and-topics.md** — embedding-space EDA when aspect lists from Pattern 4's TFICF need semantic validation or expansion.
- **references/06-networks-entities-and-conversation.md** — keyword-sharing lines (Pattern 9) and co-mention structures (Pattern 3) scale into full entity networks there.
- **references/07-comparison-and-alignment.md** — cross-document/corpus sentiment comparison at scale (fingerprint-style) belongs to the comparison module.