# Narrative Frameworks for Data Storytelling

This reference provides the foundational structural frameworks to turn raw data insights into compelling stories. Choose the framework that best fits your context and audience.

---

## 1. The PGAI Framework (Problem - Goal - Action - Impact)

The **PGAI** framework connects technical task execution with business value. Use it to justify projects (*Pre-Analysis Pitch*) or present findings (*Post-Analysis Report*).

### Structure
1. **Problem (El Problema):** The business pain, strategic opportunity, or unexpected challenge.
2. **Goal (La Meta):** The quantitative or qualitative objective defined to solve the problem.
3. **Action (La Acción):** The specific analytical or technical task executed (modeling, analysis, cleansing).
4. **Impact (El Impacto):** The projected or realized business benefit, cost saving, or value generated.

### Elevator Pitch Template
> "Nuestra organización ha enfrentado **[PROBLEMA]** durante los últimos **[TIEMPO]**. Para abordar esto, ejecutamos **[ACCIÓN]** con el objetivo de lograr **[META]**, lo que nos permitirá generar **[IMPACTO EN EL NEGOCIO]**."

### Corrective Directives for AI Agents
* **Do not present actions alone:** If a user says "I built a churn classification model," do not just explain the model. Force the inclusion of the context (*Problem/Goal*) and results (*Impact*).
* **Translate metrics to dollars/efficiency:** Instead of "improved R² by 4%," write: "optimized inventory predictions to prevent $150K USD in quarterly stockouts."

---

## 2. The ABT Framework (And, But, Therefore)

The **ABT** framework adapt the classic 3-act narrative structure (Setup, Confrontation, Resolution) into a concise, high-impact verbal or written delivery.

### Structure
1. **AND (Y - Act I: Context):** Establishes common ground, consensus, and the baseline state.
2. **BUT (Pero - Act II: Tension):** Introduces the anomaly, conflict, constraint, or breakdown in expectation.
3. **THEREFORE (Por lo tanto - Act III: Resolution):** Resolves the tension with a recommendation, decision, or action.

### Standard Formula
> "[Dato o Estado A] **Y** [Dato o Estado B], **PERO** [Conflicto/Anomalía en los datos], **POR LO TANTO** [Acción/Solución recomendada]."

### Example
> "El año pasado registramos 20,000 clientes activos **Y** mantuvimos la mayor cuota de mercado en la región, **PERO** en el último trimestre la retención cayó un 25% debido al ingreso de un competidor agresivo, **POR LO TANTO** debemos reasignar presupuesto a estrategias de fidelización para recuperar la cartera."

### Nested Stories (Historias Anidadas)
If the audience demands deeper details about the conflict (*BUT*), do not overwhelm them with raw logs. Deploy a **secondary ABT loop** inside the primary one to explain the root causes of the tension.

---

## 3. Freytag's 5-Part Narrative Arc (Storytelling with Design)

Derived from dramatic theory, this 5-stage framework helps structure design and product presentations to resolve specific audience tensions.

```
       [Climax (Peak Tension)]
             /       \
[Rising Action]     [Falling Action / Resolution]
       /                 \
[Plot/Exposition]     [Call to Action]
```

1. **Plot / Exposition (El Planteamiento):** Establishes common ground, baseline metrics (e.g., Weekly Active Users), and familiar terminology. 
2. **Inciting Incident (Incidente Incitador):** The moment of disruption. Introduces a key tension (e.g., "A critical security or privacy constraint prevents this feature's release").
3. **Rising Action (Acción Creciente):** Deep-dive exploration of the problem. Present factors driving the tension (e.g., user feedback, code bottlenecks, compliance gaps).
4. **Climax (El Clímax):** The peak of tension where a hard decision must be made or the worst-case scenario of inaction is laid bare.
5. **Falling Action & Resolution (Resolución / Call to Action):** Presentation of the solution, redesign results, and next steps.

*Tip: Draft this outline low-tech first (using Post-Its, index cards, or whiteboards) to easily discard, move, or group talking points without getting attached to polished slides.*

---

## 4. The Cinematographic Three-Act Structure & Character Matrices

Applying film techniques to data storytelling turns abstract variables into relatable actors and antagonists, establishing a powerful dramatic arc.

### The Cinematographic Arc
* **Act I: The Hero & The Desire:**
  * **The Hook:** A visceral, high-signal finding that grabs attention immediately before showing any charts.
  * **The Object of Desire:** What the hero wants to achieve.
  * **Inciting Incident:** A sudden shift or anomaly that breaks the status quo.
* **Act II: Conflict & Pressure:**
  * **First Pinch Point:** The antagonist exerts pressure (e.g., rising churn, declining margins).
  * **The Dark Night (La Noche Oscura):** Exposing the worst-case scenario if no action is taken.
* **Act III: Resolution & Climax:**
  * **Climax:** The key analytical finding that solves the problem.
  * **Call to Action (Ending):** Concrete operational next steps.

### Character Extraction Matrices
To build a cinematic narrative, map variables in your dataset to the following roles:

| Character Role | Definition | Examples |
| :--- | :--- | :--- |
| **The Hero (Humano)** | Represents people affected by the data. | Customers, patients, store employees. |
| **The Hero (No-Humano)** | Represents abstract/tangible entities. | A product line, a software service, a region. |
| **The Object of Desire** | What the hero is striving to achieve. | Staying active, maintaining network uptime. |
| **The Antagonist** | The force blocking the hero's goal. | CO₂ emissions, rising inflation, competitor pricing. |
| **The Sidekick (Proxy)** | A secondary metric that humanizes the abstract trend. | A case study of a single user, a doctor's testimony. |

---

## 5. The Stomach - Heart - Brain Theory

Audiences process information in three distinct emotional and cognitive layers. Your story must navigate all three to inspire action:

1. **Stomach (El Estómago - Visceral Level):** 
   * **Purpose:** Break apathy and grab instant attention.
   * **Placement:** Applied in the *Hook* and *Inciting Incident*.
   * **Action:** Present an shocking anomaly or a stark, visceral contrast.
2. **Heart (El Corazón - Affective Level):**
   * **Purpose:** Build empathy and personal connection.
   * **Placement:** Applied in the *Hero* and *The Dark Night*.
   * **Action:** Highlight the human sidekick or individual case study representing the data.
3. **Brain (El Cerebro - Behavioral Level):**
   * **Purpose:** Provide logical, irrefutable evidence and direction.
   * **Placement:** Applied in the *Pinch Points*, *Climax*, and *Call to Action*.
   * **Action:** Present rigorous statistical findings, trends, and clear next steps.
