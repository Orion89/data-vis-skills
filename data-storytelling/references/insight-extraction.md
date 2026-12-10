# Strategies for Explaining Insights (Gary Klein's Framework)

Extracting an insight is only the first step. To make an impact, you must explain *why* that insight occurred. This reference details four strategies adapted from Gary Klein's research in *Seeing What Others Don’t: The Remarkable Ways We Gain Insights*.

---

## 1. The Insight Extraction Pipeline

To move systematically from data collection to explaining a narrative, follow this four-step pipeline:

```
[1. Identify Key Data] ➔ [2. Explore Key Data] ➔ [3. Extract Insights] ➔ [4. Explain Insights]
```

1. **Identify Key Data:** Look at your raw collection and pinpoint the most critical information relative to the business (e.g., negative reviews, transaction spikes, or high return rates).
2. **Explore Key Data:** Visualize and plot the relationships or trends in the data (e.g., product ratings vs. percentage of returns).
3. **Extract Insights:** Formulate hypotheses and validate them using statistical analysis or exploratory viz.
4. **Explain Insights:** Apply one of the four strategies below to construct a coherent, logical conclusion that explains the underlying cause.

---

## 2. The Four Explanation Strategies

### A. Connection Strategy (Alineación de Detalles)
Focuses on combining disparate, essential data points to synthesize a brand-new conclusion.

* **Trigger:** You have aggregated metrics from different tables or sources.
* **Mechanism:** Use intuition and logic to bridge separate facts.
* **Example:** You have high return rates on one chart and negative reviews complaining about packaging size on another.
* **Explanation:** Connecting these pieces reveals that *incorrect sizing specifications* are driving both negative reviews and high return rates, threatening customer satisfaction.

#### Altair Visualization Example
```python
import pandas as pd
import altair as alt

# Load dataset
df = pd.read_csv('e-commerce_sales_dataset.csv')
color = '#0066cc'  # Neutral/Accent Color (Default: Blue)

# Chart 1: Product ratings and number of reviews
rating_reviews_chart = alt.Chart(df).mark_bar(color=color).encode(
    alt.X('product_rating:Q', bin=alt.Bin(maxbins=5), title='Product Rating'),
    alt.Y('number_of_reviews:Q', title='Number of Reviews'),
    tooltip=['product_rating', 'number_of_reviews:Q']
).properties(title='Product Ratings vs. Number of Reviews')

# Chart 2: Product ratings and percentage of returns
df['percentage_of_returns'] = df['returns'] / df['number_of_orders'] * 100
rating_revenue_chart = alt.Chart(df).mark_circle(color=color, size=100).encode(
    alt.X('product_rating:Q', title='Product Rating'),
    alt.Y('percentage_of_returns:Q', title='Percentage of Returns', scale=alt.Scale(domain=(0, 100))),
    tooltip=['product_rating', 'returns']
).properties(title='Product Ratings vs. Percentage of Returns')

# Combine charts horizontally and strip borders
final_chart = (rating_reviews_chart | rating_revenue_chart).configure_view(
    strokeWidth=0
).configure_axis(
    grid=False
)
final_chart
```

---

### B. Coincidence Strategy (Eventos Repetidos en el Tiempo)
Focuses on repeated events occurring simultaneously, raising hypotheses about an hidden common cause.

* **Trigger:** Raw sales numbers, transaction logs, or chronological trends.
* **Mechanism:** Analyze the repetitiveness of overlapping peaks or drops. Coincidences are intriguing but do not prove causality; they guide where to look next.
* **Example:** Orders for headphones spike dramatically every single Friday.
* **Explanation:** While it could be chance, the weekly recurrence suggests an external common driver (e.g., a local radio show, a specific commuter schedule, or weekly payroll patterns).

#### Altair Visualization Example
```python
import pandas as pd
import altair as alt

df = pd.read_csv('sales.csv', parse_dates=['date'])
df = df.melt(id_vars=['date'], var_name='product_category', value_name='number_of_orders')

# Setup base chart highlighting 'headphones' in blue, rest in gray
base = alt.Chart(df).encode(
    color=alt.Color('product_category:N', scale=alt.Scale(
        domain=['headphones', 'smartphone-covers', 'usb-cables'],
        range=['#0066cc', 'gray', 'gray']  # Blue accent, others neutral gray
    ), legend=None),
    opacity=alt.condition("datum.product_category == 'headphones'", alt.value(1), alt.value(0.4))
).properties(width=600, height=300)

# Line Chart
chart = base.mark_line().encode(
    x=alt.X('date:T', axis=alt.Axis(title=None)),
    y=alt.Y('number_of_orders:Q', title='Number of Orders'),
    strokeWidth=alt.condition("datum.product_category == 'headphones'", alt.value(4), alt.value(1))
)

# Line Labels (Removes separate legend, adheres to Gestalt Law of Proximity)
text = base.mark_text(fontSize=14, baseline='middle', align='left', dx=10).encode(
    x=alt.X('max(date):T'),
    y=alt.Y('number_of_orders:Q').aggregate(argmax='date'),
    text=alt.Text('product_category:N')
)

# Combine line and labels
final_chart = (chart + text).configure_view(strokeWidth=0).configure_axis(grid=False)
final_chart
```

---

### C. Curiosity Strategy (Exploración de Anomalías)
Triggered by an unexpected phenomenon in the data that violates general expectations, spurring exploratory brainstorming.

* **Trigger:** Sudden shifts, outliers, massive data gaps, or missing values.
* **Mechanism:** Dig deeper to satisfy analytical curiosity. Gather alternative datasets (e.g., demographic segments, weather patterns, competitor moves) to understand the anomaly.
* **Example:** An extreme, isolated spike in sales occurs only on March 25th.
* **Explanation:** Brainstorming and cross-referencing external data reveals a flash-promotion by an influencer, prompting the team to model demographic behavior during that peak.

---

### D. Contradiction Strategy (El Quiebre de Supuestos)
Occurs when two pieces of evidence conflict directly, challenging established conventional beliefs or standard industry theories.

* **Trigger:** Conflicting trend lines, contradictory variables, or counter-intuitive correlations.
* **Mechanism:** Identify and investigate the paradox. Contradictions disrupt status-quo thinking, leading to creative and breakthrough business solutions.
* **Example:** Product pricing increases, but instead of dropping, sales rise.
* **Explanation:** This direct contradiction of supply-and-demand economics forces a deeper explanation:
  * *Perceived Value:* Customers perceive higher prices as an indicator of exclusivity, premium quality, or prestige.
  * *Urgency/Scarcity:* Fear of missing out (FOMO) leads consumers to buy immediately, believing higher price points signify low stock.
  * *Inflationary Anticipation:* Consumers buy in bulk, fearing prices will escalate even further in the future.

#### Comparison Matrix: Connection vs. Coincidence

| Attribute | Connection Strategy | Coincidence Strategy |
| :--- | :--- | :--- |
| **Focus** | Crucial details across separate datasets. | Repeated, overlapping events over time. |
| **Data Scope** | Aggregated, static, or relational metrics. | Raw, time-series, or transactional logs. |
| **Outcome** | Bridges different variables to find root cause. | Identifies repetitive patterns requiring research. |
