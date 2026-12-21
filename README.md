# Data Vis Skills

![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-blue.svg)
![Skills: 5](https://img.shields.io/badge/Skills-5-green.svg)
![Estándar: Agent Skills](https://img.shields.io/badge/Est%C3%A1ndar-Agent%20Skills-orange.svg)

> Colección de skills para agentes de IA sobre visualización de datos, dashboards, storytelling analítico, análisis exploratorio de texto y diseño de presentaciones.

## Tabla de Contenidos

- [Acerca de](#acerca-de)
- [Catálogo de Skills](#catálogo-de-skills)
- [Detalle de Skills](#detalle-de-skills)
  - [data-vis](#data-vis)
  - [data-storytelling](#data-storytelling)
  - [dashboard-ui-engineering](#dashboard-ui-engineering)
  - [designing-slides](#designing-slides)
  - [exploratory-text-analysis](#exploratory-text-analysis)
- [Estructura del Repositorio](#estructura-del-repositorio)
- [Instalación y Uso](#instalación-y-uso)
- [Convenciones para Futuras Skills](#convenciones-para-futuras-skills)
- [Autor](#autor)
- [Licencia](#licencia)

## Acerca de

Este repositorio reúne **Agent Skills** —en el sentido del [estándar abierto de Agent Skills](https://agentskills.io)— para todo el ciclo de comunicación de datos: desde el diseño de un gráfico individual hasta la construcción de dashboards, la narrativa de hallazgos analíticos y la creación de presentaciones de alto impacto.

Una **skill** es una carpeta que contiene un archivo `SKILL.md` con metadatos (`name` y `description` como mínimo) e instrucciones que capacitan a un agente de IA para realizar una tarea especializada. Los agentes descubren las skills por su descripción y las activan automáticamente cuando una tarea coincide, siguiendo el mecanismo de *progressive disclosure*: primero solo `name` y `description`, luego el `SKILL.md` completo, y finalmente los archivos de `references/` según la necesidad.

### Sinergia entre las skills

Las cinco skills cubren un pipeline completo de comunicación de datos y pueden combinarse:

```
Datos crudos ──▶ data-storytelling ──▶ data-vis ──▶ dashboard-ui-engineering ──▶ designing-slides
(extracción de      (narrativa y          (gráfico         (interface                  (deck de
insights)            estructural)           efectivo)        analítica)                  presentación)
```

Para corpus de texto (noticias, reseñas, transcripciones, redes sociales), `exploratory-text-analysis` actúa como puerta de entrada especializada del pipeline: perfila el corpus, extrae su estructura analítica (temas, sentimiento, redes, evolución temporal) y alimenta a las demás skills con hallazgos listos para narrar y visualizar.

## Catálogo de Skills

| Skill | Descripción breve | Ideal para |
| :--- | :--- | :--- |
| [`data-vis`](#data-vis) | Fundamentos de visualización de datos: planificación, selección de gráficos, color accesible y storytelling mediante anotaciones. | Gráficos individuales limpios, efectivos y con mensaje claro. |
| [`data-storytelling`](#data-storytelling) | Narrativa analítica con marcos PGAI, ABT y arco de Freytag, estrategias de Gary Klein y segmentación por audiencia. | Traducir hallazgos técnicos densos en decisiones de negocio. |
| [`dashboard-ui-engineering`](#dashboard-ui-engineering) | Ingeniería de frontends de dashboards: jerarquía visual, precisión perceptiva, teoría de color, accesibilidad y estados de UI resilientes. | BI, KPI scorecards, monitores ejecutivos y vistas analíticas. |
| [`designing-slides`](#designing-slides) | Diseño de presentaciones técnicas de alto impacto: temas estéticos, contenido técnico, layouts y entrega. | Decks para audiencias developer y técnicas. |
| [`exploratory-text-analysis`](#exploratory-text-analysis) | EDA de corpus de texto: perfilado automatizado, matriz diagnóstica y 56 patrones visuales con pipelines NLP y stacks modernos (Python + D3). | Exploración, comparación y monitoreo de corpus de texto: noticias, reseñas, transcripciones, redes. |

## Detalle de Skills

### data-vis

Marco de trabajo fundamental para crear visualizaciones que no solo muestran datos, sino que cuentan historias claras y efectivas. Cubre la planificación previa (propósito, naturaleza de los datos, estructura narrativa *Martini Glass*), la selección de gráficos con principios de *Data-Ink Ratio* y *Double-Encoding*, la aplicación de color con gris funcional y validación de accesibilidad por luminosidad, y las técnicas de storytelling con anotaciones directas.

**Casos de uso potenciales:**

- *"Diseña un gráfico para mostrar la evolución mensual de ingresos por región"* — el skill guía la selección del tipo de gráfico y la codificación visual.
- *"Tengo este gráfico de barras saturado de colores y rejillas; hazlo más limpio y legible"* — aplicación de *de-cluttering* y gris funcional.
- *"Necesito que este gráfico sea accesible para daltónicos"* — validación por rango de luminosidad y dobles codificaciones.
- *"Ayúdame a estructurar la narrativa de un informe con datos de encuestas"* — modelo *Martini Glass* y técnicas de storytelling.

**Estructura interna:**

```
data-vis/
├── SKILL.md
└── references/
    ├── color-best-practices.md      # Teoría y aplicación del color
    ├── design-principles.md         # Limpieza visual y carga cognitiva
    └── storytelling-techniques.md   # Estructuras narrativas y flujo
```

### data-storytelling

Capacita al agente para actuar como **director narrativo y diseñador de comunicación analítica**: traducir hallazgos cuantitativos densos en narrativas estratégicas que captan la atención de tomadores de decisiones e impulsan acciones concretas. Incluye un árbol de decisión según el tipo de entrada (datos crudos, código de gráficos o narrativa sin estructura), un proceso en tres fases (auditoría crítica, estructuración narrativa y diseño visual explicativo), marcos PGAI/ABT/Freytag, el pipeline de extracción de insights de Gary Klein, la regla cromática "Neutral + Azul" y la maquetación de slides ejecutivos en tres capas.

**Casos de uso potenciales:**

- *"Aquí tienes un CSV con los resultados de churn; conviértelo en una historia para la junta directiva"* — Fase 1 de auditoría + estrategia Gary Klein.
- *"Redacta un resumen ejecutivo del hallazgo usando el marco PGAI"* — estructuración Problem-Goal-Action-Impact para justificar un proyecto.
- *"Tengo este gráfico de exploración en matplotlib; conviértelo en un gráfico explicativo"* — sistema de las 3 "F" y de-cluttering.
- *"Prepara la comunicación de este análisis para ejecutivos vs. para mi equipo técnico"* — matriz de adaptación por audiencia.

**Estructura interna:**

```
data-storytelling/
├── SKILL.md
├── assets/                              # (reservada; actualmente vacía)
├── scripts/                             # (reservada; actualmente vacía)
└── references/
    ├── audience-and-ethics.md       # Segmentación de audiencias, humanización n=1, ética
    ├── insight-extraction.md        # Pipeline de Gary Klein + código Python/Altair
    ├── narrative-frameworks.md      # PGAI, ABT, arco de Freytag, estructura cinematográfica
    └── visual-design.md             # Sistema 3F, Gestalt, taxonomía cromática, slides de 3 capas
```

> **Nota:** Git no rastrea directorios vacíos; las carpetas `assets/` y `scripts/` solo aparecerán en el repositorio una vez que contengan archivos.

### dashboard-ui-engineering

Guía experta para diseñar, arquitectura, construir, refactorizar y revisar **frontends de dashboards** en cualquier framework o librería de visualización (React, Vue, Svelte, Next.js, Dash/Plotly, Streamlit, D3.js, ECharts, Recharts, Vega-Lite o HTML/CSS/SVG puro). Su filosofía central: los dashboards son interfaces analíticas no lineales, no presentaciones — *storyframing* sobre narrativa predefinida, divisa visual de Shneiderman (*overview first, zoom and filter, details-on-demand*), selección de gráficos por jerarquía perceptiva (posición > longitud > ángulo > área > color), sistemas de color con máximo 7 tonos categóricos, pruebas en escala de grises, `tabular-nums`, grids responsivos de 12 columnas y estados explícitos de loading/vacío/error.

**Casos de uso potenciales:**

- *"Diseña un dashboard ejecutivo de ventas en Streamlit con KPIs y filtros"* — wireframe completo con jerarquía y storyframing.
- *"Refactoriza este dashboard saturado de colores y gráficos truncados"* — aplicación de reglas de color, baseline cero y deemphasis en gris.
- *"Revisa este código de frontend de BI por accesibilidad y UX"* — auditoría WCAG AA, contraste, teclado y estados async.
- *"Elige el tipo de gráfico correcto para estas métricas"* — mapeo campo → codificación perceptiva según expresividad y audiencia.

**Estructura interna:**

```
dashboard-ui-engineering/
└── SKILL.md    # Guía autocontenida (filosofía, reglas, workflow y checklist de verificación)
```

### designing-slides

Guía experta para diseñar y crear **diapositivas de alto impacto**, orientada a elevar presentaciones para desarrolladores y audiencias técnicas mediante estética cohesionada, contenido conciso y principios de diseño profesionales. Principios clave: minimalismo (*less is more*), la regla de la "segunda voz" (las diapositivas complementan, no duplican, el discurso) y contraste extremo para legibilidad desde el fondo de la sala. Su workflow va desde la elección del tema estético hasta la exportación y distribución, con referencias numeradas para contenido técnico (código, fórmulas, tablas), elementos de layout y casos de estudio reales.

**Casos de uso potenciales:**

- *"Diseña una presentación sobre arquitectura de microservicios para una charla técnica"* — tema estético, outline y slides de afirmación.
- *"¿Cómo presento este bloque de código y esta fórmula sin que se vean mal?"* — técnicas para contenido técnico.
- *"Elige una paleta de colores y tipografía para mi deck"* — reglas de tema, contraste y pairing tipográfico.
- *"Necesito exportar y compartir estas diapositivas"* — notas del orador, exportación a PDF y distribución.

**Estructura interna:**

```
designing-slides/
├── SKILL.md
└── references/
    ├── 01-aesthetic-themes.md          # Diseño de temas, paletas, tipografía y contraste
    ├── 02-technical-content.md         # Código, fórmulas, diagramas y tablas de datos
    ├── 03-design-elements-layouts.md   # Contenedores, flechas, burbujas, profundidad
    ├── 04-presentation-sharing.md      # Exportación a PDF, backups y plataformas
    └── 05-case-studies.md              # Inspiración y lecciones de presentaciones reales
```

### exploratory-text-analysis

Router de producción para el **análisis exploratorio (EDA) de corpus de texto**: recibe un corpus crudo (CSV, JSONL o TXT) y una pregunta analítica, y produce una ruta defendible de datos a visualización a implementación. Su flujo en cuatro fases: perfilado automatizado del corpus (`text_eda_profiler.py`), preparación de tablas listas para graficar (`vis_data_prep.py`), selección del idioma visual mediante una **matriz diagnóstica** (granularidad + propiedades de datos + objetivo analítico → patrón) y verificación contra un checklist de contrato. Sintetiza **56 patrones de visualización** extraídos de la literatura —streamgraphs, word trees, mapas de sentimiento, topic coins, fingerprint strips estilométricos, storylines de alineación, dashboards de cámaras de eco— cada uno con su pipeline NLP, mecánicas de interacción, límites de escala y stack de implementación moderno (pandas, scikit-learn, gensim, Plotly/Altair, D3).

**Casos de uso potenciales:**

- *"Explora este corpus de tweets sobre el lanzamiento del producto"* — el perfilador detecta la estructura y los metadatos del corpus, y recomienda el módulo de referencia adecuado.
- *"¿Qué temas recorren estos 5.000 informes?"* — modelado de temas con workspace de membresía suave y banco de comparación de modelos.
- *"¿Cómo evoluciona el sentimiento de estas reseñas mes a mes?"* — streamgraph temporal y streams de sentimiento con certeza y densidad.
- *"Compara el estilo de dos autores de estos manuscritos"* — fingerprint strips estilométricos y exploradores de vocabulario discriminativo.

**Estructura interna:**

```
exploratory-text-analysis/
├── SKILL.md                                     # Router: pipeline de 4 fases, matriz diagnóstica y checklist
├── references/
│   ├── 01-corpus-profiles-and-lexical-eda.md        # Perfilado de corpus y EDA léxico (5 patrones)
│   ├── 02-semantic-spaces-embeddings-and-topics.md  # Espacios semánticos, embeddings y temas (7)
│   ├── 03-temporal-evolution-and-event-streams.md   # Evolución temporal y streams de eventos (9)
│   ├── 04-document-profiles-and-close-reading.md    # Perfiles de documento y lectura cercana (9)
│   ├── 05-sentiment-opinion-and-stance.md           # Sentimiento, opinión y stance (9)
│   ├── 06-networks-entities-and-conversation.md     # Redes, entidades y conversación (10)
│   └── 07-comparison-and-alignment.md               # Comparación y alineación (7)
└── scripts/
    ├── text_eda_profiler.py   # Triaje del corpus: métricas y ruta recomendada (solo stdlib)
    └── vis_data_prep.py       # Tablas CSV para graficar: n-gramas, TF-IDF, LDA, co-ocurrencia, sentimiento
```

## Estructura del Repositorio

```
data-vis-skills/
├── README.md
├── dashboard-ui-engineering/
│   └── SKILL.md
├── data-storytelling/
│   ├── SKILL.md
│   ├── assets/          (vacía)
│   ├── scripts/         (vacía)
│   └── references/      (4 archivos)
├── data-vis/
│   ├── SKILL.md
│   └── references/      (3 archivos)
├── designing-slides/
│   ├── SKILL.md
│   └── references/      (5 archivos)
└── exploratory-text-analysis/
    ├── SKILL.md
    ├── references/      (7 archivos)
    └── scripts/         (2 scripts)
```

## Instalación y Uso

No existe un proceso de instalación tradicional: las skills son carpetas portátiles que el agente descubre según su configuración.

1. **Clona el repositorio:**

   ```bash
   git clone https://github.com/Orion89/data-vis-skills.git
   ```

2. **Copia la carpeta de la skill que necesites** al directorio de skills de tu agente. La ruta depende de la herramienta (consulta la documentación de tu agente):

   | Agente | Ubicación típica de skills |
   | :--- | :--- |
   | Claude Code | `~/.claude/skills/` (global) o `.claude/skills/` (por proyecto) |
   | OpenCode | Directorio de skills configurado en `AGENTS.md` / plugins |
   | Otros clientes compatibles | Ver el [catálogo de clientes de Agent Skills](https://agentskills.io/clients.md) |

   ```bash
   # Ejemplo con Claude Code (skills globales)
   cp -r data-vis-skills/dashboard-ui-engineering ~/.claude/skills/
   ```

3. **Úsalos con lenguaje natural.** No necesitas invocar la skill explícitamente: el agente lee la `description` de cada `SKILL.md` y la activa cuando tu petición coincide (por ejemplo, *"diseña un dashboard de ventas"* activa `dashboard-ui-engineering`).

## Convenciones para Futuras Skills

Para mantener la consistencia del repositorio, cada nueva skill debe seguir estas reglas:

1. **Una carpeta por skill**, con nombre en *kebab-case* descriptivo (ej. `chart-audit-heatmap`).
2. **`SKILL.md` obligatorio** con frontmatter YAML:
   - `name`: debe coincidir con el nombre de la carpeta.
   - `description`: en tercera persona e incluye **disparadores explícitos** de cuándo usar la skill (es lo único que el agente ve durante el descubrimiento).
3. **Carga progresiva de contexto:** el cuerpo del `SKILL.md` debe mantenerse conciso; el detalle extenso (guías, plantillas, código) va en `references/` y se enlaza desde el `SKILL.md` indicando cuándo cargar cada archivo.
4. **Recursos opcionales:** `scripts/` para código ejecutable y `assets/` para plantillas o materiales.
5. **Idioma:** se aceptan skills en español o inglés; la `description` puede incluir ambos idiomas para mejorar el descubrimiento.
6. **Actualizar el README** agregando la skill al catálogo, su sección de detalle y el árbol de estructura.

## Autor

**Leonardo Molina** — [GitHub @Orion89](https://github.com/Orion89)

## Licencia

Este proyecto está licenciado bajo la [Licencia MIT](https://opensource.org/licenses/MIT). Ver el archivo `LICENSE` para más detalles (por añadir al inicializar el repositorio).