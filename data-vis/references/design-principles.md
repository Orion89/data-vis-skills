# Design Principles for Data Visualization

Universal rules for creating clean, effective, and low-friction visualizations.

## 1. Encoding Effectiveness
Prioritize visual attributes that humans perceive most accurately for quantitative values:
- **Primary (Most Accurate)**: 2-D Position and Line Length.
- **Secondary (Less Accurate)**: Size (Area/Volume) and Color Intensity (Lightness).
- **Rule**: Always use position or length to encode your most important quantitative variable.

## 2. Categorical Scale Types
Identify the nature of your categorical data to choose the right chart and order:
- **Nominal**: Unordered items (e.g., Departments). **Rule**: Sort by value to aid comparison.
- **Ordinal**: Items with inherent order (e.g., Small, Medium, Large). **Rule**: Respect the natural order.
- **Interval**: Quantitative ranges (e.g., Age 0-10, 11-20). **Rule**: Intervals **must be equal** to avoid misleading the reader.

## 3. Chart Selection by Message
Match the chart type to the specific message you want to communicate:
- **Nominal Comparison**: Use **Bars** (horizontal for long labels, vertical otherwise).
- **Time-Series**: Use **Lines** to show patterns/trends; use **Bars** to emphasize individual values. *Always place time on the horizontal axis.*
- **Ranking**: Use **Bars**. Sort descending to highlight high values, ascending for low values.
- **Part-to-Whole**: Use **Bars** or **Stacked Bars**. *Avoid pie charts* unless you have <3 slices and the differences are extreme.
- **Deviation** (Comparing to a target/baseline): Use **Lines** or **Bars** with a clear **reference line**.
- **Distribution**: Use **Histograms** (vertical bars) for frequency or **Lines** for continuous patterns.
- **Correlation**: Use **Scatter Plots** (Points). Add a trend line to clarify the relationship.

## 4. Data-Ink Ratio
**Maximize the Data-Ink Ratio**: A large share of the ink used should represent actual data information.
- **Reduce Noise**: Remove unnecessary grid lines, borders, tick marks, and 3D effects.
- **Simplify**: If a chart can be understood without a legend (via direct labeling), remove the legend.

## 5. Visual Hierarchy
Guide the viewer's eye in a specific order:
1. **Highlight**: The most important data point (use saturated color or larger size).
2. **Context**: Supporting data (use functional gray or thinner lines).
3. **Reference**: Axes and labels (minimalist and non-distracting).

## 6. Cognitive Load
Reduce the mental effort required to process the visualization.
- **Round Numbers**: Use "184K" instead of "184,051".
- **Direct Labeling**: Place labels as close to the data as possible (e.g., at the end of lines in a line chart).
- **Alignment**: Keep text horizontal. Avoid vertical or diagonal labels that are hard to read.
- **Emphasis**: Focus on the 'Top 10' or 'Bottom 10' to make dashboards actionable.
