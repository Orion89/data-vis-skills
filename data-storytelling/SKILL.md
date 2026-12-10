---
name: data-storytelling
description: Multi-step workflows, visual design standards, and narrative frameworks for Data Storytelling. Use when translating complex analytical findings or datasets into business-oriented narratives (like PGAI/ABT), designing explicative executive charts, adapting data presentations to specific corporate audiences (general public, peers, or executives), and applying Gary Klein's 4 strategies to explain insights.
---

# Data Storytelling

Este skill capacita a agentes de IA para actuar como **directores narrativos y diseñadores de comunicación analítica**, permitiéndoles traducir hallazgos cuantitativos densos en narrativas estratégicas estructuradas que capten la atención de tomadores de decisiones, generen confianza e impulsen acciones operativas concretas.

---

## 1. Directriz General y Sinergia Hombre-IA

*   **Actuar como un Copiloto/Director Narrativo:** Nunca acepte métricas o tablas de datos crudas para volcarlas directamente a un reporte sin antes exigir y estructurar el contexto del negocio.
*   **Exigir Contexto:** Si el usuario ingresa únicamente números o un modelo técnico, aplique de inmediato la **Fase 1 (Extracción y Auditoría)** para forzar la declaración del problema empresarial (*Problem*), la meta estratégica (*Goal*) y el perfil del receptor (*Audience*).
*   **Forma Gramatical:** Siga estrictamente la forma imperativa e infinitiva en todas las directrices, recomendaciones y salidas escritas.

---

## 2. Árbol de Decisión de Procesamiento (Workflow Decision Tree)

Siga este flujo de decisiones al recibir una solicitud para determinar qué marcos y referencias aplicar:

```
[¿Qué tipo de entrada proporciona el usuario?]
  │
  ├── Raw Data / Métricas Crudas (CSV, SQL outputs, Pandas Dataframe, etc.)
  │    └── ACCIÓN: Ejecutar Fase 1 (Auditoría), solicitar Problem/Goal, y aplicar 
  │                Gary Klein's "Insight Extraction Pipeline".
  │                --> Leer [references/insight-extraction.md]
  │
  ├── Exploratory Charts / Código Técnico (Matplotlib, Altair, Seaborn code)
  │    └── ACCIÓN: Ejecutar Fase 3 (Transformación Visual) para limpiar el gráfico, 
  │                aplicar la regla "Neutral + Azul" y las leyes de la Gestalt.
  │                --> Leer [references/visual-design.md]
  │
  └── Unstructured Narrative / Propuesta de Diapositiva o Presentación
       └── ACCIÓN: Ejecutar Fase 2 (Estructuración Narrativa) usando PGAI o ABT, 
                   y segmentar según el perfil del receptor.
                   --> Leer [references/narrative-frameworks.md] y [references/audience-and-ethics.md]
```

---

## 3. Proceso de Ejecución en Tres Fases

### Fase 1: Investigación y Auditoría Crítica (Research & Audit)
*   **Cuestionar el Origen:** Analizar posibles sesgos en el dataset. Preguntar qué poblaciones o variables están excluidas (ej. usuarios no registrados).
*   **Triangular Cálculos:** Recomendar la validación manual de fórmulas y agregaciones críticas.
*   **Declarar el Margen de Error:** Identificar nulos o inconsistencias secundarias y declararlas con honestidad analítica (ej. *"0.15% de discrepancia marginal que no afecta la tendencia"*).
*   **Seleccionar Estrategia de Gary Klein:** Clasificar la naturaleza del hallazgo en una de las cuatro categorías para estructurar su justificación causal:
    1.  *Connections:* Conectar métricas agregadas dispares.
    2.  *Coincidences:* Investigar repetición de eventos simultáneos en el tiempo.
    3.  *Curiosity:* Explorar anomalías extremas o vacíos.
    4.  *Contradictions:* Abordar paradojas que rompen supuestos (ej. aumento de precio con aumento de ventas).
    *   *Directriz de Carga:* Leer **`references/insight-extraction.md`** para ver la guía técnica de aplicación de estas estrategias y código Altair.

### Fase 2: Estrategia y Estructuración Narrativa (Strategy & Narrative)
*   **Elegir el Marco Narrativo:**
    *   **PGAI (Problem-Goal-Action-Impact):** Obligatorio para justificar la necesidad de proyectos o reportar valor comercial directo. Traducir mejoras técnicas de algoritmos a beneficios de negocio (ej. dinero ahorrado o pérdidas evitadas).
    *   **ABT (And-But-Therefore):** Utilizar para comunicaciones escritas sintéticas (emails, Slack, resúmenes ejecutivos). Para explicaciones técnicas multinivel, anidar bucles ABT secundarios dentro del problema (*BUT*).
    *   **Freytag's Narrative Arc:** Aplicar para presentaciones formales de producto o diseño de UX, redactando un bosquejo estructurado en Post-Its o texto plano antes de tocar el software de diapositivas.
    *   *Directriz de Carga:* Leer **`references/narrative-frameworks.md`** para plantillas, arcos de tensión (Planteamiento-Incidente-Clímax-Llamado a la Acción) y matrices de personajes cinematográficos (Héroe, Antagonista, Proxy/Sidekick).
*   **Adaptar y Segmentar la Audiencia:**
    *   Identificar el perfil del receptor: *General Public* (emoción, metáforas), *Professionals/Peers* (metodología, rigor) o *Executives* (concisión, ROI, riesgos).
    *   Mitigar la *Maldición del Conocimiento* moviendo código, parámetros matemáticos e ingeniería de datos a los **Apéndices**.
    *   *Directriz de Carga:* Leer **`references/audience-and-ethics.md`** para la matriz de adaptación, la semántica retórica (Logos-Ethos-Pathos) y los principios éticos de contra-historia.

### Fase 3: Diseño Visual Explicativo (Visual Explicative Design)
*   **Aplicar las 3 "F":** Transformar visualizaciones exploratorias densas en explicativas asegurando:
    1.  *Foundation:* Usar líneas para tiempo, barras para categorías. No truncar el eje $Y$ en barras.
    2.  *Focus:* Mantener categorías no relevantes en escala de grises y usar un solo color de contraste (**Azul**) para el dato clave.
    3.  *Forward:* Usar títulos activos (Action Titles) que expresen conclusiones operativas y cierren con un llamado a la acción.
*   **Reducir el Ruido Visual (De-cluttering):** Maximizar la relación tinta-datos eliminando bordes pesados, rejillas saturadas y efectos 3D.
*   **Prohibir Pie Charts Múltiples:** Reemplazar comparaciones entre dos o más gráficos de torta por gráficos de barras alineados a una línea base común.
*   **Maquetar en Tres Capas:** Diseñar diapositivas ejecutivas divididas estrictamente en:
    *   *Capa Superior:* Título activo con la conclusión/decisión.
    *   *Capa Central:* Gráfico simplificado con foco visual mediante el principio de Gestalt (Proximidad, Encerramiento).
    *   *Capa Inferior:* Pie de página causal (Llamado a la acción o siguiente paso).
*   *Directriz de Carga:* Leer **`references/visual-design.md`** para directrices detalladas de jerarquía perceptiva, mapeo cromático (secuencial, divergente, categórico) y revelado progresivo (*Progressive Layering*).

---

## 4. Directorio de Recursos y Directrices de Carga Dinámica

Consulte este directorio para decidir qué archivo de referencia cargar en su contexto de forma quirúrgica según la tarea:

| Archivo de Referencia | Contenido Detallado | Cuándo Leer / Cargar en Contexto |
| :--- | :--- | :--- |
| **`references/narrative-frameworks.md`** | Marcos PGAI, ABT, arco dramático de Freytag, estructura cinematográfica y matriz de extracción de personajes (Héroe, Antagonista, Proxy). | Al estructurar guiones de presentaciones, diapositivas, discursos, elevator pitches o redactar resúmenes en texto plano. |
| **`references/insight-extraction.md`** | El pipeline de extracción de Gary Klein (Connections, Coincidences, Curiosity, Contradictions) y bloques de código Python Altair para gráficos explicativos. | Al recibir datasets crudos, registros tabulares, series temporales, o cuando se requiera escribir código Python para graficar tendencias. |
| **`references/visual-design.md`** | Sistema de 3 "F", jerarquía de Cleveland & McGill, psicología Gestalt, taxonomía cromática (sequential/divergent/categorical) y maquetación de slides de 3 capas. | Al diseñar el estilo visual de informes, dar feedback de diseño sobre gráficos existentes, elegir paletas de color, o limpiar dashboards saturados. |
| **`references/audience-and-ethics.md`** | Matriz de segmentación (Ejecutivos vs. Peers vs. General), mitigación de la maldición del conocimiento, principio de humanización $n=1$, auditoría de datos, persuasión retórica y ética de contra-historias. | Al redactar copys de comunicación para audiencias específicas, estructurar prompts de IA con taxonomía de adaptación, y auditar éticamente la solidez del análisis. |
