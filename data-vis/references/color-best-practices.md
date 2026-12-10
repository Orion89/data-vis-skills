# Color Best Practices for Data Visualization

This guide covers the strategic use of color to enhance clarity, accessibility, and narrative in data visualizations.

## 1. Selecting the Right Color Scale

The choice of color scale should be driven by the type of data being visualized.

### Qualitative (Categorical) Scales
- **Use**: Nominal data (categories with no inherent order, e.g., countries, industries).
- **Rule**: Use distinct **hues** (red, blue, yellow).
- **Tip**: Limit hues to 3-5 to avoid "confetti" effects. Ensure colors are equally "weighted" (similar saturation/brightness) unless highlighting.

### Quantitative (Ordered) Scales
- **Sequential**: 
    - **Use**: Data with a clear order and magnitude (e.g., population, temperature).
    - **Rule**: Use gradients from light to dark.
    - **Tip**: Multi-hue gradients (e.g., light yellow to dark blue) increase contrast and distinguishability.
- **Diverging**:
    - **Use**: Data with a meaningful center point (e.g., zero growth, 50% vote, median).
    - **Rule**: Two sequential gradients meeting at a neutral midpoint.
    - **Tip**: Emphasizes extremes at both ends.

## 2. Functional Gray
**Gray is the most important color in data vis.**
- **Context**: Use gray for grid lines, axes, and background elements.
- **De-emphasis**: Color everything in gray except the data point you want the reader to focus on.
- **Subtlety**: Gray allows primary colors to stand out more effectively.

## 3. Accessibility & Medium
- **Lightness Range**: Ensure your color scale has a wide range of lightness. This makes it readable for colorblind users and in black-and-white prints.
- **Contrast Ratio**: Light colors must be dark enough to meet at least a **3:1 contrast ratio** against the background for key data elements.
- **Double Encoding**: Don't rely on color alone. Use position, labels, or patterns alongside color to convey meaning.
- **Cultural Context**: Be aware of color meanings (e.g., red can mean "bad/loss" in Western markets but "good/gain" in some Asian markets).

## 4. Color Consistency Levels
Maintain hierarchy in color selection:
1. **Level 1 (Exact Brand)**: Primary brand colors for main narrative elements.
2. **Level 2 (Rough Semantic)**: Colors with intuitive meaning (e.g., blue for water, green for profit, red for debt).
3. **Level 3 (Arbitrary)**: Distinct hues or shades for differentiating subcategories without specific meaning.

## 5. Nuance vs. Readability
- **Classed (Bracketed)**: Better for static maps/reports where readers need to read specific value ranges. Keep classes few (4-7).
- **Unclassed (Continuous)**: Better for showing fine nuances and the "shape" of the data, especially in interactive charts with tooltips.
- **Interpolation**: The way colors transition in a gradient affects perception; choose an interpolation that aligns with your data's distribution.
