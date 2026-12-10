# Presenting Technical Content: Diagrams, Formulas, Tables, & Code

Technical presentations often fail by overwhelming audiences with dense, unformatted technical details. Use these guidelines to present complex engineering concepts clearly and visually.

---

## 1. Flowcharts & Diagrams (Visualizing Logic)
- **Design Diagrams Early**: Sketch and build your diagrams immediately after finalizing your talk structure. They form the visual core of your presentation.
- **Incremental Build-Ups**: Never show a complex diagram all at once. Introduce and highlight nodes and connections step-by-step to walk the audience through the execution path.
- **Simplification Rule of Thumb**: If you cannot represent a technical system or process in a clean flowchart, it is too complex for a 30-40 minute talk. Simplify the architecture or zoom in on a specific scope.
- **Consistent Concept Metaphors**: Associate recurring, abstract concepts with specific icons or visual motifs (e.g., a *crystal ball* for LLMs, a *shipping container* for microservices, or a *glowing cube* for compiled assets). Use them consistently across all diagrams.
- **Prefer Diagrams Over Text**: For any dynamic process (e.g., API requests, state machine updates, data processing pipelines), always use an animated flowchart instead of a text-based bullet list.

---

## 2. Formulas & Mathematical Equations
- **Seamless Explanatory Text**: Avoid showing isolated equations. Embed text annotations or callouts directly adjacent to the variables to explain what they represent.
- **Term-by-Term Highlight**: Use background color-coded blocks or colored boxes to isolate and highlight individual mathematical terms, matching the explanatory text colors.
- **Native Rendering over Screenshots**: Use native LaTeX rendering (built-in for Keynote, PowerPoint, or Google Slides extensions) instead of using grainy, low-res screenshots of equations. Use AI to generate correct LaTeX syntax for rapid prototyping.
- **SVG Vector Assets**: If importing math formulas from external software, always export them as high-resolution SVGs/vector graphics to prevent blurriness under high-intensity projectors.

---

## 3. Tables & Experimental Results
- **Re-create, Don't Screenshot**: Never screenshot tables or graphs directly from academic papers or markdown reports. Re-create them directly in your slide design tool. This allows you to apply your theme colors, font styling, and custom line weights.
- **Guided Visual Attention**: Use dynamic colored overlays, semi-transparent masks, animated borders, or speech bubbles to focus the audience's eyes on specific key rows, columns, or cells as you talk about them.
- **Animate Charts Progressively**: For graphs and charts, animate lines, scatter points, or bars to appear one by one. This reduces the cognitive load of interpreting dense statistical datasets.
- **Avoid Chart Clutter**: Use charts strictly when they aid the audience's understanding of the trend. If a chart has too many variables, simplify it to show only the core relationship.

---

## 4. Code & Pseudocode (Presenting Implementation)
- **Focus on Logic, Not Execution**: The goal of a code slide is to explain a concept, not to display compile-ready code.
- **Strip the Boilerplate**: Aggressively remove imports, class headers, boilerplate try-except blocks, and variable initializations. Use ellipses (`...`) to denote skipped or omitted sections.
- **Preserve Highlighting via Copy-Paste**: Copy code directly from an IDE (like VS Code or JetBrains) and paste it into Keynote or PowerPoint. This preserves your syntax highlighting theme, line formatting, and font.
- **Use Carbon for Screenshots**: If pasting styled rich-text is not supported, use **Carbon** (`carbon.now.sh`) to generate high-resolution, terminal-styled code screenshots.
- **Code Annotations**: Place speech bubbles, curved arrows, or colored neon underlines directly over the code to annotate key function calls or parameters.
- **Pseudocode for General Workflows**: Use highly simplified pseudocode (e.g., Pythonic loops or simple conditional blocks) to illustrate multi-step workflows, logical operations, or even high-level business logic.
