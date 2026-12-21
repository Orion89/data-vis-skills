# 03 — Temporal Evolution & Event Streams

This module covers every technique that needs a TIMESTAMP column: how text changes over time, how events emerge and decay, and how dense live streams stay readable. It starts from the simplest baseline (time-binned n-gram frequencies — always offer the no-time comparison too), moves through the stacked-area streamgraph lineage (ThemeRiver descendants: entity shares, ordinal sentiment bands, influence threads), through per-channel shape strips and falling-block flows, into the decluttered high-density event timelines (logarithmic distortion, relaxed space-filling), burst detection with time-sliced networks, hierarchical topic rivers with sedimentation, socially-bounded event detection, and multiscale spatio-temporal tag maps. **Open this file when:** your corpus has (text, time) rows; the question involves emergence, decay, bursts, seasons, agenda dynamics, or live monitoring; or you must keep thousands of events legible in limited screen space.

## Pattern index

| # | Pattern | Visual idiom | Best for | Evidence |
|---|---------|--------------|----------|----------|
| 1 | Time-Binned N-gram Baseline | Frequency heatmap / line traces per n-gram | First pass on any (text, time) corpus | `arabica-timeseries-text-eda` (2022) |
| 2 | Stacked-Area Topic/Entity Streamgraph | Wiggled stacked bands over time + markers/threads | Entity attention shares; sentiment bands; topic competition | `streaming-news-entity-timelines-and-cooccurrence-networks` (2010); `common-fate-blobs-streamgraph-sentiment` (2014); `topic-competition-agenda-setting-timeline-radial` (2013) |
| 3 | Shape-Strip Topic Pulse Trace | Rounded-rectangle channel: height=volume, color=sentiment, tags=story | Live multi-topic monitoring with anomaly signatures | `stor-e-motion-shape-based-topic-evolution-tracking` (2015) |
| 4 | Falling-Block Keyword Stream + Thread Arcs | Animated falling blocks into bar columns; on-demand arcs | Multi-source topic emergence/decay widgets | `falling-bars-threadarcs-news-flow` (2012) |
| 5 | Decluttered Dense Event Timelines | Log-distorted event clouds / relaxed space-filling bars | High-rate event streams; recency-dominant monitoring | `cloudlines-compact-event-episode-displays` (2011); `relaxed-event-timeline-realtime-streams` (2012) |
| 6 | Burst Detection + Time-Sliced Networks | Time-zone layout, tree-ring glyphs, highlighted pivotal points | Emerging trends in citation/corpus snapshots | `time-sliced-cocitation-burst-network` (2006) |
| 7 | Socially-Bounded Event Detection & Hierarchy | Event triples (content, time, actor-set) + hierarchy navigation | Streams with actor metadata; same-keyword episode separation | `social-text-streams-multidimensional-event-detection` (2007) |
| 8 | Hierarchical Topic River with Sedimentation | Four time regions + depth-offset bars + settling document tokens | Evolving hierarchical topics; agenda-setting studies | `topicstream-sedimentation-hierarchical-topic-evolution` (2016) |
| 9 | Spatio-Temporal Tag Maps + Linked Cloud Cycle | Grid-cell tag maps ⇄ extent-constrained tag clouds | Geo-referenced text logs; scale-aware prominence | `interactive-tag-maps-tag-clouds-spatiotemporal-exploration` (2007) |

---

## Pattern 1: Time-Binned N-gram Baseline (the Arabica Pattern)

**Visual idiom:** "Text vocabulary as weather over time" — one function call turns (text, time) columns into time-resolved n-gram frequency tables rendered three ways: heatmap (calendar of phrase activity), line plots (per-phrase trajectories), word clouds (period summaries). The primary output is the tidy table (period, n-gram, count) — every chart renders from it.

**Evidence:** `arabica-timeseries-text-eda` — Koráb 2022, "Text as Time Series: Arabica 1.0 Brings New Features for Exploratory Text Data Analysis" (TDS blog; no DOI). Demo: 2016 US election tweets.

**When to use / When NOT to use:**
- *Use when:* ANY timestamped text corpus needs fast temporal EDA: phrase-frequency evolution, burst spotting, before/after comparisons; multilingual stopword handling; CSV-first workflows. This is the MANDATORY first temporal view — run it before any topic model or streamgraph.
- *Avoid when:* no time column (plain corpus EDA — reference 01); exact phrase counts for publication (use filtered tables, not clouds); non-Latin scripts; real-time streaming (batch aggregation); deep semantic analysis (n-gram frequencies are lexical, not semantic — reference 02).

**Data prerequisites:** (text, time) columns; standard date formats. TIMESTAMPS MANDATORY. Granularity caveat: daily aggregation on large corpora produces sparse cells (apply min-count thresholds); timezone normalization is assumed but not discussed in the source — state yours. The source's central data-hygiene warning: European vs US date formats can SILENTLY swap months/days on small datasets — normalize to ISO (or US-style MM/DD/YYYY) before aggregating.

**NLP preprocessing pipeline:**
1. Require and parse (text, time) explicitly; normalize date formats (warn on day/month ambiguity).
2. Parameterized cleaning: lowercasing (`lower_case=True` so "Tree" ≡ "tree") → remove numbers (`numbers=True`) → remove punctuation (`punct=True`) → multi-language stopword lists in ONE pass (`stopwords=['english','french','german']` — union the nltk lists for multilingual corpora) → custom `skip` list for corpus-specific noise (usernames, hashtags, mangled URL tokens like "httpstco", person names). The skip-list is where DOMAIN KNOWLEDGE enters the pipeline — document it.
3. N-gram frequencies (orders 1..max_words; demo uses 2, recommends 4–5 for deeper exploration) per temporal bin (`time_freq` = 'D' daily / monthly / yearly) AND `time_freq='ungroup'` (whole-corpus) — ALWAYS offer the no-time baseline for first-pass EDA.
4. Export tidy tables (period, ngram, count) as CSV; extend on the same substrate with derived modules: sentiment per period, STRUCTURAL BREAK detection (regime changes in phrase usage), metadata breakdowns.
5. Exploration order: ungrouped baseline → daily/monthly aggregation (when does each phrase spike?) → raise max_words for a period of interest → heatmap/line/cloud views.

**Visual encoding specification:**
- *Heatmap:* rows/columns = periods × n-grams; cell shade = frequency — reads as bursts and seasonality of phrases.
- *Line plots:* x = time bins, y = frequency; one line per selected n-gram — trajectory comparison.
- *Word clouds:* frequency-sized phrases for a selected period (summary only, no time axis — ranking precision lost).
- *Frequency tables:* the sortable, exportable substrate all charts render.
- Legend needs: color scale on heatmaps; direct labels or a selector on line plots.

**Interaction & exploration mechanics:** parameter toggles ARE the interaction surface: aggregation granularity (D/M/Y/ungroup), n-gram depth, stopword language sets, skip-list, cleaning flags; tables savable as CSV. The loop: clean → aggregate → look → refine parameters.

**Scale limits & anti-patterns:** Latin-alphabet languages only (nltk stopword coverage); sparse daily cells at scale; manual dataset-specific skip-lists; clouds lose ranking precision; no interactive linking between views; the library-era API matters less than the PATTERN (clean→bin→count→chart) — reimplement it rather than depend on the package.

**Modern implementation stack:** the bundled `scripts/vis_data_prep.py temporal` reproduces this exactly (pandas `dt.to_period` binning + n-gram counts per bin); the `arabica` pip package still exists for the one-call version. Rendering: Plotly heatmap (`go.Heatmap`) and lines; Altair for layered line small-multiples. For burst reading on these tables, see Pattern 6's detection; for structural breaks, `ruptures` (Python change-point detection) is the modern equivalent of the source's "structural breaks module".

**Gotchas & validation:** normalize dates BEFORE counting; inspect the skip-list's effect on top terms; always look at the ungrouped table first; treat heatmap cells below a min-count as noise.

---

## Pattern 2: Stacked-Area Topic/Entity Streamgraph (ThemeRiver Lineage)

**Visual idiom:** stacked bands over a time axis with a wiggle-minimized baseline — each band is one entity/topic/sentiment class; band thickness = volume or share. Three encodings of the same idiom in the corpus: (a) ordinal-sentiment bands with Common-Fate blob markers; (b) entity-share streams with hue=language, saturation=period total, direct labels at peaks; (c) the theory-driven composite where actor-group THREADS braid inside topic layers and dashed transition lines mark focus shifts.

**Evidence:** `streaming-news-entity-timelines-and-cooccurrence-networks` — Krstajić et al. 2010 (IEEE ICDEW), DOI 10.1109/ICDEW.2010.5452710. `common-fate-blobs-streamgraph-sentiment` — Calderon et al. 2014 (IEEE HICSS), DOI 10.1109/HICSS.2014.176. `topic-competition-agenda-setting-timeline-radial` — Xu et al. 2013 (IEEE TVCG, InfoVis), DOI 10.1109/TVCG.2013.221. (ThemeRiver itself is prior work cited within the cards.)

**When to use / When NOT to use:**
- *Use when:* tracking attention shares of entities/topics/classes over a fixed window; comparing a categorical facet across time (language, source, sentiment); showing co-evolving relations between two families (topics × actor groups) in one composite; monitoring coarse polarity shifts in fast streams.
- *Avoid when:* fine-grained quantitative reading is needed (band areas are imprecise — use the Pattern 1 tables); static retrospective pattern discovery (small multiples outperform animation per Robertson et al., cited in Calderon); bands number in the dozens+ (stacking becomes mud — filter by threshold first); hierarchical split/merge topology is the question (Pattern 8 upgrades the lineage); noisy live streams with fixed-window channels (Pattern 3 is the stream-native variant).

**Data prerequisites:** documents with TIMESTAMPS (mandatory) + a band-defining field (entity id, sentiment class, topic label) + optional facet field (language/source) for hue. Aggregation granularity must match the stream rate (daily for news; 5-second buckets for crisis tweets — Calderon: ~450 tweets/min, 12,000 annotated tweets/30 min). Timezone: fix one; the source streams are single-timezone snapshots.

**NLP preprocessing pipeline:**
1. Band assignment: entities via upstream NER (Krstajic2010 consumes an entity-annotated stream: entity id, type, count, position, name + NAME VARIANT — variants fragment nodes, a known data-quality issue to surface); sentiment via an affective analyzer producing ORDINAL values, not nominal ones (Calderon: SentiStrength gives positive+negative magnitudes 1–5; single ordinal value = sum → 9 categories −4..+4, e.g. (−4,+2) → −2); topics via Pattern 1 keyword sets or reference 02 models.
2. Time-bin counts per band; normalize to per-bin SHARES for a stable overview (Krstajic2010: shares preferred; absolute mode available and reveals artifacts like weekend dips).
3. Threshold-filter bands: show only entities exceeding a minimum daily-mentions level (>20 mentions/day in the source) so the view stays readable.
4. Two-channel aggregate encoding (Krstajic2010): HUE = the categorical facet you compare across (language: violet=English, green=German); SATURATION = the integral facet (total mentions over the whole period) — perennial vs transient prominence becomes pre-attentive (highly saturated streams = perennial celebrities).
5. Direct LABELS AT PEAKS: place text labels at each stream's peak when its share exceeds a threshold (label-at-peak beats legend lookup for burst streams: Hillary Clinton early August; Ted Kennedy in the final week of August — his death date).
6. Common-Fate markers (Calderon): one blob per band at the rightmost contour position, moving with the stream — a pop-out attention target for polarity-shift detection (turning positive/negative, neutralizing, polarizing); participants followed dots then verified against area changes.
7. Model-driven variant (Xu2013): when a formal domain model exists (agenda-setting competition equations), let MODEL QUANTITIES drive the encoding, not raw counts: layer height ∝ competitiveness (semipartial correlation sr² — chosen as a conservative, additive, normalized effect size), color intensity ∝ saliency (topic-tweet share of ALL tweets — decoupled from height: a topic can be big-but-ignored). Estimate per moving window (two-week windows stepping one week; OLS + stepwise regression; validate R² 0.95–0.99, Durbin-Watson ≈2). Actor threads: width = group's contributed competitiveness, presence gated by a threshold on adjacent intervals (no flicker); bundling = groups jointly driving a topic, separation = divergence; transition lines = dashed with DOT DENSITY ∝ focus-shift strength estimated by a k×k stochastic transition matrix per group per interval (constrained least squares/QP: rows sum to 1, entries ≥0; diagonal≈1 = stable focus).
8. Layout: order layers by variance (least-changing centered — Byron & Wattenberg); wiggle-minimize the baseline; greedy per-segment thread ordering inserting transition-heavy threads first with crossing minimization.

**Visual encoding specification:**
- *X:* time (left→right; for live monitoring the right edge = present with old data discarded — Calderon). *Y:* stacked band position; band thickness = count or share per bin.
- *Color:* hue = categorical facet (language/source/group); saturation = period total (Krstajic2010); intensity = saliency (Xu2013); diverging warm↔cool for ordinal sentiment (Calderon: warm orange = positive, cold blue = negative — temperature/distress metaphor requested by practitioners; RED AVOIDED despite danger association; ColorBrewer scale within families).
- *Glyphs:* blobs at contours (Common Fate); threads inside layers; dashed transition stitches; tree-ring-free (that's Pattern 6).
- *Details-on-demand (Xu2013):* selecting a time interval opens a RADIAL pairwise view (topics on a circle; edge width = competition strength; COLOR-GRADIENT DIRECTION = recruitment direction; node size = competitiveness; node color intensity = saliency; per-node pie charts of group contributions — notation deliberately extends the field's textbook diagram), plus a TIME-AWARE TF-IDF word cloud (each time range = one document, so time-local terms rank higher), per-keyword SPARKLINES across the whole range (hover), raw tweet lists, and PINNABLE clouds for side-by-side before/after comparison.
- Legend needs: facet hue key, saturation meaning, thread colors, transition-line semantics; Xu2013's experts explicitly requested legends — model-derived measures need explanation.

**Interaction & exploration mechanics:** scan labeled streams → select entity (click/text search) → cross-facet comparison view reusing hue semantics (Obama English vs German timelines side by side) → drill to source articles. For the composite: overview → spot pattern (thread thickening, bundling, transition line, color shift) → FORM HYPOTHESIS → radial view + word cloud(s) → sparkline → raw tweets → validate/refute → pin clouds. Progressive disclosure (expert-driven): start ThemeRiver-only; reveal threads on request. Always offer the no-time (ungrouped) baseline alongside.

**Scale limits & anti-patterns:** bands beyond ~15–20 stack into illegibility (threshold-filter); no numeric axes — comparative reading only; animation-dependent readings fail in static/print contexts (and Calderon's measured accuracy was LOW overall, <18%, with the animation condition NOT significant p>0.05 but a significant learning effect T2→T3 p=0.007 — keyboard-control mapping difficulty confounded results); Xu2013's model assumes COMPETITION only (cooperation unmodeled), expert-defined topics/groups, offline batch, fixed four-hour granularity; six topics demonstrated — layer/thread limits at higher counts unexplored.

**Modern implementation stack:** matplotlib `stackplot(baseline='wiggle')` or D3 `d3.stack().offset(d3.stackOffsetWiggle)` for the canonical streamgraph; Plotly stacked areas (no wiggle baseline natively — use matplotlib/D3 when the wiggle matters); Plotly for the radial pairwise view (polar scatter + custom gradient edges) and pinnable clouds. Sentiment: `vaderSentiment`/`transformers` per item, aggregated to ordinal bins per the 9-category construction; the MIXED-VALENCE trap (Pattern 3's gradient rule) applies here too — never average opposing extremes into a neutral color. Change-point reading on band series: `ruptures`. Entity streams: modern NER (`spaCy`, `flair`) with entity linking to fight the name-variant fragmentation the source surfaced.

**Gotchas & validation:** shares vs absolute counts answer different questions — offer both; cross-validate network edges against the timeline (Krstajic2010's Michelle Obama↔Lula edge was explained by their synchronized Olympics-bid mentions — the edge→timeline→story confirmation loop); same overview pattern can have DIFFERENT textual causes at different times (Xu2013's horse-race: Bain Capital news vs polls) — never conclude causation from a shape alone; validate model-driven encodings quantitatively (R², standard error, Durbin-Watson) before trusting the visual.

---

## Pattern 3: Shape-Strip Topic Pulse Trace (Stor-e-Motion)

**Visual idiom:** "A pulse trace of a topic" — each fixed-size time window of a topic channel renders as ONE ROUNDED RECTANGLE appended left-to-right (continuous time, original sequence preserved, width constant so time is never double-encoded); three questions bind to three encodings on one shape strip: HOW LOUD (height), HOW IT FEELS (fill color), WHAT ABOUT (episode tag list). Reading a channel left-to-right reads the topic's biography.

**Evidence:** `stor-e-motion-shape-based-topic-evolution-tracking` — Weiler et al. 2015 (IVAPP), DOI 10.5220/0005292900290039. Case studies: Boston bombing (20M tuples), papal election (19.5M), Dark Knight Rises premiere (12.8M), Harry Potter series (non-stream generality proof).

**When to use / When NOT to use:**
- *Use when:* monitoring user-defined topics in continuous text streams (social media, news wires, chat, text logs); you need simultaneous volume + sentiment + context tracking with REAL-TIME topic addition; crisis situational awareness where anomaly signatures matter; exploring narrative structure of long texts chapter-by-chapter (same engine, chapter windows).
- *Avoid when:* exact event detection accuracy is required (tracking/overview tool); multilingual streams without a per-language sentiment pipeline (source library is English-only); extremely high channel counts on weak hardware (per-channel stream cost: 1 channel/24h ≈ 15 min, 4 channels ≈ 23 min on i3/8GB — near-real-time, not instantaneous); fine-grained temporal zoom (fixed window size, no multi-resolution); precise quantitative readings (shapes are comparative; tooltips absent in the described design); slow streams where a line chart + word clouds suffice.

**Data prerequisites:** streaming tuples {id, timestamp, content, optional coordinates} pre-filtered by language; OR batch text with a natural window field (chapters). Channel definitions: keyword (AND/OR), geographic (center+radius), mixed — composable via logical predicates. Episode = predefined number of consecutive windows (e.g., 60 minutes or 5 chapters).

**NLP preprocessing pipeline:**
1. Implement the pipeline as a QUERY DAG over a stream processor: source → σ selection (keyword/geographic predicates) → π projection → derive(f) operators appending attributes (f_terms: tokenize; f_sentiment: sentiment scoring −4..+4) → σ on terms (drop stopwords + noise) → ω tumbling windows (time-based or chapter-based) → aggregation per window → sink. New topic channels = new query plans, no re-architecture.
2. IMPORTANCE (height): IDF-flavored normalization — height = (log(n/1) − log(n/m)) · (maxHeight / log(n/1)), n = tuples in window, m = tuples in channel — makes heights comparable across channels with different overall volumes. Static window → width fixed (2px, or 12px when space allows), maxHeight 120px.
3. EMOTION (color): per-text sentiment (Sentry-style, −4..+4) → red = negative / yellow = neutral / green = positive; 0.1-step DARKNESS gradations for intensity; MIXED-POLARITY WINDOWS get a LINEAR GRADIENT FILL whose color stops sit at the exact positive/negative percentages (a 40%/40% window literally shows both colors in proportion). THE KEY RULE: encode mixed sentiment as a proportional gradient, NEVER as an average — averaging extreme+extreme yields falsely neutral yellow, the most dangerous sentiment-aggregation trap.
4. STORY (episode tag list): tokenize window contents → remove English stopwords → remove noise terms (too short, too long, repeated-character, vowel-less — stream-appropriate heuristics, no lemmatics) → REMOVE THE CHANNEL'S OWN DEFINITION TERMS (self-mention bias) → re-weight: NEW terms × average frequency of previous-window terms; RECURRING terms × their increasing factor (deliberate recency/salience bias favoring emergence and growth) → top-5 terms per episode.
5. Channels can be BORN FROM THE VISUALIZATION: clicking an episode term spawns a new channel (the "activator" pattern); definitions can be extended/restricted/combined mid-stream (live surgery — e.g., Kill channel broadened to kill/death/died/killed/dead).

**Visual encoding specification:**
- *Height:* IDF-normalized window volume; *width:* constant (no data); *x-position:* pure time; *fill:* sentiment ramp + darkness + proportional gradients; *tag list:* top-5 influence-weighted terms per episode, terms double as activators.
- *Detail view:* per-term message list, chronological, EACH ITEM TINTED WITH ITS OWN SENTIMENT COLOR (red/green backgrounds) — the Boston Copley example shows pre-event green/yellow posts flipping to red after "Explosion at copley" at 20:50:59; color redundancy lets the eye find the rupture instantly; include hyperlinks to external evidence.
- *Multi-channel layout:* channels stacked vertically (one row each) — juxtaposed rows make DELAYS and DIVERGENCES visible (Argentina's papal-election burst one hour later; Dark Knight sentiment-only vs Denver volume+sentiment).
- *Legend:* per-channel vertical color bar mapping sentiment to hue/darkness.

**Interaction & exploration mechanics:** core loop: watch evolution → notice anomaly → read episode tag list → click a term → NEW CHANNEL spawns → new channel reveals next terms → repeat (Boston → Marathon → Explosion; Overall → harry → hagrid/hermione/kill → dobby → hogwarts → horcrux — narrative discovery: Horcruxes exist only in LATE books, Dobby's death-colored shapes). Anomaly-reading heuristics: (a) frequency burst + negative sentiment = event; (b) negative sentiment rising WITHOUT volume rise = subtle trouble signal; (c) sentiment FLIP inside a detail view at a timestamp = rupture moment; (d) channel-to-channel TIME OFFSET = propagation delay; (e) uneven topic distribution across a narrative = structural story information. Paired channels (Boston(Geo) vs Boston(keyword)) separate "happening there" from "talked about" — a template.

**Scale limits & anti-patterns:** per-channel processing cost is linear and significant; English-only sentiment; crude noise heuristics (no lemmatization/NER); top-5 terms may miss context; no zooming (fixed window granularity); no automatic event detection (channels are human-seeded); case-study validation only, no user study; 10% stream sampling makes geotagged-volume estimates relative.

**Modern implementation stack:** stream processing: Kafka/Redis Streams consumers or `pandas` batch windows for retrospective analysis; sentiment: `vaderSentiment` (fast) or `transformers` (accurate) scored per tuple, window emotion = distribution (keep per-item scores for the gradient fill — do NOT pre-average); the shape strip renders easily in matplotlib (rounded rectangles via `FancyBboxPatch`) or D3/SVG for interactivity (activator clicks); episode terms via `Counter` with the recency weighting above; the whole channel system maps to a DAG of pandas operations for offline corpora (Harry Potter mode = `groupby(chapter)`).

**Gotchas & validation:** never average opposing sentiments into one color; remove channel-definition terms from story lists or they dominate; validate anomaly signatures against known event days across domains (the source did: bombing, election, premiere, fiction); report honest per-channel performance costs; the gradient-fill rule generalizes to ANY mixed-category temporal encoding (see reference 05 for sentiment aggregations).

---

## Pattern 4: Falling-Block Keyword Stream + Thread Arcs

**Visual idiom:** "News flow" in three vertically separated zones: (1) animated falling blocks — one per in-document keyword — descending into chronological bar columns (bar height accumulates when hit by a block); (2) classic bar chart with stacked per-source segments, switchably colored by source (brand colors) or sentiment (red→black / green→black diverging interpolation); (3) on-demand thread arcs BELOW the bars connecting co-occurring terms (lighter = weaker co-occurrence), shown only for hovered/selected bars to avoid occlusion.

**Evidence:** `falling-bars-threadarcs-news-flow` — Braşoveanu, Hubmann-Haidvogel & Scharl 2012 (ACM hypertext), DOI 10.1145/2254556.2254655.

**When to use / When NOT to use:**
- *Use when:* monitoring a live or recent MULTI-SOURCE social/news stream for topic emergence/decay AND term relations in one compact widget; embedding temporal monitoring into a larger coordinated-view dashboard; when provenance (which source) matters via stacked segments.
- *Avoid when:* precise quantitative reading of bar heights is needed (no numeric axes); static/print contexts (animation-dependent); single-source data (falling blocks add noise without provenance value); you need sentiment-aware search or aspect mining (reference 05).

**Data prerequisites:** timestamped documents from ≥1 source (demo: Twitter/Facebook/YouTube) with extractable per-document keywords; a rolling window of the top-N terms (source: ~100 most important words over the last 30 days). Timestamps mandatory; bin = bar column (chronological, start→current labeled).

**NLP preprocessing pipeline:**
1. Extract per-document keywords; maintain a rolling window (e.g., 30 days) of top-N terms by importance.
2. Bin term counts over time into bar columns; bar height accumulates as new documents arrive.
3. Animate falling blocks (one per in-document keyword) from the top into their target column; fade blocks near the bar top; brief highlight + speed reduction when a block hits its bar.
4. Build TWO co-occurrence matrices: within-document (drives falling blocks) and cross-document (drives arcs; value = co-occurrence count).
5. Per-keyword average sentiment score and per-keyword per-source frequency counts for the color modes.
6. Render arcs only for hovered/selected bars, lightness ∝ co-occurrence strength; cap arc height/radius so arcs stay fully visible within the viewport.

**Visual encoding specification:**
- *X:* time (bar columns chronological); *Y:* keyword frequency (bar height); falling blocks descend toward their column.
- *Color:* three switchable encodings — (1) source (brand colors per network, stacked segments = per-source contribution within one bar); (2) sentiment (red→black negative, green→black positive, from per-keyword average); (3) arc shading (lighter = lower co-occurrence value). Optionally mirror the active color mode onto falling blocks.
- *Links:* thread arcs connect bars of co-occurring terms — BELOW the bars (not above message nodes); opacity/brightness = strength.
- Legend needs: color-mode indicator; tooltip carries per-keyword metrics (source example: "ideas | hits: 7 | sentiment: 0.71").

**Interaction & exploration mechanics:** hover STOPS the animation, highlights connected terms, reveals simplified arc threads + tooltip; document list area shows recent source titles. Operators: animation start/stop + variable speed; switchable color schemes (source vs sentiment); swappable datasets/brands on the fly; JSON API to feed search results; integration with time-selection controls of a coordinated-views portal.

**Scale limits & anti-patterns:** must compute in real time for large streams; SVG lacks z-order and large block counts clip arcs (mitigate by limiting arc height); keep the document area to titles only; the three-zone layout constrains total information density; arcs only on demand (never all-at-once — occlusion).

**Modern implementation stack:** D3.js is the source's own recommendation (HTML/CSS/SVG fast transitions + built-in interaction) and remains the right tool: `d3.transition` for falling blocks, `d3.linkVertical`/arcs for threads, a JSON endpoint for live feeds. Static/Python equivalents: Plotly stacked bars + hover templates; co-occurrence via `scripts/vis_data_prep.py cooc --scope cross-document`; sentiment colors per reference 05's diverging rules. For widget embedding: Plotly Dash or an Observable Plot cell.

**Gotchas & validation:** cap visible arcs; state the rolling-window length and top-N choice; verify arc weights against the edge table; remember this idiom shows RELATIONS only among the top-N keywords — long-tail terms never appear.

---

## Pattern 5: Decluttered Dense Event Timelines (CloudLines & Relaxed Timelines)

**Visual idiom:** two sibling solutions to "thousands of timestamped events in limited space, recent items dominant": (a) CLOUDLINES — one thin row per series, every event a small circle on a LOGARITHMICALLY DISTORTED time axis (recent data gets room, past compresses into visual clusters), each circle's SIZE and OPACITY both modulated by importance = exponential age decay × local kernel-density score, with an age-dependent cut-off truncating noise; plus an undistorted magnifying lens; (b) RELAXED TIMELINES — one horizontal bar per stream subdivided into FIXED global time intervals that SPACE-FILL with all events of that interval (many co-occurring events shrink rectangle widths; absolute time sacrificed for guaranteed locality of changes), score-based eviction capping events per interval, embedded in a zoomable UI.

**Evidence:** `cloudlines-compact-event-episode-displays` — Krstajić, Bertini & Keim 2011 (IEEE TVCG, EuroVis), DOI 10.1109/TVCG.2011.179 (117,000 news events, 16 politicians, one month; Egypt/Libya crises, Alliot-Marie resignation, Guttenberg plagiarism all pop out as visible cloud bands, plus the afternoon publishing "pulse"). `relaxed-event-timeline-realtime-streams` — Fischer, Mansmann & Keim 2012 (SAC), no DOI in records (syslog streams: >100M events, peaks 425,000 events/hour).

**When to use / When NOT to use:**
- *Use when:* monitoring multiple event streams over long windows (news entities, social mentions, financial ticks, system logs, incidents) where recency dominates relevance; episode/burst detection WITHOUT committing to a burst model (data shapes vary too much — visual inspection beats burst-detection models here); tight screen space; analysts must occasionally read individual items' content; live monitoring interleaved with historical exploration.
- *Avoid when:* precise quantitative reading per timestamp (use a conventional chart + brushing); equidistant measurement series with equal item importance (decay/density priors misfire); true real-time incremental rendering mandatory and online density estimation unavailable (CloudLines re-computes KDE at intervals); fewer than ~5 series and a short window (plain multi-line charts are clearer); exact per-event timestamps matter VISUALLY (log distortion sacrifices linearity — compensate with the lens; Relaxed Timelines lose absolute time entirely — consult tooltips).

**Data prerequisites:** event = (timestamp, series id, metadata: url/title/etc.); NLP happens UPSTREAM (entity extraction) — the visualization side needs only the triple. Demo scales: 117K events/16 series/month; 425K events/hour. Granularity: fixed windows for CloudLines (density recomputed at user-set intervals); global interval scale (minute/hour/day) selectable for Relaxed Timelines.

**NLP preprocessing pipeline (CloudLines variant):**
1. X axis: logarithmic time distortion — recent data gets proportionally more pixels; smooth transition (vs hard space partitioning). Naive linear math motivates it: 1 month at 5px/event on 1200px = 240 events; transparency tricks reach 120k items but make inspection meaningless.
2. Importance: imp(e) = f(t) × g(d(t)); f(t) = f(0)·e^(−t/τ) exponential age decay (τ = mean lifetime); g = Ymax · d_i(t)/Dmax(t), Gaussian KDE density at the event's position normalized by window max — recomputed at intervals with smooth animated transitions.
3. DUAL CHANNEL MAPPING: importance → BOTH size AND opacity (opacity alone saturates too fast and hides fine structure in dense areas; the step figure shows raw → opacity-only → opacity+size, episodes readable only in the last).
4. Cut-off function: item visible iff density d > cutoff(t), cutoff(x) = Dmax(t)/Xmax · log(Xmax/Tmax · t) — threshold RISES with age, so the compressed past retains only strong episodes (simultaneously noise removal, saliency prior, performance optimization). CONCAVE functions (log, sqrt) empirically beat convex ones (exponential, quadratic).
5. Normalization toggle: per-series peak (compare episode SHAPES) vs global peak (compare absolute VOLUMES).
6. Overlap shortcut: events closer than ε merge into one summed-opacity glyph (tunable information loss).
7. Lens: Elastic Presentation Framework parameters (focus width f, magnification m, drop-off df); TWO variants — linear and exponential magnification tailored for log-distorted content; KEY: focus region rendered UNDISTORTED with smooth connecting transitions, otherwise distortion and magnification fight each other.

**NLP preprocessing pipeline (Relaxed Timelines variant):**
1. Pipeline architecture: Event Service (parse/enrich/forward: geo-IP by address, rule-based enrichment) → distributed elastic Analyzers (multithreaded, subscribing to a JMS-style message broker — implicit load balancing, each event to exactly one consumer) → pluggable Visualizers. The UI never blocks ingestion.
2. Anomaly scores from incremental counters per event type/pattern (weighted averages, recency windows — never query the DB on the interaction path), event type, and user-defined rules created inside the Visualizer UI.
3. Relaxed Timeline layout: fixed global intervals per stream row; space-fill all events of an interval; widths shrink on co-occurrence; max events-per-interval cap evicts LOWEST-SCORE events so peaks stay readable; semantic zoom restores detail; fixed intervals guarantee incremental appends only affect neighbors (LOCALITY OF CHANGES — new events never reshuffle the view).
4. Four design criteria (reusable for ANY streaming visualization): interactive exploration coexisting with incoming data; real-time updatability (incremental append only); locality of changes; preservation of temporal context.

**Visual encoding specification:**
- *CloudLines:* X = distorted time (recent right); Y = series identity (fixed rows); circles at MINIMUM INTERACTION SIZE so every event stays clickable; HUE = series identity via a qualitative ColorBrewer-derived 11-color map repeated cyclically — SAFE because row positions are fixed (hue disambiguates series, not position); OPACITY + SIZE = importance; simultaneous-timestamp events share position but differ in opacity (multiplicity visible).
- *Relaxed Timelines:* X = relaxed time (fixed global intervals, relative order; right-most = most recent); Y = one row per stream (switchable grouping: server vs category, e.g., process names); rectangle color = anomaly/importance score via user-definable colormap (default green→yellow→red, colorblind-optimized alternatives included); selection highlight = qualitative colormap; symmetric lines/boxes connect same-type events ACROSS all timelines (pattern tracing); rectangular map selection retrieves the underlying raw event table.
- *Complementary views (Fischer):* event list table (score/timestamp/message columns, search, export); real-time geographic map (34,000 geocoded logins); tag cloud of current-stream keywords; event-details view with HISTORICAL OCCURRENCE GRAPH of that event type.

**Interaction & exploration mechanics:** CloudLines: scan for dark/large clouds → drag lens onto a cloud (undistorted, de-overlapped) → click circles for article metadata; monitoring mode: 24h window where newest events are immediately interactive (log distortion already gives them space); operators: lens config, density recomputation interval, normalization toggle, series sorting by popularity, static vs dynamic mode (append at fixed coordinates vs items sliding past→present). Relaxed Timelines: morning routine (load history → auto-enrich → start live connector); monitor score-colored bursts → ad-hoc substring search highlighting matches with connecting lines across all streams → spot suspicious patterns (2am email requests; late-night publickey logins + file transfers) → select event → details view with historical occurrence graph judges relevance immediately; score-threshold slider + filters with counts; live/pause toggle; FEEDBACK LOOP: attach comment + scoring modifier to any event, written back to the analyzers' rule base — human insight becomes machine knowledge for everyone.

**Scale limits & anti-patterns:** CloudLines: KDE tail problem (newest events undersmoothed — boundary bias); offline density re-computation, not incremental (online KDE = future work); alpha-blending overplotting grows with circle size; no formal user study; single view (no linked secondary views). Relaxed Timelines: rectangles become invisible at extreme density (cap+eviction and semantic zoom mitigate); absolute timestamps lost; burst/anomaly detection still basic (frequency/uniqueness + rules); no controlled user study.

**Modern implementation stack:** CloudLines: log x-axis is native in Plotly (`px.scatter` with `log_x` — but the SMOOTH distortion with recent-emphasis is custom: map t → log-scaled pixel position manually); KDE via `sklearn.kernel_density` or `scipy.gaussian_kde`; age-decay importance = a few lines of NumPy; the lens = Plotly rangeslider/box-select + re-render of the undistorted slice, or D3 focus+context. Relaxed Timelines: pandas `dt.floor(interval)` binning + per-bin score-sorted eviction (`groupby.tail(n)`); rectangles via Plotly `go.Bar`/shapes or D3; streaming architecture today = Kafka/Redis Streams consumer groups + Dash/Streamlit front-end; geo-IP via `geoip2`.

**Gotchas & validation:** keep circles at minimum interaction size; use the concave cut-off (log/sqrt), not convex; offer both normalization modes (different questions); for Relaxed Timelines always provide tooltips/details for absolute time; the dual size+opacity mapping is what makes dense clouds readable — do not drop either channel.

---

## Pattern 6: Burst Detection + Time-Sliced Networks (CiteSpace Pattern)

**Visual idiom:** a panoramic network of MERGED time-slice snapshots: heterogeneous multipartite graph (burst terms × articles; links = co-occurring terms, co-cited articles, term→article "cites") laid out in TIME ZONES (X clamped to chronological strips, Y free — threads stretch over time); nodes wear CITATION TREE-RING glyphs (concentric rings: hue = time slice, thickness = citation count in that slice); high-betweenness pivotal points get a preattentive PURPLE RING highlight.

**Evidence:** `time-sliced-cocitation-burst-network` — Chen 2006, "CiteSpace II" (JASIST; no DOI in source records). Demo: 23-year K-T debate corpus; 1,776-record corpus → 335-node hybrid network in 8 s (concurrent Pathfinder).

**When to use / When NOT to use:**
- *Use when:* you have a citation corpus (Web of Science, PubMed, or similar) and need to detect how a field's research fronts EMERGE, merge, split, or die around triggering events; you must reduce a huge network to a few interpretable PIVOTAL nodes; you want temporal thread narratives rather than a static topic map.
- *Avoid when:* no citation/reference structure exists; the corpus is too small for meaningful network statistics; precise quantitative frequency reading is required (network views are qualitative); you need real-time streaming detection rather than retrospective slice analysis (Pattern 5 covers live monitoring).

**Data prerequisites:** bibliographic records + cited references; research-front terms extracted as n-grams (1–4 words) from titles/abstracts/descriptors/identifiers; a time interval splittable into equal slices (source: 23 years → twelve 2-year slices). Burst detection needs ENOUGH SLICES to see growth rates.

**NLP preprocessing pipeline:**
1. Define the domain with the broadest possible term; retrieve records with titles, abstracts, cited references.
2. Extract n-grams (1–4 words) per time slice; run KLEINBERG BURST DETECTION on each term's frequency time series — sharp frequency growth rate = research front, isolated regardless of host-article citation counts (timeliness). The model: exponential per-state gap distributions extended to an infinite-state bursty HMM; dynamic-programming minimization of cost C(q|g) = Σ τ(i_t, i_{t+1}) + Σ −ln f_{i_t}(g_t) with f_i(g) = α_i·e^(−α_i·g) — implement the ~50-line DP directly (no mainstream maintained package; the card's formulas are complete).
3. Split the interval into equal slices; per slice apply thresholds on citation count c, co-citation count cc, co-citation coefficient ccv — specified on earliest/middle/last slices, LINEARLY INTERPOLATED for intermediate slices.
4. Build the heterogeneous network; prune each slice and MERGE slices via vertex union + triangle-inequality-safe edges — PATHFINDER NETWORK SCALING (superior to MST for preserving chronological growth); run concurrently for speed.
5. Compute BETWEENNESS CENTRALITY (percentage of shortest paths through a node) → pivotal/turning points bridging clusters → preattentive highlight instead of brute-force visual scanning.
6. Label clusters with BURST TERMS (foreground = emerging trend) rather than plain word profiles (background = persistent theme); optionally use ranked domain vocabularies (PubMed MeSH) for selected regions.
7. Follow the nine-step workflow ending in EXPERT VERIFICATION of pivotal points (citation-passage inspection; cognitive-load reduction: work on a small subset, then focus NLP/summarization on pivotal nodes only).

**Visual encoding specification:**
- *Time-zone layout:* X = chronological strips (research front points back to intellectual base); Y free, driven by cross-zone connections (modified spring embedder).
- *Color:* tree-ring hue = time slice of citations (recent cluster rings red = cited 2003-04); thread/link color groups specialties (green K-T debate thread, yellow Late-Frasnian, orange evolving Permian); node hue gradient blue→orange signals thematic transition across clusters.
- *Size:* tree-ring thickness ∝ citations in that slice; edge weight ∝ co-citation strength; center number = total citations over the whole interval.
- *Glyphs:* tree-rings as node glyphs (details-on-demand citation history); purple ring = high betweenness.
- *Links:* three typed link kinds; between-cluster links treated as WEAK TIES / structural holes carrying transition semantics.

**Interaction & exploration mechanics:** merged panoramic network shows whole-domain evolution; time-zone view exposes decade-long thread continuity (rise + disappearance readable as color groups stretched across zones); cluster selection → matched records → MeSH-ranked labels; corner number per rectangle = article count of selected region. Operators: control display of visual attributes/labels/layout; inspect per-node tree-rings; mark pivotal points and verify with domain experts; switch among four configurations (merged co-citation, merged Pathfinder-pruned, hybrid term-article, time-zone hybrid).

**Scale limits & anti-patterns:** Pathfinder scaling is asymptotically expensive (concurrent implementation mitigates: 8 s on a 2006-era laptop for 335 nodes); real-world co-citation networks have too many links — pruning is MANDATORY; interpretation still requires domain experts; burst detection starves with too few slices.

**Modern implementation stack:** `networkx` for the merged graph (typed MultiDiGraph), `networkx.betweenness_centrality`; Pathfinder via minimum-path-consistency implementations (or MST as a documented weaker fallback); burst detection via the Kleinberg DP (NumPy); time-zone layout = column-constrained force layout (`networkx.spring_layout` with X clamped per slice, or a simple column layout); tree-ring glyphs = concentric `matplotlib` circles or Plotly scatter layers; concurrent pruning via `joblib`. For non-citation corpora, replace co-citation edges with co-occurrence edges from `scripts/vis_data_prep.py cooc` sliced by `dt.to_period`.

**Gotchas & validation:** interpolate slice thresholds linearly (don't hand-tune every slice); highlight betweenness rather than scanning; verify pivotal points by reading citation passages; remember burst terms label the FOREGROUND (emerging) — persistent themes need the word-profile background view.

---

## Pattern 7: Socially-Bounded Event Detection & Hierarchy

**Visual idiom:** events as SOLIDS in a three-dimensional space — each event occupies a position defined by its three coordinates (content topic, time interval, social community); the event hierarchy is the lattice of nested/related solids; navigation = moving along one dimension at a time. Every event labeled by its top-5 DISCRIMINATIVE TF-IDF terms (the cheap, universally reusable event annotation).

**Evidence:** `social-text-streams-multidimensional-event-detection` — Zhao & Mitra 2007 (ICWSM; no DOI in records). Enron corpus: 619,446 messages, 158 users.

**When to use / When NOT to use:**
- *Use when:* mining event structure from streams with RICH ACTOR METADATA (email, mailing lists, forums, internal communication); the same keywords recur across distinct episodes/communities and must be separated (different communities discussing one topic with different purposes at the same time); multi-granularity event navigation (composite ↔ basic) and relational summarization are required.
- *Avoid when:* no actor metadata exists (plain topic/event detection suffices); real-time low-latency detection is required (batch multi-stage pipeline); benchmarked detection accuracy is the acceptance criterion (the source provides none — qualitative keyword tables only); the 3D visualization is meant as a finished product (conceptual description only — budget for real rendering, legends, evaluation); events are better modeled as diffusion networks (this framework detects BOUNDED events, not propagation paths).

**Data prerequisites:** the stream as triples ⟨(p₁,t₁,s₁),…⟩ — text piece, timestamp, ordered actor pair (sender/initiator, recipient/commenter); actors identified by electronic IDs. Note the email-specific asymmetry: broadcast streams (blogs) need rethought actor semantics (author/reader). Scale demonstrated: Enron (619K messages, 158 users, ~757 messages/user).

**NLP preprocessing pipeline — three improving stages, each fixing the previous one's failure mode:**
1. CONTENT: TF-IDF word vectors → pairwise cosine similarity → corpus graph (nodes = pieces, edges = similarity) → NORMALIZED graph-cut partitioning (minimize Σ_r cut(P_r, P−P_r) / Σ intra-partition similarity — the normalization makes the criterion scale-free) applied recursively → TOPIC HIERARCHY.
2. TEMPORAL: within each topic, order pieces by time → gap sequence → INFINITE-STATE HIDDEN MODEL burst segmentation (Kleinberg's exponential-gap model; DP minimization) → temporal segments = candidate sub-events; the NUMBER OF EVENTS PER TOPIC EMERGES from the traffic pattern (never preset k). Demo: year-2000 week 34–38 "dalla/mail/california/sierra/resourc" vs week 42–46 "exert/sonat/utilit/summari/hear" — keyword-sharing topic split into distinct aspects with distinct windows.
3. SOCIAL: multi-graph over addresses (parallel edges per pair; each edge bundles one temporal event's communication, attributed with event + timestamp) → node vectors = events weighted by frequency × INVERTED ACTOR FREQUENCY (an IR-style tf-idf transfer from text to social graphs — ubiquitous participants count less toward community identity) → cosine similarity → EVENT-INDEPENDENT communities; per temporal event → EVENT-DEPENDENT participant communities (membership changes over time — keep BOTH notions).
4. EVENT ASSEMBLY: BASIC EVENT = (topic T_M, interval ω_M, actor set S_M) where all pieces are semantically coherent to T, consecutive timestamps fall within gap-bounded ω, and ALL participating actors form a FULLY CONNECTED GRAPH via the pieces; minimality by dominance checks (no equal-or-deeper topic, no larger interval, no larger actor set). COMPOSITE EVENTS merge basics sharing ANY dimension (sibling topics, identical topic, identical actor set); ancestors necessarily have ≥ topic depth, ≥ interval, ⊇ actors — the EVENT HIERARCHY encodes inter-event relations explicitly.
5. SUMMARIZATION: label every event with top-5 discriminative TF-IDF terms; summarize RELATIONALLY (multi-context: w.r.t. parents, children, dimension-sharing siblings) — the summary's value is its position in the event lattice.

**Visual encoding specification:**
- *Content dimension:* topic-hierarchy position; top-5 keyword labels per event.
- *Temporal dimension:* interval ω (burst-segment boundaries); timeline arrangement.
- *Social dimension:* community membership / actor sets; node-link subgraph per event (the paper's Fig. 3: ~20 labeled nodes, weighted-looking edges, NO LEGEND — acknowledged ambiguity risk).
- *3D environment:* actor-centric — select a social actor → all their events rendered with the three dimension-axes; viewpoint switching (temporal/social/content) — "person first, events as context".
- *Hierarchy navigation:* parent/child exposure = multi-granularity reading (zoom out = composite keywords "California/electro/energy/power/util"; zoom in = basic event keywords).
- *Dimensional-decomposition pedagogy:* show single-dimension relation panels first (content branching / temporal co-occurrence / social propagation), then the combined grid with the focal event highlighted — a clean teaching device for why three dimensions need composite display.

**Interaction & exploration mechanics:** actor-centric drill-down; granularity traversal (composite ↔ basic); multi-context summarization; cross-dimension discrimination in practice (two communities on one keyword → distinct events; multiple events per window → separated; content-similar but socially disconnected → distinguished — "the same word" no longer forces one event).

**Scale limits & anti-patterns:** full-actor-connectivity may fragment large diffuse discussions (or miss events with peripheral participants); no benchmarked metrics vs baselines (the claim that content-only communities misrepresent communication "deserves a metric"); 3D visualization described conceptually — no usability evidence; email-specific actor semantics need rethinking for broadcast; keyword labels can be cryptic for non-experts.

**Modern implementation stack:** topic hierarchy via recursive spectral/bisecting clustering (`sklearn.cluster.BisectingKMeans`, or normalized-cut via `scipy.sparse.csgraph`); burst segmentation via the Kleinberg DP (Pattern 6); actor multi-graph via `networkx.MultiDiGraph` with attributed parallel edges; community detection via `networkx.algorithms.community` (greedy modularity/Louvain — `python-louvain`) on the tf-idf-weighted event vectors; hierarchy + keyword tables in pandas; render the actor-centric view as a 2.5D Plotly scene or, more practically, as three coordinated 2D panels (the decomposition pedagogy) — always ADD THE LEGENDS THE SOURCE LACKS.

**Gotchas & validation:** evaluate extraction levels with KEYWORD TABLES per level (basic / temporal-improved / composite) showing decreasing granularity — a fast, communicable format when benchmarks are unavailable; benchmark against single-dimension baselines (content-only) when reusing; keep both community notions; enforce hierarchy monotonicity.

---

## Pattern 8: Hierarchical Topic River with Sedimentation (TopicStream)

**Visual idiom:** "A river of sediment" — time flows left→right partitioned into FOUR DENSITY REGIONS with different fidelity budgets: STREAMING (raw arrivals as tokens entering from the right), RIVER (recent topics as vertical bars whose horizontal offset encodes tree DEPTH, striped by document-mapping counts, with document PACKING: circles=news, squares=tweets packed front-chain-style onto a selected stripe), STACK (older mainstream — branches removed, WHITE SPACE KEPT for continuity/traceability), ARCHIVE (fixed-width stacked bars of the oldest k steps, user-defined lookback). New documents ANIMATE AS SEDIMENTATION: k-means-derived tokens enter, suspend (shrink while drifting left under gravity + similarity-weighted attraction), settle and decay into topic bars, aggrading the stripes, which push older bars leftward.

**Evidence:** `topicstream-sedimentation-hierarchical-topic-evolution` — Liu et al. 2016 (IEEE TVCG, InfoVis), DOI 10.1109/TVCG.2015.2509990. Case datasets: "Ebola" (51K news + 7K tweets old; 156K news + 15.5M tweets new) and "Obama" (48K news; 495K news new).

**When to use / When NOT to use:**
- *Use when:* monitoring evolving HIERARCHICAL topics in high-volume streams (news+social crisis tracking, media-agenda vs public-opinion studies, brand/event tracking over months); you need both coherent historical strata and live arrival awareness; questions involve split/merge topology, agenda setting (who talked first), or correlating topics with external indicators.
- *Avoid when:* you need the full tree structure browsable (only depth offsets shown); the stream is short/low-volume (a simple Pattern 2 streamgraph suffices); topics are flat with no hierarchy (flat topic rivers); real-time sub-second updates required (batch-per-day sedimentation); users must directly edit the underlying clustering (future work in source).

**Data prerequisites:** time-stamped documents arriving in batches (daily demonstrated); an upstream mining pipeline producing a SEQUENCE of multi-branch topic trees per time window (evolutionary hierarchical clustering balancing FITNESS — tree fits current documents — and SMOOTHNESS — adjacent trees don't shift dramatically when content is similar — via Bayesian online filtering). Optional: word-embedding sentiment per article for context overlays.

**NLP preprocessing pipeline:**
1. Mine the tree sequence upstream (fitness/smoothness trade-off via Bayesian online filtering).
2. STREAMING TREE CUT: a tree cut = one node layer representing the user's topic granularity; derive each cut per incoming tree with a Dynamic Bayesian Network over adjacent cuts, likelihood-based on a-posteriori probability p(φ|T)·p(D_f|φ) (tree fit × focus fit) — replacing global-cut heuristics (RoseRiver's DOI rule); matches global-cut quality at quadratic cost in tree size (1,770 internal nodes in 66 s). Focus topics chosen by mean-shift clustering of first-level topics (topic nearest each cluster center).
3. Evaluate the mining half with explicit criteria: fitness FF = p(φ_t|T_t)·p(D_f|φ_t); smoothness via tree-mapping cost, NMI between adjacent cuts (Hungarian-optimal matching), tree distance.
4. k-means-cluster each incoming batch into TOKENS (document clusters) for scalable sedimentation (15.5M tweets demand aggregation).
5. River layout: DAG of topic bars; Sugiyama heuristic reordering per time step applied TOP-DOWN (deepest level first — siblings stay together, crossings minimized); edge routing with two intermediate points + Bézier curves where depth offsets overlap.
6. Packing math: tweets (squares, side b) approximated as circles of radius β·√2·b (1/√2 ≤ β ≤ 1 trades intersection vs gaps); front-chain circle packing; initial x by AREA mapping (align circles by area πr², divide stripe into n equal segments aligned by area; overlap gives x_i ≈ average of the three aligned segment positions).
7. Sedimentation physics: token acceleration a_k = g + Σ_i s_ik·n_i/‖p_i−p_k‖² — constant leftward gravity + attraction to settled tokens weighted by content similarity s_ik and document count n_i; tokens confined to their assigned region.

**Visual encoding specification:**
- *X:* time (four regions: archive | stack | river | streaming); within the river, horizontal offset from a time step = tree DEPTH of the cut node (deeper topic → shifted right). *Y:* topic stacking; archive = fixed-width stacked bar (height ∝ average docs/step per topic; width constant regardless of volume).
- *Color:* hue = topic identity, consistent across tokens, bars, stripes, packing marks; DARK central region of a topic bar = documents mapped to BOTH previous and next trees (persistence highlight); stripe color blends the two endpoint topics.
- *Size:* topic bar HEIGHT = document count; stripe WIDTH between bars = number of document pairs mapped between the two topics (left width = share mapping into the right bar); token size = cluster size; packing circle/square size ∝ document (uniform per item; position encodes arrival order + similarity clusters).
- *Shape:* circle = news article, SQUARE = tweet (source-type texture); rounded tokens during sedimentation.
- *Links:* stripes = evolutionary mapping (split/merge visible as branching in the river, mainstream-only in the stack); DOCUMENT LINK = word-vector similarity search draws connections from a selected document/cluster across streaming, stack, AND archive (archive auto-expands); CONTEXT OVERLAYS (dashed rectangles) attach external time series (approval rating, economic confidence, Pearson correlation with topic sentiment) above the river.

**Interaction & exploration mechanics:** watch sedimentation animate incoming batches (agenda-setting cue: speed/volume/order of arrival) → click a stripe → expands into circle/square packing (arrival order along stripe = who talked first; clustering = who's similar) → click documents for content → DOCUMENT LINK finds most-similar items across ALL time regions → compare topic sentiment against external overlays (Obama gun-control sentiment correlated with Gallup approval; Newtown Dec 14 peak; fiscal-cliff dips) → SPLIT a topic bar into subtopics to explain a correlation spike ("gun control" → presidential response vs public/Congress/NRA response). Operators: focus-node selection (cut granularity), archive depth k, collapse/expand time steps, split/merge bars, change focus, stripe→packing query, document-link search, context-overlay addition.

**Scale limits & anti-patterns:** tree structure encoded only via depth offset (no full-tree exploration); user domain knowledge cannot be injected into clustering (future work); k-means tokenization coarsens batches; quadratic streaming-cut cost bounds tree size; case studies = 2 experts, qualitative; sentiment overlay needs a per-domain classifier.

**Modern implementation stack:** per-batch topic hierarchies today: BERTopic (`BERTopic` supports hierarchical reductions) or `sklearn` AgglomerativeClustering per time window with embedding centroids; tree-cut selection = pick the level whose node a-posteriori/focus fit maximizes (implement the DBN-lite version as a greedy per-step selection when the full DP is overkill); river layout via `graphviz` Sugiyama or manual depth-offset stacking in Plotly (`go.Bar` offsets + shapes for stripes); packing via `scipy.spatial` circle packing or D3 `d3.pack`-style front-chain (the card's area-mapping formula is implementable directly); sedimentation animation = D3 transitions (Plotly animation is clunky for physics); context overlays = Plotly secondary y-axes with Pearson via `scipy.stats.pearsonr`.

**Gotchas & validation:** keep white space in the stack region (traceability is the point); dark-bar persistence highlighting must survive recoloring; validate topic↔world hypotheses with correlation metrics, not eyeballing; report mining-criteria numbers (FF, NMI) alongside the visuals.

---

## Pattern 9: Spatio-Temporal Tag Maps + Linked Cloud Cycle

**Visual idiom:** "The map is a cloud, the cloud is a map" — tag clouds GROUNDED in real geography (tag maps: font size = spatial prominence within grid cells at the current scale) paired with an aspatial tag cloud CONSTRAINED TO THE MAP'S CURRENT EXTENT, wired as a bidirectional EXPLORATORY CYCLE: geography→text selection and text→geography drill-down. Absence in one view is only interpretable when checked against the other.

**Evidence:** `interactive-tag-maps-tag-clouds-spatiotemporal-exploration` — Slingsby, Dykes, Wood & Clarke 2007 (IEEE IV), DOI 10.1109/IV.2007.71. Dataset: 1.42M go2 mobile-phone business-directory queries, one month (2005).

**When to use / When NOT to use:**
- *Use when:* exploring large logs of GEO-REFERENCED text (search queries, tags, geo-tagged photos/news, service requests) where prominence must adapt to zoom scale; fast prototype deployment from free components; hypothesis generation about spatial/temporal/textual structure (where, when, what); linked aspatial+spatial filtering over a single map.
- *Avoid when:* precise quantitative frequency reading from the map (size + culling prevent measurement — use the cloud/table for numbers); label legibility in very dense urban areas is critical without culling controls; the text has no geographic component (plain clouds/Pattern 1 suffice); reproducible publication-quality cartography is needed (browser-dependent rendering violates it); multivariate text statistics must be encoded simultaneously (only case+size+opacity explored).

**Data prerequisites:** geo-referenced text records with timestamps (1.42M queries: business name + locations + times); relational storage (MySQL in the source) for real-time viewport queries. Ordinal variables can be HIJACKED onto calendar dates (weekday mapped to consecutive dates with original clock times) to reveal cyclical behavior.

**NLP preprocessing pipeline:**
1. Store all records relationally; server-side script generates the XML/KML outputs consumed by the geo-clients.
2. SPATIAL PROMINENCE IN REAL TIME: count identical tags inside REGULAR GRID CELLS where cell width = a PROPORTION OF THE VIEWABLE MAP WIDTH (not a fixed distance) — prominence auto-rescales with zoom, making scale effects first-class; the count is ONE optimized SQL query restricted to the current viewport extent (both clients report extents) — real-time timings: <1 s at high zoom, ~10 s for a whole country on 2007 dual-core hardware ("acceptable for interactive exploration"). This replaces Jaffe et al.'s precomputed hierarchical clustering.
3. Aspatial prominence = tag usage counts (optionally time-constrained) for the extent-constrained cloud.
4. KML timestamps → geobrowser timeline for interactive date/time filtering; ordinal remapping for cyclical behavior.
5. Symbolism extras: UPPERCASE = positive deviation from expected occurrence (spatial/temporal aggregate ratios); color reserved for continuous encodings (temporal frequency, geographic extent) in refinement.
6. No NLP beyond tokenization — the pipeline is counts + geocoding + timestamps, deliberately lightweight (raw uncleaned query strings: "rstrnt", "ofc & print ctr").

**Visual encoding specification:**
- *Tag map:* font size = spatial prominence within grid cell at current scale; REDUCED opacity for the most prominent (larger) words (hierarchy in dense overlapping text); UPPERCASE = positive deviation; semi-opaque backdrop overlays so tag maps VISUALLY SYNTHESIZE with continuous data (raster density surface of top-20 aggregate prominence underneath); optional aggregation-grid layer exposing the sampling artifact; grid squares carry symbols at centers — clicking EXPANDS all contained tags (on-demand drill-down for coincident/culled items).
- *Tag cloud:* alphabetical arrangement (acknowledged limitation — semantic/frequency ordering named as upgrade); size ∝ prominence within the CURRENT FILTERED EXTENT; the cloud is the aspatial summary + selection widget for the spatial view.
- *Ancillary context:* gazetteers, street-level mapping, aerial photography, boundaries, elevation — used for VISUAL SYNTHESIS (context prompts questions the data alone doesn't).

**Interaction & exploration mechanics:** the exploratory cycle: pan/zoom (prominence recomputes at the new extent) → cloud constrained to extent updates → click tag in cloud → KML ZOOMS the map to that tag's spatial extent → inspect temporal properties → continue filtering. Discovery anecdotes (the pattern's payoff): (1) ANOMALY — 'california check cashing store' outlier → zoom → all requests at the exact same time from the same location (data-quality hypothesis generated by the view cycle); (2) RHYTHM — Friday-night filters show eating/accommodation, Saturday-daytime show finance/jobs-at-home; (3) DILUTION vs CULLING — 'starbucks' prominent in the Manhattan cloud but missing from the tag map; isolating 'starbucks'+'duane reade' showed widely distributed sources → a GEOGRAPHIC effect (spatial dilution), not a rendering artifact — THE central argument for linked views.

**Scale limits & anti-patterns:** grid-cell aggregation introduces sampling artifacts (cell size arbitrary; edge effects); national-scale recomputation ~10 s (borderline); no temporal aggregation IN the map (timeline filters only); single-variable text symbolism (case only); THIRD-PARTY TEXT CULLING IS A FIRST-ORDER HAZARD — undocumented, inconsistent across zoom/pan states, potentially biased (word length/initial letters): mitigations = randomize placement within cells (much better than cell-center), Gaussian-around-center for edge effects (trades culling for central crowding), expose the grid as a layer, provide explode-on-click, interpret static maps as samples and encourage repeated panning/zooming/regeneration; alphabetical clouds; informal evaluation only.

**Modern implementation stack:** replace the 2007 mashup with: `h3-py` (Uber's hexagonal hierarchical grid — cell resolution as a function of viewport zoom, the direct modern successor to viewport-proportional grid cells), `duckdb`/PostGIS for viewport SQL (or GeoParquet + `geopandas.sjoin`), `folium`/`deck.gl`/MapLibre for the map client, Dash callbacks for the bidirectional cycle (map extent → cloud recompute; cloud click → map fitbounds), `plotly.express` clouds as scatter-text or the `wordcloud` package for extent-constrained summaries. KML timelines → deck.gl/MapLibre time-slider layers.

**Gotchas & validation:** state basic requirements BEFORE building and evaluate honestly against successes + limitations (the source's limitation analysis IS the contribution); never read frequencies off the map; test placement strategies (center vs random vs Gaussian) before trusting a dense-area map; use the pair-of-views diagnosis whenever a tag is absent or suspicious.

---

## Cross-references

- **references/01-corpus-profiles-and-lexical-eda.md** — Pattern 1's step 7 (text×time coupling) and Pattern 4's hypothesis testing on temporal group differences; corpus validation before any temporal encoding.
- **references/02-semantic-spaces-embeddings-and-topics.md** — topic models and embeddings FEED every river here (Patterns 2, 6, 8 consume topic assignments; Pattern 2's composite uses regression on topic shares); Pattern 2's time-aware TF-IDF drill-down complements reference 02's concept scoring.
- **references/04-document-profiles-and-close-reading.md** — drilling from a burst/event/topic bar back to individual document reading (document link, packing detail, article lists).
- **references/05-sentiment-opinion-and-stance.md** — the sentiment channel rules used here (ordinal bins, proportional gradient fills for mixed polarity, the never-average-extremes trap) are developed in full there.
- **references/06-networks-entities-and-conversation.md** — Pattern 6's citation networks and Krstajic2010's radial co-occurrence trees generalize to full network construction, pruning, and layout formats there.
- **references/07-comparison-and-alignment.md** — before/after and group-vs-group temporal comparison (pinnable clouds, cross-facet entity streams) connects to cross-corpus comparison idioms.