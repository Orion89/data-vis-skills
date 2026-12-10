---
name: dashboard-ui-engineering
description: Design, architect, build, refactor, or review contemporary, perceptually accurate, and UX-driven dashboard frontends across any UI framework or visualization library. Use whenever asked to create or improve dashboard UIs, analytics views, BI interfaces, KPI scorecards, executive monitors, or data visualization frontends (disenar o desarrollar frontends de dashboards).
---
# Dashboard UI Engineering

Design and build clear, trustworthy, and perceptually accurate dashboard frontends across any framework or charting library (React, Vue, Svelte, Next.js, Dash/Plotly, Streamlit, D3.js, ECharts, Recharts, Vega-Lite, or vanilla HTML/CSS/SVG).

## When to Use

- Designing or implementing new analytical dashboards, executive summaries, or operational monitoring views.
- Selecting chart types, visual encodings, color systems, or responsive grid layouts for data-intensive interfaces.
- Refactoring cluttered, slow, confusing, or visually misleading dashboards into clean, intuitive frontends.
- Reviewing dashboard frontend code for perceptual accuracy, UX flow, accessibility, and async state resilience.

## Core Philosophy: UX & Storyframing Over Linear Storytelling

Dashboards are not slide presentations or linear data journalism stories. They are recurring, non-linear analytical interfaces navigated independently by diverse users whose questions change on every refresh.

- **Design for storyframing, not predetermined narratives:** Structure the interface like a clear cartographic map with landmarks and signposts so users uncover their own insights rather than forcing a single static conclusion.
- **Apply Shneiderman's Visual Information-Seeking Mantra (Progressive Disclosure):**
  1. **Overview first:** Display top-level KPI scorecards (Big Ass Numbers / BANs) above the fold.
  2. **Zoom and filter:** Follow with primary trend and breakdown visualizations paired with intuitive filters.
  3. **Details-on-demand:** Place granular diagnostics, scenario simulators, and large exportable tables behind tabs, drawers, modals, or drill-through views rather than cramming everything onto one screen.
- **Design for the actual end user, not just the requester:** Account for user data literacy and data-access permissions (such as Row-Level Security). Never place a regional breakdown chart on the primary overview if most users only have access to a single region and will see a single lonely bar.
- **Reverse-engineer needs and guard scope:** When stakeholders ask for giant raw tables or copy-paste spreadsheet layouts, identify the decision they need to make and negotiate trade-offs between widget density, real-time freshness, and rendering speed.

## 1. Visual Encoding & Tool-Agnostic Chart Selection

Choose visualizations by mapping data types to perceptual encodings rather than picking from rigid chart templates.

### Evaluate Three Criteria Before Rendering

- **Expressiveness:** Ensure the chosen visual mark can represent all data facts without implying false relationships (for example, never encode quantitative magnitudes using categorical shapes).
- **Effectiveness (Perceptual Accuracy Hierarchy):**
  - **Quantitative (numeric) data:** Position on a common scale > Aligned length > Angle and slope (decided against an imaginary horizontal baseline) > Area > Color luminance.
  - **Ordinal data:** Position > Ordered luminance or saturation > Size.
  - **Categorical (nominal) data:** Position > Color hue > Connection > Texture. Avoid area fill textures on screens because they induce distracting Moire patterns; reserve dashed or dotted line textures strictly for thresholds and reference baselines.
- **Audience calibration:** Match visual complexity to user literacy. Default to bar charts, line charts, KPI cards, and clean summary tables for general business audiences. Reserve scatterplots, slope charts, box plots, and multi-series combo charts for analytical or technical users.

### Never Waste Position

Position is the strongest perceptual channel. Use it deliberately on every categorical axis:

- **Sort meaningfully:** Always sort categorical bar charts by metric value (descending or ascending), chronological order, or domain hierarchy. Never leave bars in raw ingestion order or arbitrary alphabetical order ("Alabama/Albania first"), which destroys spatial comparison.
- **Keep cluster order canonical:** In grouped or clustered bar charts, preserve a fixed category order across every cluster so readers decode series by position without repeatedly scanning the legend.

### Practical Chart Mapping Rules

- **Change over time (3 or more periods):** Line chart (combines Connection with Angle/Slope).
- **Two-point time comparison:** Slope chart or paired bar chart.
- **Outliers, clusters, and bivariate correlations:** Scatterplot (Position on both X and Y axes).
- **Comparisons where a zero baseline is invalid:** Cleveland dot plot (Position on a common scale without distorting bar lengths).
- **All other quantitative comparisons:** Bar chart anchored strictly at a zero baseline. Use horizontal bars when category labels are long to prevent rotated or truncated text.
- **High-caution charts (Pie/Donut, Sankey, Chord, Treemap, Ternary, Choropleth Maps):** Use only when part-to-whole or flow structure is essential and category count is low (5 or fewer slices for pie/donut). Replace geographic maps with sorted bar charts whenever regional labels suffice, since maps force lower-accuracy encodings like circular area or color hue.
- **Clean combo charts:** Combine compatible encodings (such as bars with target dot markers or bars with a trend line) to increase data density only when axes remain unambiguous and within audience literacy.

## 2. Information Hierarchy & Visual Attention Guidance

Design is for guiding the reader's eye, not decoration. Prevent "data puke" by establishing a clear visual reading order and predictable interaction cues.

- **Honor natural scanning trajectories:** Lay out views top-to-bottom and left-to-right following natural F-pattern and Z-pattern reading flows.
- **Use size and visual weight intentionally:** Render top-level KPI numbers largest, primary analytical charts at medium-high visual weight (60% to 70% of canvas area on a 12-column responsive grid with 16px to 24px gutters), and secondary detail widgets smaller and denser below.
- **Cap simultaneous widget density:** Keep primary views focused (typically 5 to 9 visual components) so users grasp status within seconds.
- **Make interactivity visible and self-explanatory:**
  - Never hide drill-throughs, cross-filters, or detail panels behind secret right-click context menus. Expose explicit buttons, tabs, or clickable row affordances with clear hover states.
  - Add brief, actionable microcopy hints where helpful (for example, "Click any bar to filter views below").
  - Update chart subtitles or filter badges dynamically so users always see which filters are currently active.
  - Provide persistent navigation bars and breadcrumbs in multi-page dashboards so users always know where they are.
- **Include trust metadata:** Display data freshness timestamps (such as "Updated Nov 22, 2026 09:00 UTC"), non-obvious data sources, and concise tooltips defining custom or domain-specific KPIs.

## 3. Color Theory, Contrast & Accessibility

Color dominates visual perception: readers perceive color before shape, and every pixel of color carries information. Never use color intensity alone to encode subtle numeric differences across non-adjacent areas due to simultaneous contrast illusions (reserve sequential color scales for heatmaps or maps).

### 4-Step Color System Workflow

1. **Start with a neutral or desaturated base:** Begin with neutral grey as the default mark color (leaving maximum visual headroom for highlighting), or choose a primary/secondary brand hue. Avoid raw saturated web primaries (`#0000FF`, `#FF0000`); tune saturation and lightness for comfortable screen reading.
2. **Add colors incrementally:** Introduce additional colors one by one only when a distinct semantic role requires them, using brand guidelines or color wheel harmonies (complementary for focal highlights, analogous or monochromatic for related series).
3. **Assign fixed semantic meaning and cap palette size:** Bind each color to a consistent role (primary series, comparison/prior-period series, interactive controls, semantic alerts). Limit palettes to 3 main colors (with shades) for executive polish, 5 max for categorical encoding (Miller's Law), and never exceed 7 categorical hues.
4. **Enforce cross-view consistency:** Keep the exact same color mapping for the same metric or category across every chart and page. Similar things must look similar; different things must look different.

### Contrast & Perceptual Accessibility Rules

- **Use "just right" contrast:** Avoid faint low-contrast grey text (unreadable on poor monitors or bright rooms) as well as harsh pure `#000000` on `#FFFFFF` (which causes eye strain during prolonged use). Prefer deep charcoal text (`#111827` or `#1E293B`) on soft off-white surfaces (`#F8FAFC` or `#FFFFFF`).
- **Tune luminance for color vision deficiency (CVD) and greyscale:** You can retain intuitive red/green alert semantics if you separate their lightness and saturation (such as a deeper, richer red paired with a lighter, desaturated green) so they remain distinct under CVD simulation, blue-light filters, and greyscale printing.
- **Test in black and white:** Check every multi-category chart in greyscale to prevent **accidental highlighting** (one category hue having far higher luminance contrast against the background than sibling categories, falsely appearing selected) and **accidental categorization** (two distinct categories collapsing into identical grey tones).
- **Deemphasize instead of shouting:** To draw attention to a critical insight or outlier, mute surrounding bars or lines to neutral grey rather than adding louder neon colors.

## 4. Contemporary UI Polish & Professional Trustworthiness

Dashboards are operational tools checked repeatedly; credibility and usability always beat short-lived "WOW" gimmicks.

- **Enforce strict grid alignment:** Align every card edge, chart title, axis baseline, and filter control along a disciplined grid. Misalignment immediately signals amateur implementation.
- **Separate UI chrome from data marks:** Never style buttons, filter pills, and navigation tabs with the exact same rectangular shape and primary blue fill as bar chart bars. Give interactive controls distinct tactile affordances (subtle elevation, input borders, hover transitions) and use functional icons paired with concise labels.
- **Replace heavy borders with tonal surfaces and whitespace:** Group related widgets using subtle background surface contrast and generous whitespace instead of heavy `1px` boxes and dense chart gridlines. Reserve crisp input borders for interactive filters to signal editability.
- **Keep geometry and shadows disciplined:** Use either sharp corners (for strict financial/analytical precision) or a consistent, subtle border-radius (`6px` to `10px`) across cards while keeping bar marks crisp. If using shadows, keep them subtle and directional from a single top light source.
- **Apply tabular numerals everywhere:** Set `font-variant-numeric: tabular-nums` on all KPI values, axis ticks, tooltips, and table columns so digits align vertically and never jitter during live updates.
- **Proofread copy and ban decorative chart-junk:** Eliminate typos in labels and headers, and avoid non-functional stock photos, portraits, or decorative illustrations that steal attention from data.

## 5. Frontend Architecture, Performance & Resilience

- **Responsive containers:** Bind chart dimensions dynamically via `ResizeObserver` or fluid CSS Grid tracks (`minmax(0, 1fr)`) rather than hardcoded pixel widths. Reflow multi-column grids cleanly on tablet and mobile viewports without clipping axis labels.
- **Eliminate raw errors and `(Blank)` states:** Roughly three-quarters of user complaints stem from overfiltering (combining incompatible filters that yield zero rows) or unhandled nulls. Never display raw `NaN`, `null`, `undefined`, or `(Blank)`; render formatted fallbacks (`0`, `-`, or "No matching records") with a one-click **Reset filters** action.
- **Implement explicit async UI states:** Build dedicated states for **loading** (geometry-matched skeleton placeholders), **empty results** (actionable guidance), and **errors** (scoped widget fallback with retry button so one failed query never crashes the whole page).
- **Protect rendering and query performance:** Aggregate, bin, or downsample high-cardinality series before sending points to SVG/Canvas renderers, and replace massive multi-scrollbar tables with paginated, searchable detail views.
- **Meet WCAG AA and keyboard standards:** Ensure at least 4.5:1 contrast for body text and 3:1 for graphical marks, keyboard-focusable filter controls, and descriptive `aria-label` or summary text on chart containers.

## Execution Workflow

1. **Clarify analytical intent, audience, and permissions:** Identify the core decisions supported, user data literacy, data-visibility rules (e.g., RLS), and target frontend stack.
2. **Map fields to encodings and chart types:** Classify fields as quantitative, ordinal, or nominal, and assign Position, Length, Angle/Slope, or Color Hue using the chart selection rules.
3. **Wireframe the layout skeleton:** Define the global filter bar, KPI strip, primary 12-column chart grid, and progressive-disclosure detail slots before applying visual styling.
4. **Implement modular components and resilient states:** Build responsive chart and KPI wrappers with `tabular-nums`, semantic color tokens, dynamic filter titles, and loading/empty/error states.
5. **Audit against quality gates:** Verify visual perception, greyscale contrast, responsiveness, and interactive edge cases before finishing.

## Common Pitfalls & Anti-Patterns

- **Truncated bar baselines:** Starting a bar chart axis above zero exaggerates minor differences. Switch to a dot plot or line chart when zero cannot be included.
- **Alphabetical category sorting:** Default database or alphabetical ordering hides rank order and wastes spatial position. Sort bars by metric value or logical domain sequence.
- **Overloaded or uncalibrated palettes:** Using 10+ colors or raw neon hues creates visual confetti and accidental highlighting. Cap categorical hues at 5 to 7 and deemphasize background series to grey.
- **Monochrome UI/chart collision:** Making buttons, filters, and data bars identical in color and shape confuses controls with data.
- **Giant unaggregated table dumps:** Dumping raw multi-column tables with nested scrollbars destroys hierarchy and performance. Summarize visually first and load granular rows on demand.
- **Exposed `(Blank)` or `NaN` states on filter intersections:** Always guard calculations and provide a visible filter-reset recovery path.

## Verification Checklist

- [ ] Every bar chart starts at a zero baseline and uses meaningful (non-alphabetical) sorting.
- [ ] Grouped bar charts preserve a consistent category order across all clusters.
- [ ] Categorical series use 7 or fewer hues, pass greyscale contrast checks, and use grey deemphasis for focal highlights.
- [ ] Interactive controls (filters, buttons, tabs) are visually distinct from data marks and never hide drill-through actions.
- [ ] All KPIs, axes, tooltips, and numeric table columns use `font-variant-numeric: tabular-nums`.
- [ ] Charts resize fluidly across desktop, tablet, and mobile viewports without clipping labels.
- [ ] Loading skeletons, empty-filter states (with reset action), error boundaries, and data freshness metadata are present and verified.
