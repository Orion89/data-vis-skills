# Visual Design Systems & Perception Theory for Data Stories

This reference provides scientific guidelines, cognitive principles, and structural layouts to design clear, accessible, and high-impact visual data stories.

---

## 1. The 3 "F" Visual Transformation System

When transitioning from the **Exploratory Phase** (dense charts for self-analysis) to the **Explicative Phase** (clear visuals for stakeholders), apply the **Foundation, Focus, Forward** framework:

```
[ FOUNDATION ]  ➔  Ensure scientific scale, logical axis, and clear labels.
      ↓
  [ FOCUS ]     ➔  Direct eyes instantly with contrasting colors & callouts.
      ↓
 [ FORWARD ]    ➔  Deliver active headers, clear conclusions, and next steps.
```

1. **Foundation (Fundamentación):**
   * *Chart Selection:* Lines for continuous trends over time; bars for comparing discrete categories.
   * *Keep It Clean:* Avoid box plots, dense error bars, or scatter matrices when presenting to executives.
   * *Scale Rigor:* Never truncate the Y-axis on bar charts (distorts magnitude perception). Ensure changes in units (absolute vs. relative) are explicitly labeled and logical.
2. **Focus (Focalización):**
   * *Neutrals + Accent:* Paint the baseline series or secondary data points in light gray. Use a single bold accent color (e.g., Blue) to highlight the specific data point of interest.
   * *Anotations over Legends:* Avoid detached legends. Direct label the lines or bars. Include clear horizontal benchmark lines showing target goals or historical averages.
   * *Accessibility:* Design with daltomism (color blindness) in mind. Avoid relying solely on green/red coding; instead use text labels, thick/dotted lines, or signs (+/-).
3. **Forward (Orientación a la Acción):**
   * *Action Titles:* Replaces passive descriptors (e.g., "Distribución de Ventas 2026") with active, value-driven conclusions (e.g., "Las ventas cayeron 12% en tiendas retail, sugiriendo reasignar recursos a e-commerce").
   * *Call to Action:* Close every visual with a clear question, strategic recommendation, or operational next step.

---

## 2. Cleveland & McGill's Perceptual Hierarchy

When encoding numerical variables, align them with the human brain's natural capacity to decode visual cues accurately:

```
[MOST ACCURATE]  ➔  1. Position along a common scale (e.g., X/Y scatterplot)
                    2. Position along non-aligned scales (e.g., side-by-side charts)
                    3. Length (e.g., bar chart)
                    4. Direction/Slope (e.g., line chart showing trend change)
                    5. Angle (e.g., pie chart - difficult to compare precisely)
                    6. Area (e.g., bubble chart - hard to evaluate exact magnitude)
[LEAST ACCURATE] ➔  7. Color (hue, saturation, luminance - weakest for exact quantities)
```

### Strategic Directive
* **Do not use color alone for precise numeric comparisons.** Use color primarily for:
  1. Categorizing discrete groups.
  2. Directing focal attention to a single series or point.
  3. Representing spatial density (heatmaps) or continuous ranges (diverging gradients).

---

## 3. Gestalt Psychology in Data Visualization

Reduce the audience's cognitive load by organizing visual elements according to Gestalt laws:

1. **Law of Proximity (Proximidad):** Place labels, notes, or explanatory text directly adjacent to the corresponding data points or bars. Eliminate separate legend tables that force the eye to scan back and forth.
2. **Law of Enclosure (Encerramiento):** Use light gray shaded bounding boxes (`bounding boxes`) to group anomalous clusters, periods of economic crisis, or strategic product launches.
3. **Law of Similarity (Semejanza):** Elements sharing the same color, size, or shape are automatically perceived as related. Keep color meanings identical across different charts.
4. **Active White Space (Espacio Negativo):** Leave ample negative space around critical insights to establish visual hierarchy and prevent information saturation.

---

## 4. Color Mapping Taxonomy

Assign color palettes based on the statistical nature of your data variables. Always pass the **Grayscale Test (Prueba de Escala de Grises)**: convert the chart to black and white; if the data patterns disappear or look non-monotonous, the palette is invalid.

```
       [ SEQUENTIAL ]   ➔ Uniform luminance gradient (e.g., light blue to dark blue).
             ↓            *Avoid Rainbow / Jet colormaps (luminance is non-monotone)*
       [ DIVERGENT ]    ➔ Clear neutral midpoint (0%, equilibrium) radiating out
             ↓            into two contrasting bold tones (e.g., red/blue).
       [ CATEGORICAL ]  ➔ Equal brightness/luminance, varying only in Hue (color).
                          *Prevents suggesting a category is larger than another*
```

### Semantic Associations of Color Harmonies
* **Analogous Harmony (Continuity):** Use neighboring colors on the color wheel (e.g., teal, blue, green) to represent series that share the same origin, strategic division, or direction.
* **Complementary Harmony (Polarity/Tension):** Use opposite colors on the wheel (e.g., orange and blue) to emphasize strategic tension, such as *Costs vs. Revenues* or *Company vs. Direct Competitor*.

---

## 5. De-cluttering Rules & Visual Hygiene

* **The "Christmas Tree" Antipatron:** Never highlight every variation across your charts in red and green. If everything is highlighted, nothing is highlighted. Keep all categories in gray and highlight only the critical *exceptions*.
* **Prohibit Multiple Pie Charts:** Never compare percentages across two or more separate pie charts. The eye struggles to evaluate angles across different baseline positions. Replace them with side-by-side or stacked bar charts.
* **The "Gray + Blue" Standard:** Default to styling charts in clean, soft neutral grays (`#d1d5db` or `#888888`), and use a single prominent **Blue** (`#0066cc`) for the specific data line, bar, or marker that carries your central insight.
* **Maximize the Data-Ink Ratio:** Strip out heavy borders, saturated gridlines, redundant axis tick marks, and 3D effects. Every pixel of ink should represent actual data or context.

---

## 6. Slide Layout Architecture & Progressive Layering

### Executive Slide Layout (Three-Layer Rule)
Every slide in an executive presentation must follow this top-down vertical structure:

```
+-------------------------------------------------------------------------+
| [LAYER 1: ACTION TITLE] (Active, value-driven conclusion header)         |
+-------------------------------------------------------------------------+
| [LAYER 2: CENTRAL VISUAL]                                               |
|  - Clean chart following the Gray+Blue standard.                        |
|  - Gestalt labels placed directly on data points.                       |
|  - Light-gray bounding boxes highlighting the anomaly.                  |
+-------------------------------------------------------------------------+
| [LAYER 3: CAUSAL FOOTER / CTA] (Next steps, impact, or key question)    |
+-------------------------------------------------------------------------+
```

### Progressive Layering (Revelado Progresivo)
When presenting complex datasets live (sincronous presentations), introduce information in three distinct layers to manage cognitive load:

1. **Layer 1: The Frame (Estructura):** Show empty charts with axes, variables, and titles. Explain *what* you are measuring and *why*.
2. **Layer 2: The Baseline (Datos Atenuados):** Fade in the complete dataset in soft grays. Give global context without highlighting peaks.
3. **Layer 3: The Story (Foco Narrativo):** Bring in your accent color, horizontal benchmarks, and direct text callouts to expose the specific anomaly, tension, and resolution.
