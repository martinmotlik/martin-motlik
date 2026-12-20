# Images for "Your desktop just became a backend"

Plan of the article's images, in the format of `_insights/mcp-power-outlet-for-ai/assets.md` (the page builder reads the fields below). Status `done` = Martin's capture is in `Sources/originals/images/` and rendered (`npm run images`); `planned` = not made yet, and its Title, Alt text and Description are drafts to adjust to the final image. The four screen captures delivered on 2026-12-19 are 1920 × 1080 JPG; a 3840 px export would make the lightbox sharper. Figures follow the site's style, 16 : 9, PNG 3840 × 2160 and WebP 1920 × 1080, with generous free margins: nothing crowded against the edges. No prototype name, project name or client platform name in any image (`package.json` → `forbidden`).

## desktop-article-01-hero

- **Place in the article:** Article header and link preview
- **Files:** `Sources/originals/images/desktop-article-01-hero.jpg` (1920 × 1080, delivered by Martin 2026-12-20 as the cover; replaces the planned desk photo); renditions 400–1920 px and the OG crop `desktop-article-01-hero-og-1200`
- **Status:** done
- **Title:** Browser and desktop, connected
- **Alt text:** Two cards joined by a thin line: on the left, "Browser" with a globe icon on a blue background of flowing light streaks; on the right, "Desktop" with a chip icon in front of the frame of a steel hall, colored by its deformations, on a dark background.
- **Tags:** desktop software, browser, connectivity, structural analysis, AEC
- **Description:** The browser and the desktop program, two ends of one connection.
- **Copyright:** © 2026 Martin Motlík

## desktop-article-02-week

- **Place in the article:** none, removed at Martin's request 2026-12-20 (the drawing and `figures/week.html` stay in `Sources/` and the package as an archive; no renditions on the site)
- **Files:** `Sources/originals/images/desktop-article-02-week.png` (3840 × 2160), drawn from `figures/week.html` in the style of article #2's architecture diagram (2026-12-20). Re-render: open it on the `site-range` dev server at 1920 × 1080, device scale 2.
- **Status:** removed
- **Title:** My week in two columns
- **Alt text:** Diagram in three columns. Left, "In a tab": Review (models in a 3D viewer, design files), Publish (the website, the podcast), Coordinate (mail, calendar, files) and Explain (the AI assistant, analytics). Middle, a blue block "Between them: Connectors, instead of me exporting, uploading and copying numbers." Right, "On the desktop": Model (the modeling program for my test building) and Compute (RFEM 6 on a second PC). Above: "Creation stayed heavy. Conversation went light."
- **Tags:** workflow, browser, desktop software, connectors
- **Description:** Figure 1. What moved into the browser and what stayed on the desktop, with the connectors between them.
- **Copyright:** © 2026 Martin Motlík

## desktop-article-03-chain

- **Place in the article:** Figure 1 (section `backend`)
- **Files:** `Sources/originals/images/desktop-article-03-chain.jpg` (1920 × 1080, Martin's capture, delivered 2026-12-19); replaces the planned diagram
- **Status:** done
- **Title:** Ask, bridge, compute
- **Alt text:** Three steps in Dlubal CALC. 1, Ask in the browser: a request to run the static analysis of the steel hall open in RFEM 6 and report the maximum displacement under LC1 Self-weight. 2, The Connector bridges: Dlubal Connector 2.30.50, switched on for this chat and connected to RFEM 6.16.0009. 3, RFEM 6 computes: the action Run calculation, with the effect that the results are recomputed and the model stays unchanged, the tool run_rfem_script with the operation calculate_all, and a rule that asked for confirmation.
- **Tags:** Dlubal CALC, Dlubal Connector, RFEM 6, Dlubal API, structural analysis
- **Description:** Figure 1. A request travels from the browser through the Connector to RFEM 6, and the result comes back the same way.
- **Copyright:** © 2026 Martin Motlík

## desktop-article-04-calc

- **Place in the article:** Figure 3 (section `calc`, after the demos paragraph)
- **Files:** `Sources/originals/images/desktop-article-04-calc.jpg` (1920 × 1080, Martin's capture, delivered 2026-12-19)
- **Status:** done
- **Title:** The question, the result and its source
- **Alt text:** RFEM 6 showing the global deformations of a steel hall under LC1 Self-weight. In front, the request in Dlubal CALC to run the static analysis and report the maximum displacement, and the answer: a maximum resultant displacement of 24.0 mm, with the RFEM 6 results table it was read from.
- **Tags:** Dlubal CALC, RFEM 6, structural analysis, steel hall, deformations
- **Description:** Figure 3. The question in Dlubal CALC, the result in RFEM 6, and the answer with its source.
- **Copyright:** © 2026 Martin Motlík

## desktop-article-05-doors

- **Place in the article:** Figure 5 (section `building`)
- **Files:** reused from article #2 (approved by Martin 2026-12-19): its main figure, already rendered as `assets/img/mcp-article-06-main-*` (400–3840 px); no copy
- **Source slug:** mcp-article-06-main
- **Status:** done
- **Title:** The link is the feature
- **Alt text:** Left, ChatGPT's answer comparing revisions R02 and R03 of a residential building: 10 of 13 elements fixed, three doors whose fire-rating data is still missing, and an "Open in 3D viewer" link. A line runs from the link to the web-based 3D viewer on the right, where the three doors on Residential Level 3 are red and the Checks panel lists the one requirement that still fails.
- **Tags:** IFC, model review, 3D viewer, MCP
- **Description:** Figure 5. The link from the MCP test opens the model with the three doors highlighted.
- **Copyright:** © 2026 Martin Motlík

## desktop-article-07-servers

- **Place in the article:** Figure 2 (section `calc`, after the paragraph on what one environment connects)
- **Files:** `Sources/originals/images/desktop-article-07-servers.jpg` (1920 × 1080, Martin's capture, delivered 2026-12-19)
- **Status:** done
- **Title:** One environment, several connections
- **Alt text:** The AI assistant settings of Dlubal CALC. Under MCP servers: RFEM 6.16.0009, connected through Dlubal Connector 2.30.50, with the Connector paired and the Dlubal API key configured; then the Geo Zone Tool with 4 tools, File Conversion with 8 tools and the Dlubal Knowledge Base with 9 tools, all connected.
- **Tags:** Dlubal CALC, MCP servers, RFEM 6, Geo Zone Tool, Dlubal Connector
- **Description:** Figure 2. What one CALC environment reaches: RFEM 6 through the Connector, and further tools as MCP servers.
- **Copyright:** © 2026 Martin Motlík

## desktop-article-08-check

- **Place in the article:** Figure 4 (section `calc`, after the sign-off paragraph)
- **Files:** `Sources/originals/images/desktop-article-08-check.jpg` (1920 × 1080, Martin's capture, delivered 2026-12-19)
- **Status:** done
- **Title:** The number, checked in RFEM
- **Alt text:** The same steel hall in RFEM 6. The answer in Dlubal CALC gives a maximum resultant displacement of 24.0 mm for LC 1, Self-weight; the RFEM color scale for global deformations tops out at 0.944 in, and a label between them reads 24.0 mm = 0.944 in.
- **Tags:** Dlubal CALC, RFEM 6, verification, deformations, units
- **Description:** Figure 4. The check: 24.0 mm in the answer is the 0.944 in at the top of RFEM’s own color scale.
- **Copyright:** © 2026 Martin Motlík
