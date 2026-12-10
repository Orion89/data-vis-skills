# Presentation Exporting, Delivery, & Content Repurposing

A talk is more than just a live performance. It represents a substantial effort that should be preserved, shared, and repurposed to maximize its impact and reach.

---

## 1. Exporting Guidelines
- **Export to PDF**: Always convert your final presentation to a high-quality PDF document before sharing, uploading, or submitting to conference organizers.
- **Separate Animation Stages (Builds)**: When exporting to PDF, configure the settings so that **each step of an animation, build, or incremental flowchart build is exported as its own separate slide page**.
  - *Why*: This preserves the logical visual flow and allows viewers of your shared slides to click through the concepts step-by-step exactly as you presented them live.
  - *How (Keynote)*: Go to `File > Export To > PDF` and check the option to **"Print each stage of builds"**.

---

## 2. Live Delivery & Backups
- **The Foolproof PDF Backup**: Always keep an exported copy of your presentation PDF on a physical flash drive and a cloud-accessible folder. If the conference AV system crashes, fails to connect to your laptop, or does not support Keynote/PowerPoint, a PDF is the universal fallback that can be displayed on any device.
- **Design for Snapshots**: Create high-impact, high-contrast, text-sparse **"statement slides"** at key takeaway moments. This prompts audience members to snap photos with their phones and share them on social media, increasing the online visibility of your talk in real-time.

---

## 3. Sharing Platforms & Formats
- **Speaker Deck (Primary Slide Host)**:
  - **Free Plan**: Upload your PDF to convert it into an embeddable digital slideshow. Include a rich description, title, and abstract.
  - **Pro Plan ($80/year)**: Embed video links of the live recording directly into the deck, embed external resources/links, and generate private links for early work-in-progress feedback.
- **LinkedIn Carousel Posts**: Upload your slide deck PDF directly to LinkedIn as a document post. This generates a native, swipeable carousel. The LinkedIn algorithm heavily prioritizes document uploads for organic reach.
- **Developer Website Portfolio**: List past and upcoming talks on your personal website. Maintain a structured JSON data file of your talks to generate a responsive table:
  ```json
  {
    "date": "2026-08-10",
    "title": "Scaling Agentic AI Workflows",
    "event": "PyCon",
    "location": "Florence, Italy",
    "url": "https://example.com/pycon-2026",
    "slides": "https://speakerdeck.com/user/ai-scaling",
    "video": "https://youtube.com/watch?v=...",
    "notes": "https://example.com/blog/scaling-ai"
  }
  ```

---

## 4. Speaker Notes & Repurposing Content
- **Draft Notes as Summaries**: Write high-quality, concise slide summaries in your presentation editor's presenter notes box while designing the deck.
- **Social Media Summary Threads**: Use your presenter notes to create slide-by-slide summary threads on Bluesky, Mastodon, or X. Condensing each slide's core insight into under 300 characters is a superb rehearsal drill to sharpen your oral delivery.
- **Repurpose Slides into Blog Posts**: Translate your presentation into a permanent article for readers who prefer written text:
  1. Use your presenter notes and live transcript as the foundational text.
  2. **Clean up graphics**: Duplicate your presentation, delete backgrounds, textures, and dark logos to make the canvas pure white, then take high-res screenshots of your diagrams and annotations to embed as clean, accessible figures in your blog post.
