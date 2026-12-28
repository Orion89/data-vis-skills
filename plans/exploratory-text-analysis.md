# Plan de mejoras: `exploratory-text-analysis`

> Documento de trabajo para futuras iteraciones sobre la skill `exploratory-text-analysis`.
> Registrar aquí correcciones, decisiones de diseño y pendientes. No publicar detalles de
> trabajo pendiente en el README (decisión del autor, 2026-12-21).

- **Skill:** `exploratory-text-analysis/` (router de EDA para corpus de texto)
- **Fecha de revisión inicial:** 2026-12-21
- **Estado global:** revisión completada; corrección de conteo aplicada; 6 clústeres de discrepancias doc↔código pendientes; paquete de corrección propuesta (Estrategia C) aguardando confirmación.

---

## 1. Contexto de la skill

Skill grande (~520 KB): SKILL.md-router (16.6 KB) + 7 módulos de referencia (56 patrones
visuales con evidencia citada de la literatura) + 2 scripts:

- `scripts/text_eda_profiler.py` — triaje del corpus (solo stdlib): métricas de volumen,
  longitud, riqueza léxica, metadatos y pistas sociales → recomienda módulo de referencia.
  CLI real: `path`, `--text-col`, `--json`. Nada más.
- `scripts/vis_data_prep.py` — 6 subcomandos: `ngrams`, `tfidf`, `lda`, `temporal-bin`,
  `cooccur`, `sentiment`. Depe de pandas+numpy; sklearn para `tfidf`; gensim para `lda`;
  umap-learn solo para `--method umap`. Imports pesados lazy.

**Fortalezas verificadas (no tocar):** progressive disclosure ejemplar; matriz diagnóstica
de 20 filas; patrones con fuente citada; scripts funcionan (smoke test 2026-12-21: los 6
subcomandos + profiler correctos sobre corpus sintético etiquetado); reglas transversales
de calidad (determinismo, límites de escala, evaluación honesta).

**Limitación conocida del léxico de sentiment:** clasifica *"Average quality, nothing
special"* como `positive` (score 1.0). El script ya lo advierte ("es un piso, no un modelo
de producción"); usar como evidencia al corregir `--engine` (§6.4).

---

## 2. Correcciones ya aplicadas

| Fecha | Cambio | Commit |
|---|---|---|
| 2026-12-21 | `SKILL.md` L10: "67 extracted design patterns" → **56** (conteo real: 5+7+9+9+9+10+7) | `d43f5c0` |
| 2026-12-21 | `README.md`: skill añadida al catálogo (badge 5, TOC, sinergia, tabla, sección de detalle, árbol del repo) | `d43f5c0` |

---

## 3. Inventario verificado de discrepancias doc↔código

**6 clústeres en 8 ubicaciones.** Todas viven en las secciones "Modern implementation
stack" de `references/01-...` (5 ubicaciones) y `references/03-...` (1). El SKILL.md y el
resto de las referencias están limpios (verificado por grep de todas las menciones de
scripts).

| # | Ubicación | Afirmación falsa | Realidad | Tipo | Estado |
|---|---|---|---|---|---|
| D1 | ref 01 L86, L159 | subcomando `category-freq` (frecuencia por label + ratio vs. resto) | No existe; ningún subcomando conoce columnas de label | Feature ausente | ⏳ pendiente |
| D2 | ref 01 L120 | `sentiment --engine auto\|textblob\|vader` + "opcional per-group aggregation" | No hay `--engine` ni agrupación; solo léxico interno | Feature ausente | ⏳ pendiente |
| D3 | ref 01 L181 | `cooc --scope sentence --window 2` → columnas `(term1, term2, count)` | Comando real `cooccur`; sin `--scope`; columnas reales `(source, target, weight)` | Rename + flags + esquema | ⏳ pendiente |
| D4 | ref 01 L86, ref 03 L51 | subcomando `temporal` | Real: `temporal-bin` | Rename puro | ⏳ pendiente |
| D5 | ref 01 L50 | profiler automatiza "inventory, **duplicates**, length quantiles, vocabulary/TTR/hapax, **vocabulary growth curve**, **quality flags**, **per-label discriminative terms**, recommendations" | 4 de 8 items no existen (duplicados, growth curve, quality flags, términos discriminativos) | Lista inflada | ⏳ pendiente |
| D6 | ref 01 L159 | `text_eda_profiler.py --label-col` da "per-label distributions + discriminative terms" | CLI del profiler solo acepta `path`, `--text-col`, `--json`; solo *detecta* columnas de label | Flag ausente | ⏳ pendiente |

---

## 4. Impacto en runtime (por qué corregir)

Estas frases son instrucciones ejecutables embebidas que un agente intenta literalmente.
Modos de fallo, de menor a mayor gravedad:

1. **Error ruidoso recuperable** (D4, D3-parte-nombre): argparse falla con `invalid choice`
   y lista las opciones válidas. Costo: turnos desperdiciados.
2. **Error ruidoso + riesgo de invención** (D2, D6, D3-flags): `unrecognized arguments`.
   Agentes débiles (modelos locales 7B–32B) pueden inventar flags plausibles que parsean
   pero hacen otra cosa → salida silenciosamente errónea.
3. **Misatribución de resultado** (D2, el peor): el agente espera vader/textblob, obtiene
   el léxico starter, y etiqueta gráficos como "vader sentiment" siendo hits de léxico
   crudo. La diferencia entre motores es material.
4. **Divergencia de esquema silenciosa** (D3-columnas): arreglar solo el nombre del comando
   deja la doc prometiendo `(term1, term2, count)` cuando el CSV trae `(source, target,
   weight)` → código de join que falla tarde y lejos.
5. **Erosión de credibilidad** (D5, D6): agente o revisor que encuentre capacidades
   inventadas degrada su confianza en los 56 patrones que sí son correctos.

Matizador: todas las afirmaciones falsas están en secciones de *stack opcional*; los
núcleos de los patrones (specs de codificación, pipelines, límites de escala) no dependen
de ellas.

---

## 5. Estrategias globales evaluadas

### A — Corregir toda la documentación al código (cero código nuevo)
- ✅ Cero riesgo de bugs; verdad absoluta garantizada; alineado con la regla propia del
  skill de "honest evaluation".
- ❌ Se pierde la comodidad de one-liner que los patrones 2 y 4 venden; cada agente
  reimplementará las recetas manuales a su manera → salidas inconsistentes entre sesiones.

### B — Implementar todo lo que la doc promete
- ✅ La doc queda verdadeira sin tocarla.
- ❌ 4 features nuevas (~300+ líneas), decisiones de diseño no pedidas, 2 dependencias
  opcionales nuevas, divergencia de escalas entre motores de sentiment (vader compound
  ∈ [−1,1] vs textblob polarity ∈ [−1,1] vs suma cruda del léxico), `auto` como selector
  trampa (el registro decide el motor; el propio patrón 3 lo dice), profiler +150–250
  líneas sin tests. Viola el principio de cambios quirúrgicos.

### C — Híbrida ✅ **RECOMENDADA**
- Renames y listas infladas (D3, D4, D5, D6) → corregir doc.
- `category-freq` (D1) → **implementar** (pequeño, sin dependencias nuevas, reutiliza la
  detección de labels que el profiler ya tiene; sustrato que los patrones 2 y 4 necesitan).
- `sentiment --engine` (D2) → corregir doc (el párrafo ya recomienda vader/textblob/
  transformers como práctica externa; solo quitar la falsa afirmación del script).

---

## 6. Análisis por discrepancia y opciones

### 6.1 D4 — `temporal` → `temporal-bin`
Sin decisión real: corregir doc en ambas ubicaciones (ref 01 L86, ref 03 L51). Un alias
`temporal` en el parser añadiría superficie de API por cero valor.

### 6.2 D3 — `cooc --scope sentence --window 2`
Sutileza semántica: la doc pide ventana de 2 palabras **dentro de oraciones**. El
`cooccur` real ofrece `--window sentence` (toda la oración), `--window doc`, o `--window N`
(ventana deslizante de N tokens que **cruza fronteras de oración** — verificado en código:
parte el stream de tokens, no respeta `SENTENCE_RE`). **No existe equivalente exacto.**

- (a) Doc → `--window sentence`: equivalente exacto semánticamente; cero riesgo. ← **elección recomendada**
- (b) Doc → `--window 2` + gotcha de cruces de oración: refleja collocation de ventana fija
  de la literatura, pero introduce ruido no mencionado.
- (c) Implementar ventana entera que respete oraciones: código + tests nuevos; over-engineering.

**En cualquier opción:** corregir también `(term1, term2, count)` → `(source, target, weight)`.

### 6.3 D1 — `category-freq` (única feature que vale la pena implementar)
Esfuerzo real: ~60–80 líneas. Detección de columna label (copiar `LABEL_COLUMN_CANDIDATES`
del profiler) + `--label-col` override + frecuencia por label + ratio vs. resto + CSV
long-format `(term, label, count_in_label, count_in_rest, ratio)`. Sin dependencias nuevas.

**Decisiones de diseño a fijar antes de codear:**
1. Labels ordinales (`rating` 1–5): ¿tratar cada valor como categoría? (defendible; documentarlo)
2. Ratio con denominador cero (término raro en un grupo): guarda explícita (min-count o
   `inf`→NaN documentado), nunca `ZeroDivisionError`.
3. ¿Ratio cruda o log-odds suavizada? La doc dice "log-odds-adjacent" → ratio cruda con
   guarda es honesta; log-odds con corrección Haldane-Anscombe sería la promesa fuerte.
   **Elección recomendada: ratio cruda con guarda** y alinear la doc.

**Riesgos:** implementar mal = recrear la imprecisión que se viene a corregir; ratios
inestables en grupos pequeños presentados como "discriminative vocabulary".

**Alternativa (no implementar):** receta manual en doc (filtrar por label con pandas,
`ngrams` por slice, dividir). Funciona pero cada sesión reinventa la receta.

### 6.4 D2 — `sentiment --engine auto|textblob|vader`
- **Contra implementar:** 2 dependencias opcionales, diseño de unificación de escalas,
  `auto` trampa, y la promesa extra de "per-group aggregation" que tampoco existe.
- **Corrección de doc propuesta:** mantener la guía pedagógica existente ("choose by
  register: vaderSentiment, TextBlob, transformers... state which annotator you used") y
  reemplazar la afirmación del script por algo como: *"The bundled
  `scripts/vis_data_prep.py sentiment` provides the starter-lexicon baseline (negation +
  intensifier handling); for register-appropriate engines apply `vaderSentiment`/TextBlob/
  transformers directly and state which one you used."*
- Riesgo si no se corrige: el más alto de la lista (misatribución vader↔léxico starter, §4.3).

### 6.5 D5 — Lista inflada del profiler (ref 01 L50)
Corregir doc enumerando solo lo que existe: inventory, length quantiles + histogram,
vocabulary/TTR/hapax, metadata presence, entity/social hints, property-driven
recommendations. No vale la pena implementar duplicados/growth curve/quality flags/términos
por label (~200 líneas) para claims secundarios.

### 6.6 D6 — `--label-col` (ref 01 L159)
Quitar la afirmación. El profiler detecta y reporta columnas de label (triaje); el análisis
por label queda en el nuevo `category-freq` (6.3) o en pandas manual.

---

## 7. Decisiones pendientes (confirmar antes de implementar)

1. ¿Estrategia C completa? (recomendación: sí)
2. D3: `--window sentence` (recomendado) vs `--window 2`.
3. D1: ratio cruda con guarda (recomendado) vs log-odds Haldane-Anscombe.
4. D1: ¿labels ordinales (`rating` 1–5) como categorías? (recomendación: sí, documentado)

## 8. Protocolo de verificación (aplicar a cada fix)

1. `python vis_data_prep.py <cmd> --help` + corrida real sobre corpus sintético etiquetado
   (8 docs + caso con grupo vacío para la guarda del ratio).
2. Grep final de `category-freq|--engine|cooc |--scope|temporal\b|--label-col` en las 7
   referencias → cero promesas falsas restantes.
3. Comparar nombres de columna doc↔CSV real en cada subcomando tocado (anti-fallo silencioso).
4. Commit aparte por clúster (docs vs código) para reversibilidad; push cuando el autor lo pida.

---

## 9. Backlog menor (detectado en revisión, baja prioridad)

| Ítem | Detalle |
|---|---|
| Encoding consola Windows | Separadores `─` del profiler se ven como `â` en cp1252 (cosmético; fallback ASCII o `sys.stdout.reconfigure`) |
| Referencias grandes | 06 (87 KB) y 05 (73 KB) obligan a abrir mucho archivo para un patrón; el índice inicial mitiga; opción: dividir o añadir anclas |
| Sin tests | Smoke test pasó (2026-12-21) pero no hay suite de regresión; fixture + asserts de formas de salida darían seguridad |
| Idioma | Todo EN mientras el repo mezcla ES/EN; la convención #5 del README lo permite, pero conviene una política explícita |
| `description` larga | ~850 caracteres en el frontmatter; funciona para descubrimiento pero se podría podar sin perder disparadores |
| Orden en matriz | Fila cita "04 — Patterns 3, 5, 1" (orden no ascendente; trivial) |

---

## 10. Notas de proceso

- Correcciones de una en una, con verificación (§8) antes del siguiente cambio.
- El README del repo **no** debe mencionar trabajo pendiente (instrucción del autor).
- Git: commit y push solo a petición explícita del autor.
- Este archivo (`plans/`) es la memoria de iteraciones; actualizar el estado de la tabla
  §3 y marcar decisiones de §7 cuando se tomen.