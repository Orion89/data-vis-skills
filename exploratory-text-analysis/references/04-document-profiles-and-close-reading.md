# 04 — Document Profiles & Close Reading

This module covers the cases where the unit of analysis is a SINGLE document (or a small set of documents viewed individually rather than as a statistical corpus): per-document miniatures that let a collection be browsed and recognized at a glance, text-as-heatmap overviews that color every line of an ordered corpus by a statistic, interest-driven document thumbnails, close-reading instruments for a single long document (word trees, clause-frame meaning displays, rule-governed multi-region views), typographic channels that carry data inside labels, and the visualization of a document's WRITING PROCESS from revision logs. **Open this file when:** the question is per-document ("what is THIS paper about?", "how is this phrase used?", "how was this essay written?"); you must build collection browsers (card matrices, thumbnail strips, icon grids); you are close-reading one long document (poem, transcript, story, contract); you have keystroke/version revision history; or you need data encoded inside text labels to save layout space. For corpus-level statistical profiling start at reference 01; for embeddings/topics at 02; for time evolution at 03.

## Pattern index

| # | Pattern | Visual idiom | Best for | Evidence |
|---|---------|--------------|----------|----------|
| 1 | Radial Gist-Icon Document Profile | Polar concept-weight silhouette per document, 50–100 tiled | Thematic overview of retrieved document sets | `gist-icons-radial-document-profiles` (2005) |
| 2 | Document Cards (Top Trumps Miniatures) | Fixed-size card: key-term cloud + weighted images + page strip | Collection browsers; document recognition/relocation | `document-cards-top-trumps-keyterms-images` (2009) |
| 3 | Colored-Line Listing (Text Cartography) | Rows of text colored per line by a statistic; mouse-sensitive scale | Whole-corpus overview colored by metadata; hover querying | `seesoft-line-colored-rows-overview` (1992) |
| 4 | Distortion Thumbnails (DOI Text Scaling) | Layout-faithful page thumbnails with interest-driven word scaling | Search-result previews; page-overview strips | `document-thumbnails-variable-text-scaling-distortion` (2012) |
| 5 | Word Tree (Interactive Visual Concordance) | Suffix tree of phrase continuations, horizontal branching | How a phrase is used; contextual variation | `word-tree-interactive-visual-concordance` (2008) |
| 6 | Clause-Frames + Para-Bar Meaning Display | S-V-O frames pinned to a paragraph/sentence/clause minimap | Meaning acquisition from narrative text with marked uncertainty | `smartinfo-meaning-visualization-word-clause-centered` (2005) |
| 7 | Rule-Governed Multi-Region Document View | Document order on X; variable domains in separated regions | Close-reading one long document with many variable types | `rule-based-visual-mappings-poetry` (2013) |
| 8 | Typographic Channel Encoding | Font weight/italic/case/underline/family as data channels | Dense lists, skimming text, labeled set views | `font-attributes-data-encoding` (2014), `typographic-sets-font-attributes` (2016) |
| 9 | Organic Writing-History DAG | Plant-growth DAG of bursts at places of insertion | Writing-process analysis from revision logs | `organic-visualization-document-evolution-keystroke-history` (2018) |

---

## Pattern 1: Radial Gist-Icon Document Profile

**Visual idiom:** Document-as-silhouette. Each document's weighted concept histogram is wrapped around a center point in polar coordinates (angle = position in a globally ordered concept list, radius = word-concept weight), producing one closed profile shape per document; peaks are strongly related concepts, valleys unrelated ones. Tiled 50–100 per screen, shape similarity becomes a pre-attentive proxy for semantic similarity.

**Evidence:** `gist-icons-radial-document-profiles` — DeCamp, Frid-Jimenez, Guiness & Roy 2005, "Gist Icons: Seeing Meaning in Large Bodies of Literature" (MIT Media Lab, late-breaking short paper; no DOI). Tested corpora: ~7M USPTO patents, Enron emails (~500k), MIT Media Lab symposia transcripts; demo finding: 3 similarly shaped patient-care patents pop out among 48, and 5 diabetes-chemistry patents look alike despite different words.

**When to use / When NOT to use:**
- *Use when:* giving humans a rapid thematic overview of hundreds of retrieved documents from heterogeneous corpora; iterative query refinement; you want to expose the retrieval model's internal weights to the user.
- *Avoid when:* exact term-level evidence or ranked lists are the primary need; documents must be read individually; the concept space changes so fast that a fixed global ordering is meaningless; more than ~100 icons must be discriminated at once (aggregate or cluster instead — see Pattern 2 for card-based recognition, reference 02 for embedding maps).

**Data prerequisites:** a document collection (patents, emails, transcripts) plus a word/concept weighting relative to the document set. No timestamps, labels, or structure required. Input granularity: document. Concept list must be globally ordered so related concepts sit adjacent.

**NLP preprocessing pipeline:**
1. Weight words against the document set (search-engine-style per-document weights; modern equivalent: TF-IDF or embedding-weighted keyphrase scores).
2. Order/group the weighted words by conceptual association (clustering of the weight vector) into a loosely defined global concept list — this ordering is the angle axis and must be computed once per result set.
3. Build each document's concept-weight histogram over that ordered list.
4. Compute the result-set average-weights shape (legend/gnomenon) and a fisheye histogram of per-word averages with per-document relatedness markers.

**Visual encoding specification:**
- *Angle (polar X):* position of the concept in the semantically ordered word list.
- *Radius:* word-concept weight for that document (peak far from center = strong relation; valley near center = unrelated).
- *Shape:* the whole silhouette IS the encoding — similar concept profiles produce visually similar shapes, enabling detection by human pattern recognition.
- *Color:* red circles overlaid per icon mark the strength of a QUERIED word's relatedness (driven by the fisheye histogram); green circles group manually identified similar documents.
- *Bounding boxes:* delimit salient concept regions on the profile.
- *Legend superimposition:* the average-profile shape drawn under any icon exposes per-document deviations from the set average.
- Legend needs: the average gnomenon doubles as legend; queried-word red circles need a scale note.

**Interaction & exploration mechanics:** macro scan of 50–100 grouped icons to detect themes; micro click to unravel an icon into a scrollable per-document histogram; text search augmenting visual scanning; fisheye histogram word scroll/typing with live red-circle overlays ranking documents by relatedness; (advanced, proposed by the source) query-by-shape — push peaks inward on a query icon to down-weight concepts, closing a human-machine retrieval feedback loop.

**Scale limits & anti-patterns:** 50–100 icons per frame is the designed density — beyond that, shape discrimination fails; shape similarity is approximate (different word sets can yield similar shapes and vice versa); the global concept ordering is a loose clustering, so adjacent concepts may bleed; the fixed global axis is per-query, not reusable across queries; no formal user evaluation existed at publication.

**Modern implementation stack:** Python: TF-IDF (or `sentence-transformers` document vectors + k-means/HDBSCAN over keyphrases) for the ordered concept list; matplotlib/Plotly polar area traces (`go.Scatterpolar`) for the silhouettes; `plotly.subplots` or a grid for tiling; an interactive fisheye histogram via Plotly rangeslider or D3 focus+context. JS: D3 radial-axis rendering with canvas tiling for thousands of glyphs. Keep the source's density rule (50–100 per screen) regardless of rendering engine; pair with reference 02's embedding maps when users need coordinate-space navigation instead of shape recognition.

**Gotchas & validation:** validate shapes against the underlying histograms before trusting theme claims (silhouettes suggest, tables confirm); state the concept-ordering method (it silently defines what "adjacent concepts" mean); never present silhouette similarity as semantic similarity — it is a pre-attentive proxy, and the source says so explicitly.

---

## Pattern 2: Document Cards (Top Trumps Miniatures)

**Visual idiom:** One fixed-size, self-explanatory card per document — an expressive picture plus a few striking facts — modeled on Top Trumps game cards: key-term cloud in free space, up to 4 weighted images, title/authors, and a page-number strip on the right edge. The collection becomes a deck you flip through (or a matrix of cards), not a list you read.

**Evidence:** `document-cards-top-trumps-keyterms-images` — Strobelt, Oelke, Rohrdantz, Stoffel, Keim & Deussen 2009, "Document Cards: A Top Trumps Visualization for Documents" (IEEE TVCG, InfoVis 2009), DOI 10.1109/TVCG.2009.139. Demo corpus: IEEE InfoVis 2008 proceedings (46 papers, 1 unparsable); skimming analysis instantly revealed graph-technique prevalence (cards 0,4,7,11,13,17,22,24) and explained theory papers (14/15) by their term sets; preliminary user feedback: more efficient and more fun than a PDF reader.

**When to use / When NOT to use:**
- *Use when:* building collection browsers (proceedings matrices, news feeds, document managers, mobile readers) where users recognize, relocate, or overview documents at a glance; documents are structured (sections, figures, captions); you have NO comparison corpus for TF-IDF; target media range from phone-sized cards to wall-sized grids; text-image coherence matters.
- *Avoid when:* documents lack extractable structure or embedded images (scanned pages, plain text); exact full-text summarization is required (cards are deliberately lossy); the collection is so large the card matrix needs clustering first; precise quantitative comparison is needed (cards support recognition, not measurement); layout fidelity is paramount (use Pattern 4 thumbnails instead).

**Data prerequisites:** PDF-style documents with extractable text geometry and section structure; embedded images with captions; no corpus needed (corpus-INDEPENDENT design — deliberate). Input granularity: document → sections → lines/words/images.

**NLP preprocessing pipeline:**
1. **Structure extraction (the enabling step):** ML classifier over geometry/formatting/text features (source: OpenNLP sentence splitting, POS tagging, noun-phrase chunking, base-form reduction) detects section headlines and separates headers/footers/tables/captions from body text. Extraction runs over FULL TEXT, not abstract-only (grounded in section-uniqueness studies: 30–40% of each section's information is unique to it; abstracts have highest keyword density but incomplete coverage).
2. **Section-aware χ² key-term scoring (the transferable core):** per term, build a section-frequency vector; score = Σ over sections of (observed − expected)²/OBSERVED, where expected = freq(t,D)·size(s)/size(D). The observed-denominator normalization prevents short-section explosion (a term in 1 of 10 words in a short section scores 0.98, not 98); absent sections contribute 0, so terms must appear across SEVERAL sections to score high. Deliberately NOT TF-IDF/TF-ISF: those need a comparison corpus and would suppress corpus-dominant topics ("graph" methods) that per-document summaries want to surface.
3. **Candidate filtering:** delete verbs (salient verbs are generic — "work", "show"; approach verbs survive as nominalizations); boost compound nouns ×2 (empirically anchored: 92 of 130 author-assigned InfoVis 2008 index terms ≈70% are compound nouns — verify the statistic on YOUR corpus); generate rightmost sub-phrases ("term extraction algorithm" → "extraction algorithm" → "algorithm"); minimum 7 occurrences; top-k with containment dedup (longer compound nouns win over contained shorter ones); k set by available layout space.
4. **Image extraction:** fuse an image-only render (ghostscript) with text-box XML (pdftohtml) into a color-coded schematic map (black = image pixels, red = text boxes, green = caption candidates starting with "figure"/"table"), then scanline-segment images between caption-reference lines and mostly-text lines (per-column scanlines for two-column pages; robust to captions printed ON images and multi-part images with one caption).
5. **Semi-semantic image weighting + classification:** image scale = 1 + scale_max·w_max (w_max = max key-term weight in caption + regex-found referencing sentences; scale_max = 0.5); classify into T (table — excluded: downscaled table text is unreadable), A (explanatory diagram/sketch/graph), B (photo/render) using 520-bin normalized sorted HSV histograms (8³+8) + LIBSVM SVM with RBF kernel, trained on 57 in-domain images.

**Visual encoding specification:**
- *Fixed-size canvas:* constant footprint → cards mutually comparable and grid-layoutable.
- *Images (up to 4):* selected by weight with constraints (≥1 per available category A/B; discard images <25% of the largest image's area; aspect ratios preserved); packing position loosely reflects original page position (animation continuity).
- *Font size (term cloud):* ∝ term weight within a LIMITED [s_min, s_max] band — s_i = s_max·(s_min/s_max + β·(w_i − w_min)/(1 − w_min)); term count n = floor(κ·(A_DC − A_Im)/A_DC) from free area; text must stay readable, so constrain the range instead of maximizing contrast.
- *Background color:* desaturated most-frequent HSV hue among the card's images → whole-deck discriminability.
- *Page-number strip:* document extent + navigation; doubles as a term-density meter when a term is selected (tab opacity ∝ inverse density).
- Legend needs: none — cards are self-explanatory by design (no interaction required for global insight).

**Interaction & exploration mechanics:** matrix/grid of cards for skimming and recognition ("find that paper I saw"); hover non-image space → abstract tooltip, hover image → caption tooltip (redundancy restoring scale-lost readability); click page number → transition to that page; click image → jump to its page; click term → GLOBAL highlighting across card, tooltips, and every image whose descriptive text contains the term, with per-page term density in the page-indicator opacity. Dual-device story: one card = single-document overview on a phone; card matrix = collection overview on a wall display.

**Scale limits & anti-patterns:** one unparsable PDF in 46 (format diversity is the enemy); ≤4 images and area-limited term count per card (dense documents lose coverage); χ² scoring needs reliable section detection (fails on non-standard layouts); the HSV-SVM classifier was trained in-domain (57 images from the same proceedings) — domain transfer untested; single-document scope (collection-level clustering was future work); no controlled user study (preliminary feedback only).

**Modern implementation stack:** Python: PyMuPDF (`fitz`) for text/image/geometry extraction (replaces the ghostscript+pdftohtml fusion; schematic-map logic ports directly), `scikit-learn` for section-headline classification (geometry+formatting+POS features via spaCy), the χ² scorer as ~30 lines of pandas; `opencv`/HSV histograms + `sklearn.svm` for image classification; rectangle packing via `rectpack` or a port of Itoh et al.'s fast algorithm with the source's position-penalty extension. JS: render the card matrix with DOM/CSS grid + canvas for images; tooltips as HTML overlays. If a comparison corpus exists and you WANT discriminating (not descriptive) terms, swap the χ² scorer for TF-IDF — but state the intent change, because the source's whole argument is that per-document summaries should be descriptive.

**Gotchas & validation:** verify the compound-noun statistic on your own corpus before applying the ×2 boost; justify every filtering decision with an empirical anchor the way the source did (section-uniqueness studies, index-term statistics, TF-ISF formula analysis) — those defense templates are reusable; test the pipeline on your worst-layout documents first, since section detection gates everything.

---

## Pattern 3: Colored-Line Listing (Text Cartography / SeeSoft)

**Visual idiom:** "Text listing viewed from a distance" — the entire corpus rendered as columns-of-thin-colored-rows: each row is one line at real indentation (so structure shows as silhouette), each row colored by one chosen statistic. A mouse-sensitive vertical color scale on the left turns hovering into a visual database query. The ancestor of code heatmaps / software cartography, and explicitly generalizable to ANY ordered database (the paper's own example: the Bible, book = column, verse = row, colored by subject index or age).

**Evidence:** `seesoft-line-colored-rows-overview` — Eick, Steffen & Sumner 1992, "Seesoft — A Tool for Visualizing Line Oriented Software Statistics" (IEEE Visualization '92; AT&T Bell Labs; no DOI in records). Demonstrated on the 5ESS switch history (millions of lines, 10 years of version control archived on 85-GB optical disk with monthly snapshots); activation counters reported 461/461 statistic values and 9365/9365 lines exercised.

**When to use / When NOT to use:**
- *Use when:* you need a global overview of a large ORDERED text/code corpus colored by metadata (age, author, category, execution count, sentiment score); exploratory hover-querying; spotting churn hotspots, trouble spots, distribution anomalies; developer-training orientation; comparing bug-fix vs feature locality.
- *Avoid when:* exact quantitative reading per item is required; the data has no meaningful order; you need several statistics simultaneously (one statistic per display — switch via a list); the corpus exceeds tens of thousands of rows without a coarser aggregation level; the visualization must survive static print (color + interaction are lost).

**Data prerequisites:** an ordered corpus of line-like entities (source lines, verses, log lines, review sentences) with per-line metadata statistics joinable by position. The native order AND any structural signal (indentation, line breaks) must be preservable in the reduced representation. Input granularity: line within file within collection.

**NLP preprocessing pipeline:**
1. Join per-line statistics from whatever sources exist (source joined version control — MR number, date, programmer, purpose, bug-fix vs feature; static analyzers — function definitions/calls; profilers — execution counts; managed/pre-analyzed in the S language).
2. Preserve the ordered entity structure: files = columns, lines = rows at original indentation and length.
3. Map the chosen statistic to color through a meaningful scale ordering (e.g., time: newest red → oldest blue); provide a gray-level fallback (red=dark, green=medium, blue=light) for monochrome contexts.
4. Modern text analog: tokenize any ordered corpus into lines (or sentences for prose), compute the per-line statistic (recency, author, class, sentiment from reference 05, topic weight from reference 02), and store as a color index.

**Visual encoding specification:**
- *Column X:* file/section order; column height = file length (~900 lines per column on 1280×1024; longer files wrap to the next column; ~25 columns per monitor).
- *Row Y within column:* line order; indentation preserved so control-flow silhouettes (blocks, functions, if/case) are visible without reading text.
- *Color:* THE statistic channel — one color per statistic value; the vertical color scale is a generalized slider supporting discontinuous multi-range threshold selection.
- *Links:* shared color binds a statistic value to its lines; reading-window border matches its magnifying-box color.
- Legend needs: the color scale IS the legend, sorted in a meaningful order, with activated/total counters (values and items).

**Interaction & exploration mechanics:** whole-directory overview at a glance (sizes, age distribution, churn hotspots); hover any color on the scale to activate exactly those lines — running the mouse across hundreds of values is feasible without clicks, and unusual items pop out visually; statistic-value readout at screen bottom (MR number + abstract + date); code/text readout when the cursor is over a row; Animate button cycles statistic values one at a time to reveal distribution patterns; Indent toggle flattens rows when the statistic pattern matters more than structure; details-on-demand reading windows with mouse-tracking magnifying boxes whose size is proportional to the visible-text fraction. Conceptual framing (evergreen): every mouse move is a visual database query; activation is the query result.

**Scale limits & anti-patterns:** hard practical limit ~50,000 simultaneously displayed lines (columns become too narrow beyond); qualitative pattern-discovery tool — hypotheses must still be tested with standard statistics; one statistic at a time per display; real-time activation in the source depended on 1992 hardware colormaps (modern equivalents: CSS/canvas LUT or GPU shaders).

**Modern implementation stack:** Python: build the line grid as a numpy array of color indices and render with matplotlib `imshow` (static) or Plotly `imshow`/heatmap with custom colorscale (hover shows row metadata); for >10⁶ lines use datashader or a canvas/WebGL renderer. JS: D3 + canvas with a brushable color-scale slider (D3 `d3.scaleQuantize` per statistic, discontinuous selections as an array of active domains); modern code-cartography descendants (CodeMath-style) follow the same recipe for source code. Pair the per-line statistic with reference 05 sentiment scores or reference 02 topic weights for text corpora.

**Gotchas & validation:** sort the color scale in a MEANINGFUL order (time, magnitude) — arbitrary orders destroy the query affordance; keep rows thick enough to show indentation but thin enough for density; always offer the text readout — the listing is a locator, the reading window is the reader; validate color-activated subsets against the raw statistic table before drawing conclusions.

---

## Pattern 4: Distortion Thumbnails (Interest-Driven Text Scaling)

**Visual idiom:** "A magnifying glass that never moves the page" — page thumbnails keep their global layout skeleton EXACTLY (column boxes, images, graphics untouched) while the text INSIDE columns swells around interesting words: a per-word degree-of-interest (DOI) function is smoothed along the text flow with a Gaussian kernel (manufacturing context), then columns are distorted by interval-zooming run separately vertically over complete lines and horizontally over words, with a user-controlled cap θ on word size. Legibility is redistributed, not relocated.

**Evidence:** `document-thumbnails-variable-text-scaling-distortion` — Stoffel, Strobelt, Deussen & Keim 2012, "Document Thumbnails with Variable Text Scaling" (Computer Graphics Forum, Pacific Graphics 2012), DOI 10.1111/j.1467-8659.2012.03109.x. Quantified on two real corpora — EuroVis 2011 (two-column: 538 pages, 48,047 lines, 10.57 words/line) and MICAI 2011 (single-column: 591 pages, 23,300 lines, 13.12 words/line) — via the area factor A = w'·h'/(w·h): both this technique and adapted Bartram zooming converge to A≈1 above ~10% interesting density, but for SPARSE terms the distortion gives context words up to the same area factor (down to 2% density in single-column layouts) while uncapped zooming lets top-interest words eat nearly all space; substantial text remains readable at 1/16th of original page size.

**When to use / When NOT to use:**
- *Use when:* building document viewers, search-result previews, or page-overview strips where users must (a) locate hits without opening pages, (b) retain a spatial mental map to the original layout, (c) disambiguate terms by context ("user" → user interface vs user-as-actor); interest can be expressed as any word-level score (search hits, sentiment from reference 05, salience, title terms).
- *Avoid when:* more than ~10–20% of words are interesting (distortion budget exhausted — use zoom/fisheye or popouts); exact original typography must be preserved (legal/archival rendering); layout segmentation is unavailable or unreliable; reading full documents in the thumbnail is the goal (this is a locator, not a reader); real-time re-distortion of huge interactive documents without precomputation.

**Data prerequisites:** paginated documents with extractable text geometry (pages → text columns → lines → words with bounding boxes; images/graphics identified as non-distortable segments); a pluggable per-word DOI function; scanned pages need OCR first. Input granularity: word.

**NLP preprocessing pipeline:**
1. Extract layout geometry: segment pages into text columns (and non-distortable segments: images, footers).
2. Compute the DOI function per word — search: 1 for matches, 0 otherwise; any ranked scoring works (the source explicitly anticipates sentiment-score thumbnails and metadata-driven interest).
3. SMOOTH the DOI along the reading order with a Gaussian kernel (kernel size = user-controllable context window) so a hit for "user" also enlarges "user interface" context; skip smoothing if the interest function is already context-aware; beware stop-word inflation (flagged as future work in the source — consider excluding determiners).
4. Run the two-pass interval zoom: VERTICAL over complete lines (line DOI = max of its words' DOIs; spacing DOI = mean of adjacent lines; normalize so all columns share a DOI-to-height ratio), then HORIZONTAL over words within each line (same normalization on widths); clamp every word at θ× its original size (θ=1 disables distortion; θ=2 was the source's evaluated setting), allocating space from highest to lowest interest and DROPPING the least-interesting words when space runs out.

**Visual encoding specification:**
- *Spatial layout:* original page geometry preserved at segment level; within columns, word positions distorted by the two-pass algorithm; baseline alignment keeps lines readable; aspect ratio preserved per word (no warping).
- *Font size (both axes):* the primary interest channel — area factor up to θ²; after Gaussian smoothing, size gradients double as DOI gradients (interest decays with distance from the hit).
- *Background color:* optional yellow highlight on interesting words (search-convention redundancy).
- *Visibility/omission:* lowest-interest words vanish when space is insufficient — absence is the pressure valve protecting readability; regions where EVERY word is interesting fall back to plain thumbnail + highlights (self-degrading design).
- Legend needs: none beyond the θ and kernel-size knobs (their perceptual meaning is self-evident).

**Interaction & exploration mechanics:** one mechanism, multiple tasks — (a) keyword-search thumbnails: hits + context readable at thumbnail scale, users jump directly to interesting pages and disambiguate polysemous hits by reading surroundings; (b) document overview: highlight title terms across all page thumbnails → the strip becomes a readable content map (which page discusses what) supporting page skipping. Controls: θ (distortion magnitude) and Gaussian kernel size (context extent) — two continuous knobs; the interest function itself is swappable. The source's triptych comparison (plain+highlights → uncapped zoom → distortion) is the central perceptual claim: context words are as readable as keywords under distortion when hits are sparse.

**Scale limits & anti-patterns:** layout segmentation quality gates everything (column detection must work); per-word 2-axis scaling is compute-heavy (offline/precomputed thumbnails implied); dense interest (>10% of words) collapses the benefit to a plain thumbnail; no user evaluation of reading speed/accuracy (algorithmic area-factor evaluation only); single-line segments (headers) have no vertical headroom; line width caps horizontal distortion (single-column ≫ two-column headroom).

**Modern implementation stack:** Python: PyMuPDF for word bounding boxes + column segmentation heuristics (or `layoutparser` for modern layout models); the DOI + interval-zoom math ports directly to numpy; render thumbnails with PyMuPDF or reportlab onto fixed page canvases. JS: PDF.js word-layer extraction + D3/SVG rendering with the two-pass zoom computed client-side per column; d3-scale interval interpolation for the zoom passes. Feed interest from reference 05's sentiment/aspect scorers or reference 02's topic weights — the renderer only needs a word→score map. Evaluate any re-implementation with the source's AREA FACTOR protocol (median A for interesting vs context words separately, density sweeps, fairly adapted baseline).

**Gotchas & validation:** never distort the segment skeleton — positional fidelity is what makes the overview usable for navigation (the source's requirements D1–D4 are an acceptance checklist: no occlusion + layout match / context shown / most-interesting text readable / user controls size); choose redistribution over popouts whenever spatial fidelity matters; predict degradation from layout structure before deploying (two-column pages have less horizontal headroom).

---

## Pattern 5: Word Tree (Interactive Visual Concordance)

**Visual idiom:** The KWIC display as a tree in disguise: the search phrase is the root, each distinct continuation word is a branch, and every path from root to leaf IS a sentence fragment containing the phrase — a "living concordance" you read literally. Classic horizontal branching layout (chosen for instant readability and preservation of linear text order, unlike radial/hyperbolic/treemap forms).

**Evidence:** `word-tree-interactive-visual-concordance` — Wattenberg & Viégas 2008, "The Word Tree, an Interactive Visual Concordance" (IEEE TVCG, InfoVis 2008), DOI 10.1109/TVCG.2008.172. Deployed on Many Eyes from Sept 2007; scales to 1,007,116 tokens (King James Bible; "the" occurs 64,028×, its tree has ~64,000 leaves); 658 user-created trees by March 2008 plus 300+ off-site references. Spontaneous-usage evidence includes the Gonzales 2007 "I don't recall" trees and a partisan Clinton 1998 counter-creation within 90 minutes — "part of a political conversation, a dialog happening through visualization" — plus sentinel-token invention ("+Start+"/"+end+") for title-consistency checks and users feeding NON-TEXT sequences (Greek morphology lists, presidents' career paths) as "text".

**When to use / When NOT to use:**
- *Use when:* showing HOW a phrase is used — contextual variation, formulaic language, evasive patterns, repeated motifs, translation/style consistency, or the sequential structure of any token-sequence data; audience is non-expert or mixed; texts ≤~1M tokens; query-first exploration is acceptable.
- *Avoid when:* global document overview or term distribution across a document is the goal (use Pattern 3 or reference 01); exact frequencies/proportions must be read (pruning distorts); locating hits within the original text is essential without building drill-down; the phrase is extremely rare (single-hit trees are trivial); the corpus vastly exceeds client memory (server-side indices needed); users need stopword-free scanning (offer the toggle, with the meaning caveat below).

**Data prerequisites:** a token sequence (words + punctuation) of any corpus; NO NLP beyond tokenization — the technique runs on raw tokens. Query: a search phrase. Any sequence data (morphology, n-gram paths, career trajectories) can be visualized by feeding it as "text" (emergent, transferable).

**NLP preprocessing pipeline:**
1. Tokenize (keep stopwords and punctuation BY DEFAULT — function words disambiguate meaning; "be blind, IT best agrees" vs splice artifacts; toggles only as user options after proven demand).
2. Build the suffix tree PER QUERY, not per corpus: locate all matching positions of the typed phrase, insert continuations as branches (each distinct next token = one child). Memory-bound clients cannot hold a million-node whole-text tree; per-phrase trees are small and construction stays fast.
3. Apply the branch-extension rule ("sensible fragment" heuristic): a branch continues past first-uniqueness until a PERIOD (sentence boundary) or a fixed token limit, so every visible leaf reads as a meaningful fragment.
4. Apply two recursive legibility thresholds: LEVEL-OF-DETAIL collapse of any subtree occupying <3 vertical pixels to its single deepest branch (preserves overall SHAPE cheaply; no breadth icons needed because it only triggers on negligible-breadth subtrees — explicitly contrasted with SpaceTree's icon substitution); and FREQUENCY PRUNING below ~1% of total leaves (accepts long-tail loss to keep frequent continuations legible — for "the", keeping ≥1% keeps "son" (2.3%), "children", "king" readable where proportional sizing would render all unreadable). State the compromise openly.
5. Rebuild on every keystroke DELIMITER (space/enter/punctuation) while typing multi-word queries — instant hit-count feedback ("110 hits", "1,107 hits") helps users abandon unpromising queries; do NOT rebuild per letter (tested, distracting).

**Visual encoding specification:**
- *Spatial X:* token position within the continuation (left-to-right reading order preserved — the linear-text argument for classic branching layout).
- *Spatial Y:* branch identity; vertical extent of a subtree ∝ token diversity; whitespace keeps tree structure perceptible.
- *Font size:* ∝ √(frequency) of the node — area-approximate proportionality (tag-cloud-familiar) whose deliberate side effect is guaranteed whitespace; cap the range and auto-scale to the viewport.
- *Color:* black = unique-phrase tree proper; gray = trailing context beyond the extension point (two-tone hierarchy); highlighter mode: translucent circles as annotation ink.
- *Hierarchy:* node = distinct token continuation; edge = token adjacency; root = search phrase; leaf = end-of-extension (period or token limit).
- *Pruning threshold as legibility governor:* branches <1% of leaves removed — the encoding explicitly sacrifices tail fidelity for head legibility.
- *Interaction-state encoding:* animation maps state change to motion (grow/fade on rebuild; smooth reorder on branch-order switches) — essential for cold audiences encountering the viz embedded on unrelated sites; skip animation where no sensible interpolation exists (following↔preceding flip).
- Legend needs: hit count display; scrollbars for wide trees; auto text-scale putting as many words on screen as possible while keeping the largest readable.
- Deliberately NOT encoded: document position (no location lines), absolute per-node frequencies, POS/semantic layers.

**Interaction & exploration mechanics:** search-driven entry (starts blank until a term is typed — an IR-interface stance; the blank-start problem for shared embeds needs a principled default root: most-frequent / most-branched / deepest, or pairing with a summary view). Navigation grammar of three click types: click an EARLY word = re-root on the prefix phrase (widen, e.g. "if love be blind"); click a LATE word = re-root on the full path (narrow); CONTROL-CLICK = re-root on the single word globally (pivot to a new query). Browser-like back/forward history over re-centering steps. Highlighter mode converts clicks into annotations for collaborative commenting. Three branch orderings as analytical lenses: alphabetical (scan-for-word) / frequency (find-dominant) / occurrence order (default; best reflects the text's narrative). Observed behaviors worth designing for: small-but-visible branches as exploration affordances (branching factor of thousands makes shape-first design win — a documented CONTRAST with SpaceTree's readability-first finding, attributable to branching factor), partisan counter-visualization, and structured-data hijacking. Top user requests (roadmap template): node→raw-text drill-down (most requested), occurrence-location lines onto a document-extent strip, section filtering, two-sided context, comparison overlays with color coding, cross-phrase "nets" (open display problem).

**Scale limits & anti-patterns:** client-side per-query trees cap around ~10⁶ tokens (64MB-class memory; modern equivalents raise this); 1%-pruning hides the tail — proportional reading is impossible; no document-position encoding; occurrence-order trees can be very wide (scrollbars); punctuation retention inflates width; the evaluation was observational (public-usage logs + verbatim feedback), not a lab study.

**Modern implementation stack:** Python: build per-query tries/DAWGs (`pygtrie`, `datasketch`, or suffix arrays via `suffix-array` packages) — the per-query build strategy is the scalable one; serve trees as JSON to the client. JS: D3 horizontal tree layout (`d3.tree`) or Observable Plot with canvas rendering for wide trees; animate rebuilds with FLIP transitions; WebGL (e.g., `sigma`-style renderers) for >10⁴ visible nodes. For corpora beyond client memory, build server-side suffix indices (reference 03's time-binning patterns add the temporal dimension for transcript corpora). The sqrt-sizing, extension-to-period, LOD-collapse, and 1%-pruning rules are engine-independent — implement them verbatim.

**Gotchas & validation:** never strip stopwords/punctuation by default (meaning-splicing artifacts); validate the tree against a plain KWIC listing for a sample phrase (the tree is a re-cast of concordance data — check the re-cast); remember pruning distorts proportions (report leaf counts, not areas, for quantitative claims); for shared embeds, always set a default root or pair with a summary view — a viewer arriving cold must see something meaningful.

---

## Pattern 6: Clause-Frames + Para-Bar Meaning Display

**Visual idiom:** "The sentence's skeleton on a document map": each sentence is represented as one or more CLAUSES captured as frames with three fixed main slots (subject, verb, object) plus an f-clause link to the following clause and noun-frames (adjectives ABOVE the noun term; other related info — adverbs, prepositional phrases — BELOW). A persistent para-bar pane pictures the whole document's paragraph/sentence/clause structure, coloring clauses three ways (query-match dull orange / non-match grey / currently-shown bright orange) with lines connecting shown clauses to their positions — omission becomes visible.

**Evidence:** `smartinfo-meaning-visualization-word-clause-centered` — Yeap, Reedy, Min & Ho 2005, "Visualizing the Meaning of Texts" (IEEE IV 2005), DOI 10.1109/IV.2005.153. System: SmartINFO (LISP); demo text "Joab Bakes Bread" (NZ School Journal). The paper's central transferable asset is a NEGATIVE RESULT about the obvious design: the word-centered co-occurrence network (frequency-sized nodes, strength-weighted edges, click-to-expand) DOES show "what is connected and how" but fails at meaning — overwhelming detail obscures each sentence's key part, concepts are isolated from document context, and no significance ranking exists ("How does each horizontal network relate to the others? Which of the networks are more significant?"). The clause-centered alternative "makes the meaning more apparent".

**When to use / When NOT to use:**
- *Use when:* the goal is MEANING ACQUISITION from narrative or procedural texts (education, comprehension support, qualitative analysis) rather than topic overview; you can afford an NLP pipeline (or modern substitutes); you want to show how a term functions across a document in clause context with document-position anchoring; users must see machine inference as hypothesis, not fact.
- *Avoid when:* a topic/frequency overview suffices (term atlases, tag clouds, reference 01 are lighter); the text domain breaks clause-frame assumptions (telegraphic text, non-inflected languages, heavy unseen jargon); scalable multi-document meaning aggregation is required; latency matters (multi-parse + coreference is heavy); users demand definitive resolved references rather than annotated hypotheses.

**Data prerequisites:** narrative/prose text amenable to syntactic parsing; an anaphora resolver and its accuracy estimate (source: ~80% — the number that FORCES the uncertainty-marking design); document structure (paragraphs/sentences/clauses) extractable. Input granularity: sentence → clause → frame.

**NLP preprocessing pipeline:**
1. Parse sentences into structured semantic representations with role labels such as actor, what, by, manner, modifier, into, in (the source's UGE role inventory), GENERATING MULTIPLE INTERPRETATIONS and selecting the best by explicit syntactic-role rules — a disambiguation philosophy (keep alternatives, pick by rules) that feeds the uncertainty design downstream.
2. Run knowledge-poor pronominal anaphora resolution (third-person pronouns, inter- and intra-sentential; source accuracy ~80%).
3. Serialize as clause-frames: subject/verb/object slots + f-clause link + noun-frames; store modifiers (adjectives, adverbs, prepositional phrases) as ATTRIBUTES of frames rather than graph edges — the representational shift that creates a tunable EMPHASIS RANKING (graphs have no such knob).
4. Attach unresolved anaphors as BRACKETED ANNOTATIONS below the original token — never silently substitute: a wrong resolution shown as fact is worse than none (it misleads silently). The pipeline's epistemic status travels with the data into the visualization.
5. Rebuild the flat term index explicitly (the clause hierarchy removes it): index unique noun terms per clause with document-relative frequencies to power a single-screen Terms Display.

**Visual encoding specification:**
- *Frame slots (subject/verb/object):* the clause's key content — structurally fixed, never competing with modifiers for space (the core anti-overload fix).
- *Attribute placement (fixed spatial grammar):* adjectives ABOVE the noun term; adverbs/prepositional phrases BELOW — position encodes grammatical role consistently.
- *Color (para-bar):* dull orange = matches current query; grey = non-matching; bright orange = currently displayed — three-state salience in one pane.
- *Connecting lines:* displayed clause ↔ para-bar position — explicit document-context links that also reveal GAPS (intervening non-matching clauses), making omission explicit.
- *Bracketed annotation:* anaphor retained + predicted antecedent in brackets below — uncertainty-marked resolution.
- *Terms Display (frequency overview):* frequency encoded THREE TIMES redundantly (size + color intensity + position) — redundancy compensates for the imprecision of any single channel at small sizes.
- Legend needs: the para-bar's three-state coloring is self-evident with a one-line key; brackets need no legend.

**Interaction & exploration mechanics:** two-level workflow — Terms Display (whole-document term atlas, frequency-ranked; hover = enlarge/highlight) → click term → clause-meaning display for that term → para-bar shows where its clauses live and what's skipped between them → click to advance through matching clauses in text order (the user reads the term's LIFE STORY through the document, not just its co-occurrences); adjacent matching concepts merged (redundancy reduction). Navigation: visible back-stack + Home/Back/Forward + focus-term search box + scrollbars. Focus+context pairing: primary display (one clause set) + para-bar (whole-document structure + match distribution) + connecting lines — the user never loses track of selectivity or position. Bracketed resolutions invite users to treat machine inference as hypothesis.

**Scale limits & anti-patterns:** the full NLP stack (multi-parse + anaphora resolution) is the acknowledged bottleneck — upstream quality caps the display; ~80% anaphora accuracy bounds trustworthiness; clause-frames assume English-like clause structure; single-document demos (multi-document meaning aggregation unaddressed); no user study; the significance scoring of contextual information ("knowing what NOT to display is as important as knowing what to display") is named but unimplemented — emphasis levels exist as a mechanism without a scoring model.

**Modern implementation stack:** Python: spaCy dependency parsing + neural coreference resolution (`neuralcoref` successors, or LLM-based coreference extraction with confidence scores) replace the UGE parser and knowledge-poor resolver — keep the source's rule: anything below ~95% confidence renders as a bracketed annotation, never a replacement. Frame-semantic roles map onto dependency relations (nsubj/dobj/agent). Render frames + para-bar as HTML/CSS (frames as flex cards; para-bar as a thin SVG minimap with three-state clause rects and connector lines) or D3; the redundant frequency encoding (size+color+position) ports to any chart lib. Before building a word-co-occurrence network instead, apply the source's negative result: ask what question it answers that a clause/frame representation cannot (networks themselves are covered in reference 06).

**Gotchas & validation:** the uncertainty-marking principle generalizes far beyond anaphora — ANY upstream component below high accuracy (classification, relation extraction, LLM inference) should ship its confidence into the display; test representations by rendering the SAME text both ways and comparing failure modes concretely (the source's Fig. 4 vs Fig. 6 comparative argument is an efficient design method when no user study exists); validate clause segmentation against manual reads on a sample before trusting the para-bar.

---

## Pattern 7: Rule-Governed Multi-Region Document View

**Visual idiom:** The document's own spatial order (lines/stanzas/tokens) is the contextual frame on the X axis; heterogeneous variables are encoded in FIVE SPATIALLY SEPARATED REGIONS (Rule 1: spatial separation) — phonetic relations, phonetic features (glyphs), phonetic units & attributes (boxed symbols), word units & attributes (free text), semantic relations — with relation variables drawn as arc diagrams (height = group, thickness = frequency). A rule-based mapping advisor reduces the free-encoding panel to legal, context-sensitive choices.

**Evidence:** `rule-based-visual-mappings-poetry` — Abdul-Rahman, Lein, Coles, Maguire, Meyer, Wynne, Johnson, Trefethen & Chen 2013, "Rule-based Visual Mappings — with a Case Study on Poetry Visualization" (Computer Graphics Forum, EuroVis), DOI 10.1111/cgf.12125. Variable set curated through two domain-expert questionnaires: 52 observation tasks → 33 measurable variables → 26 final (semantic + phonetic groups); all layouts real-time on a 2.8GHz laptop. Demo: "Joab Bakes Bread"-era poetry close reading with rhyme arcs, IPA glyph grids, and POS textures.

**When to use / When NOT to use:**
- *Use when:* close-reading a single structured document (poem, verse, ordered text) where many variable types must be compared across the document's own timeline; end users are non-technical and a free mapping panel would overwhelm them; variables have per-token values (not aggregates).
- *Avoid when:* analyzing large corpora (distant reading — references 01–03); the data lacks intrinsic order; variables are purely statistical aggregates without per-token values; you need many documents at once (this is a single-document instrument).

**Data prerequisites:** ONE long document with intrinsic token order; 5–8 candidate variables per document derived from a domain-expert questionnaire (observation tasks → measurable variables pruned to those varying WITHIN the document); per-token values for each variable (phonetic features, POS, sentiment, rhyme relations, repetitions with connectivity).

**NLP preprocessing pipeline:**
1. Run the domain-expert questionnaire protocol: collect observation tasks (source: 52) → derive measurable variables (33) → prune to within-document-varying finals (26).
2. Group variables into 2–3 conceptual domains (e.g., form vs meaning; semantic group + phonetic group in the source).
3. Compute per-token features (source: IPA transcription via text-to-phonetics; UCREL CLAWS5 POS tagging; ANEW sentiment lookup; articulatory-features tables; rhyme relations — end rhyme, internal rhyme, assonance, consonance, alliteration; word repetitions with frequency and connectivity).
4. Score every (variable, channel) pair with four rules and keep only legal mappings: (a) REGION PERMISSION (binary: which spatial region may use which channel), (b) TYPE COMPATIBILITY (normalized dot product of requirement vs channel-capability vectors over associative/selective/ordered/quantitative/relational criteria), (c) CHANNEL CAPACITY (variable's min/max values vs the channel's ideal/max distinguishable values), (d) ALREADY-IN-USE (binary). Combine as the geometric mean S(v,c); expose only pairs with S above threshold.
5. Lay out the document: four latitudinal modes — (a) basic sequential x_new = x_prev + width; (b) uniform downsampling x_new = x_prev + width·h (h<1); (c) Gaussian focus+context (per-focal-point Gaussian transfer function for non-uniform x-scaling); (d) organic/structural layout with connection arcs on the left (semantic) and right (phonetic) sides.

**Visual encoding specification:**
- *Spatial X:* word/character order in the poem (line breaks as gray vertical bars); Y region = variable group (phonetic vs semantic domain separation).
- *Color:* hue classifies categories (source: orange vowels vs teal/blue consonants); two intensity levels encode temporal transition (light = previous position, dark = current).
- *Size/width:* connection-line thickness = rhyme frequency (thicker = more frequent).
- *Shape/glyph/texture:* 3×3 glyph grid for vowels (columns = tongue position front/central/back; rows = close/mid/open; circle = rounded, square = unrounded); 3×2 grid for consonants (place/manner of articulation; hollow/filled = voiceless/voiced); texture under words = grammatical POS.
- *Links:* arcs link rhyming words; arc height distinguishes rhyme groups (internal gray, end purple); a y-offset mechanism spreads overlapping arc terminators per frequency-ranked grouping.
- Legend needs: AUTO-GENERATED legends showing each mapping's suitability rationale (the advisor explains itself — a key adoption feature for non-technical users).

**Interaction & exploration mechanics:** variable-to-channel mapping via REDUCED-OPTION pull-down menus (rules filter incompatible channels — the advisor as "artificial assistant"); select-and-highlight a word or relation throughout the poem; Gaussian focus+context zoom (select a rhyme → focal regions stay full-resolution, rest downsampled); click a word to reveal its position in the whole poem; four switchable layout algorithms.

**Scale limits & anti-patterns:** designed for single long documents; 26 variables is the explored maximum; connection lines over symbols cause heavy clutter in organic layout (mitigated by side placement + y-offset); arc height alone cannot separate dense groups; assumes word-order-preserving text (not bag-of-words corpora).

**Modern implementation stack:** Python: spaCy for POS/NER per-token features; rhyme/phonetics via `epitran` (IPA transcription — modern replacement for hand-rolled text-to-phonetics) + custom rhyme graphs; the four-rule scoring as a small config-driven module (requirement/capability vectors as dictionaries); layout math (sequential, downsample, Gaussian F+C) as pure functions over token widths. JS: D3/SVG with arc diagrams (`d3.linkHorizontal`), canvas for the token strip at 10⁴+ tokens, focus+context via a brushable Gaussian x-scale. The rule-advisor pattern itself is the reusable asset: any close-reading tool for non-technical users should ship legal-mapping filtering + auto-generated rationale legends instead of a free encoding panel.

**Gotchas & validation:** derive variables from domain experts BEFORE choosing channels (the source's questionnaire-first pipeline is what makes the view meaningful, not the arcs); respect the spatial-separation rule — mixing variable domains in one region was the failure mode the rules prevent; check channel capacity numerically (categorical variables on ordered channels waste accuracy); validate rhyme/feature extraction on a sample before rendering 26 variables on top of it.

---

## Pattern 8: Typographic Channel Encoding (Lists, Skimming Text, Set Views)

**Visual idiom:** Type-as-channel: font-specific attributes (weight, italic, case, underline length, spacing, family, baseline shift, delimiters) used as EXTRA visual channels that encode multiple quantitative or categorical dimensions INSIDE text labels and lists without consuming layout space. Three instantiation levels from the evidence: (1) skimming-weighted text bodies, (2) result/facet lists with typographic data bars, (3) labeled macro-views (maps, graphs, Venn/mosaic/set diagrams) where labels carry the data.

**Evidence:** `font-attributes-data-encoding` — Brath & Banissi 2014, "Using Font Attributes in Knowledge Maps and Information Retrieval" (no DOI; cards Brath2014_1 and Brath2014_2 are duplicate renderings of the same paper, extraction equivalent). `typographic-sets-font-attributes` — Brath & Banissi 2016, "Typographic Sets: Labeled Set Elements with Font Attributes" (no DOI; cards Brath2016_1 and Brath2016_2 are duplicate renderings). Four set instantiations: Typographic Venn of the US Senate, Typographic Mosaic of Titanic survivors (1308 passengers), Typographic Graph of the NRC emotion lexicon (4463 words × 8 emotions), Typographic Cartogram of country risks (140 of 256 possible set relations realized).

**When to use / When NOT to use:**
- *Use when:* space is at a premium (financial terminals, dense news lists, narrow facet panels); you need 2–4 encoded dimensions per text label; a labeled alternative to choropleths where small regions must stay visible and identifiable; set-view elements must be individually identifiable (names matter) with >2 attributes and no extra glyphs; viewers tolerate zoom for 6pt text.
- *Avoid when:* viewers lack typography literacy or the font/rendering environment can't express the attribute levels; precise quantitative reading is required (typographic channels are less accurate than position/length scales); elements are anonymous counts (dots suffice); the audience must decode many attributes without legend/tooltips; the language lacks the required font attributes (no case in some scripts; logographic words block per-character encoding and inter-character spacing); area-accurate proportional reading dominates.

**Data prerequisites:** text labels of controlled length (names, codes) or word-level values for skimming; per-item quantitative/categorical metadata for each encoded dimension (readership, citations, author counts, matching-item counts, health indicators; set-membership vectors + per-element attributes). External lexicons usable as data sources (source: NRC emotion lexicon 4463 words × 8 emotions + polarity; AON country risk types; US Senate biography attributes).

**NLP preprocessing pipeline:**
1. Enumerate available typographic attributes and map each to a base channel (weight → size/intensity; italic → shape; family → shape; case → shape), consulting channel-effectiveness heuristics (ordered/quantitative → size-like channels first).
2. Assign ONE attribute per data dimension; prefer integrality-safe, non-confusable pairs (weight + underline are separable; case and font family BOTH use the shape channel — overload risk).
3. Normalize label lengths before area-encoding layouts (source: full names reduced to given-name + surname, 36.7 → 13.9 chars average, removing a 67% length bias; or fixed-width 3-letter ISO codes with per-character attribute application — 3 chars × 3 attributes ≈ 9+ sets).
4. Word-frequency analysis for skimming text: weight least-frequent/salient words; proper-noun/enumeration/unusual-word detection for fact-finding; POS-based de-emphasis (italicize articles/pronouns); optional domain-vocabulary weighting.
5. For proportional encoding: fraction of a headline's characters rendered bold ∝ numeric magnitude; underline length ∝ quantity in facet lists (fat-font style); cap by the shortest headline (fix: append lead-sentence text).

**Visual encoding specification:**
- *Font weight:* ordinal/quantitative values — up to ~6 screen weights, ~4 reliably distinguishable (e.g., multiple terms served in a legislature).
- *Italic/oblique:* a second ordered variable (HIV prevalence; party lean — right-leaning Republican, left-leaning Democrat; women).
- *Case:* a third ordered variable (lower → mixed → two caps → all caps; life expectancy; age >65 ALL CAPS; town/village).
- *Underline:* quantity in lists (length ∝ count); graduate degree (or fear in the emotion graph); dotted underlines mark query terms.
- *Family/texture:* categorical (ethnicity/country: sans default, curvy Latino, serif Asian-American, rectangular African-American; blackletter = anger via heavy-metal association); small caps = anticipation; baseline shift = joy (bouncy); exclamation mark = surprise.
- *Color:* remains available as an ADDITIONAL channel on labels (gender blue/magenta; sentiment green positive / red negative / blue neither / amber both; mosaic backgrounds cranberry/forest-green vs orange/chartreuse; green survived / red died).
- *Quantity strategy for set views:* stacked-label HEIGHTS for comparison (height beats area estimation per Cleveland & McGill); box area = segment quantity (measured area error worst 85.6% for tall-box orientation on a 7-member segment); minimum box = one text line high, one word wide.
- Legend needs: attribute-decode legend + tooltips showing full membership + attribute on/off toggles + browser find for element search.

**Interaction & exploration mechanics:** skimming-weighted paragraphs let readers dip into high-contrast (rare, salient) words; lists stay fully readable at fixed size (≥6pt at 96dpi) while carrying data; labeled macro-views support VISUAL MULTI-ATTRIBUTE QUERIES across simultaneously encoded attributes (source example: "high HIV (italics) + short lives (lowercase) + high health spend (ultrabold)" → Rwanda, Sierra Leone); set views read at two scales — macro: text blocks as even typographic "color"/texture for area comparison (3rd-class death rate immediately obvious); micro: 6pt readable names link to biographies; homogeneous vs heterogeneous clusters distinguished instantly by attribute similarity (Gestalt); in graph layouts, links are de-emphasized so label clusters remain visible, and collision layout assumes WIDE (not square) aspect-ratio labels.

**Scale limits & anti-patterns:** font weight reliably supports only ~4 distinguishable levels; short-term memory (3–7 items) makes decoding 10 simultaneous attributes hard; case + family channel collision (both shape); no definitive ranked list of typographic channels exists — usability testing required; font rendering quality varies by device; formal evaluation studies still lacking (source's own admission); proportional bold length capped by shortest headline.

**Modern implementation stack:** CSS is the natural renderer: `font-variation-settings`/variable-font weight axes give more than the 6 legacy screen weights (but respect the ~4 reliably DISTINGUISHABLE levels for analysis, not just rendering); `font-style`, `font-variant-caps`, `text-decoration-style/length`, `font-stretch`, `font-family` cover the attribute set; D3/Canvas text rendering for labeled maps with overlap-removal that preserves local proximity (label-only spatial layouts with ISO codes instead of shapes). For set views: ECharts/D3 Venn-mosaic hybrids or custom canvas with per-character attribute runs on monospace 3-letter codes. Validate information density the source's way: readable items × perceivable levels per plot area, plus 1–4 desirability/ease surveys with informants.

**Gotchas & validation:** never rely on typographic channels for PRECISE quantitative reading (they are comparison/identification channels); test attribute levels on your target rendering stack (device font rendering varies); watch language constraints early (case-insensitive scripts break the case channel); when encoding per-character on fixed codes, verify monospace alignment; keep one attribute per dimension and avoid double-booking the shape channel.

---

## Pattern 9: Organic Writing-History DAG

**Visual idiom:** A plant/growth metaphor for how a document was WRITTEN: the document grows organically from a root (empty document); insertions are new growth that OPENS space (a stylized multiplexer glyph whose arc length ∝ characters inserted); deletions SUBMERGE space (fade + inward fall toward the center — "nothing is really deleted but submerged"); phototropism bends growth upward; the whole life history fits in ONE image, replayable as animation over time.

**Evidence:** `organic-visualization-document-evolution-keystroke-history` — Perez-Messina, Gutierrez & Graells-Garrido 2018, "Organic Visualization of Document Evolution" (ACM IUI 2018), DOI 10.1145/3172944.3173004. Pilot: 60 student Google-Doc assignments; 5 analyzed in depth (312–5,242 words; 1,307–15,411 operations). Findings: branching structure MIRRORS the text's hierarchy (cover/body/bibliography splits; paragraph-level "one big branch" essays); three process dimensions exposed — general STRATEGIES (linear writer vs draft-and-rewriter with a completely "dead" branch vs structure-planner), LOCAL EDIT DENSITY (highest around deletion of a pasted-from-elsewhere chunk; very long arcs = copy/paste), and SESSION HETEROGENEITY (single-color branches = one-session writing; multi-color appendices = later rereads).

**When to use / When NOT to use:**
- *Use when:* analyzing how a document (or a student's assignment) was WRITTEN rather than what it says — writing-process research, pedagogical assessment, revision-behavior studies; you have keystroke/burst-level revision logs for one document up to moderate size; you want a single-image overview of total work, strategy, and edit hotspots; you want history-based natural segmentation of a text (branches = thought threads).
- *Avoid when:* the document is very large without layout fixes (branch overlap); you need corpus-level comparison across many documents (no aggregate view); the editing log is coarse (version-level only — use History Flow-style diffs instead); deletions must be precisely reconstructable (spanning-tree limitation); the goal is content analysis (use the product-side tools of references 01–04); real-time collaborative multi-cursor analysis.

**Data prerequisites:** keystroke-granularity editing logs (source: Google Docs revision histories via the Docs API); operations = insertions/deletions with timestamps and cursor positions. Input granularity: operation → burst → document history.

**NLP preprocessing pipeline:**
1. Aggregate keystroke events into LINEAR KEYSTROKE BURSTS — runs of adjacent operations between two VOLUNTARY cursor moves (per the S-notation lineage). This single step removes typographical noise (immediate insert-delete corrections) and yields coherent, interpretable units; keep raw events for drill-down.
2. Model the history as an operation DAG anchored at PLACES OF INSERTION (POIs = cursor positions between characters): empty document = root node (creation time + single edge = the only POI); an insertion of n characters at a POI spawns an operation node and n+1 new edges/POIs (recursive growth); a DELETION of m characters bundles m+1 adjacent edges back into one operation node — collapsing hierarchy levels and turning the tree into a general graph.
3. Reorder bursts SPATIALLY (not temporally) as puzzle pieces joined at POIs.
4. Filter incomplete/low-complexity logs before analysis (the pilot excluded most documents for this reason).

**Visual encoding specification:**
- *Layout:* organic tree growth — vertical growth upward (time-ish), horizontal placement by relative POI within the parent glyph; child glyphs sit ON TOP of parent glyphs at their originating POI (containment = spatial stacking); adjustable "phototropism" upward bias prevents spiraling; arc radius DOUBLES when its center angle exceeds π (legibility guard); arc-length-to-node-size ratio dynamically adjustable.
- *Arc length:* ∝ number of characters inserted (glyph size = text volume).
- *Color:* CYCLIC 8-COLOR categorical palette = writing SESSION (day) of node creation — single-color branches = one-shot writing; multi-colored appendices = iterative revision (session heterogeneity as an at-a-glance workload signal).
- *Deletion encoding:* submersion, not presence — affected arc regions fade in opacity and fall inward toward the center (no separate mark); deleted content remains perceptible as a ghost.
- *Glyph family:* insertion glyph = stylized MULTIPLIER (one POI splits into many) — glyph geometry mirrors operation semantics; support lines anchor arcs.
- Legend needs: session palette → day mapping; glyph-selection reveals branch text (deleted + active children) in S-notation-like form — the image doubles as a text browser.

**Interaction & exploration mechanics:** analysis workflow: view raw organic visualization → identify the BRANCHING STRUCTURE (manual branch color highlighting) → each branch maps to a portion of the final text (natural segmentation following the thread of thought) → inspect branch content via glyph selection → note branch LENGTH (volume written), BREADTH (forking), and IMPORTANT DELETIONS → interpret in document context. Operators: animation over time (development playback), phototropism + size-ratio sliders (global shape), glyph selection → branch text, hide/show tree parts. Diagnosis recipes: linear (few branches, no deletions) / draft-and-rewrite (dead branches from which live ones grow) / structure-planner (branch tree mirrors the prescribed outline); work location from density+color (long arcs = copy/paste; dense multi-color clusters around deletions = revision hotspots).

**Scale limits & anti-patterns:** BRANCH OVERLAP is the binding constraint — large documents become unanalyzable without glyph space-awareness + interactive expansion (future work); deletion representation is incomplete (rendering is a spanning tree → non-unique representation); branch-structure coloring is currently a manual analysis step; pilot limited to student course assignments (genre diversity limited); keystroke data availability depends on the platform; single-document scope.

**Modern implementation stack:** Python: Google Docs revisions API (or `diff-match-patch`/Myers diffs over version snapshots for non-Docs sources) to extract the operation stream; burst aggregation as a cursor-gap thresholding pass; DAG construction in `networkx` (nodes = operations, edges = POI topology); organic layout via a custom force-free radial/stacking model or `d3-hierarchy` tree with POI-positioned children. JS: D3/SVG with animated path morphs for submersion (opacity + inward translation), a cyclic 8-hue `d3.schemeTableau10`-class palette for sessions, and playback via `d3.transition` on the operation timeline. The transferable core is the burst→DAG→open/close-space model; the plant aesthetic is optional dressing. Automating branch detection (the manual step) is the natural modern extension — branch structure doubles as a history-based topic segmenter.

**Gotchas & validation:** validate that detected branches mirror the text's actual sections/paragraphs before interpreting strategy (the source's case studies did exactly this); acknowledge the spanning-tree non-uniqueness when reconstructing deletions; treat session colors as a WORKLOAD signal, not a content signal; for pedagogy, pair the view with branch-content inspection (length/breadth/deletions) rather than reading the picture alone.

---

## Cross-references

- **references/01-corpus-profiles-and-lexical-eda.md** — start here when the question is corpus-level rather than per-document; Pattern 1's staged validation feeds every profile in this file.
- **references/02-semantic-spaces-embeddings-and-topics.md** — when gist-icon shapes or card term-clouds need coordinate-space semantics: embeddings, distance maps, interactive topic refinement; also supplies the modern concept-ordering for Pattern 1.
- **references/03-temporal-evolution-and-event-streams.md** — when documents carry timestamps or you need the time dimension of word trees (transcript corpora), SeeSoft statistics over time, or revision-session timelines.
- **references/05-sentiment-opinion-and-stance.md** — sentiment/aspect scores are ready-made DOI functions for Pattern 4 thumbnails and per-line statistics for Pattern 3 listings.
- **references/06-networks-entities-and-conversation.md** — Pattern 6's negative result applies here: before building word/co-occurrence networks, ask what a clause-frame or document-profile view answers that a network cannot.
- **references/07-comparison-and-alignment.md** — when documents must be compared against each other or against a reference style: ScatterText, stylometric fingerprints, alignment views (the word tree's unbuilt A/B overlay belongs to this family).