# Brief: Your desktop just became a backend: the age of connectors

Status: proposed 2026-12-16, waiting for Martin's approval (gate 1).

## Topic and angle

- **Topic** (one sentence): BIM is the baseline in AEC; what decides competitiveness now is connectivity, and the desktop program is turning into the backend that connected tools reach.
- **From Martin's own work** (the real experience the article is built on; from the user, never invented):
  - His working week: what runs in tabs and what stayed on the desktop (RFEM on a second Windows PC next to his Mac, a modeling program).
  - The read-only MCP server with six tools for his model-review prototype, tested in ChatGPT and Gemini (published in article #2).
  - Article #2's numbers were verified against the model through the same six tools.
  - A learning platform he works on for a client, where new content starts as a conversation and travels through a connector (the platform stays unnamed).
  - Dlubal CALC with the Dlubal Connector and RFEM 6, and the product demos he records for Dlubal.
  - IFC Verify and the 3D viewer in the browser; the scoped Revit plug-in that only publishes; the idea of a connector instead of his own chatbot.
  - Daily location-based content on engineering-software websites.
- **Why now** (what changed, with a primary source): desktop engineering software is being described by what it connects to. Dlubal opened RFEM 6 to AI assistants with an MCP server (January 2026) and put Dlubal CALC in front of it; Autodesk labels Revit a "Forma Connected Client" (AU 2026).

## Reader

- **Who**: structural engineers, BIM and computational leads, and people who decide about software in AEC firms and at AEC software vendors.
- **Their question**: "Is engineering software moving to the browser, and what happens to the desktop programs we rely on?"
- **What they can do after reading**: judge their own tools by what they connect to, and know which work stays on the desktop (heavy computation, offline work, reproducibility, data). The "three columns" exercise was cut on 2026-12-18 (Martin).

## Core line

> BIM is the baseline. Connectivity is the parameter.

## Title and slugs

| | |
|---|---|
| H1 / title (sentence case, ≤ 60 characters) | Your desktop just became a backend: the age of connectors (57) |
| `<title>` EN (Title Case) | Your Desktop Just Became a Backend: The Age of Connectors |
| Short name (breadcrumb, 2–4 words) | Desktop as a backend |
| Dek | BIM is the baseline now. What decides who stays competitive is connectivity: what your software, your data and your team can talk to. This is what that looks like in my own work, with Dlubal CALC as the clearest example I know. |
| Meta description (≤ 160) | BIM is the baseline in AEC. What decides competitiveness now is connectivity. A view from my own work, with Dlubal CALC and RFEM as the example. (144) |
| Closing ("Next step") | **Working on a similar challenge?** (article #1's heading; "Sorting your own tools into columns?" was cut with the section, 2026-12-18) If you're deciding what to connect, what moves to the browser and what stays on the desktop, I'd be happy to compare notes. |
| Category | AI in AEC |
| Four tags | Model Context Protocol, Dlubal CALC, Structural analysis software, BIM |
| Slug EN | `/insights/desktop-became-a-backend/` |
| Slug CS | `/cs/insights/desktop-se-stal-backendem/` |
| Slug DE | `/de/insights/desktop-wird-zum-backend/` |

## Outline (H2s with ids)

The four lead paragraphs stand before the first H2 (as in article #1).

1. `tabs`: My working week already runs in tabs
2. `connectivity`: BIM is the baseline. Connectivity is the parameter.
3. `backend`: The desktop did not die. It became a backend.
4. `calc`: Dlubal CALC: one environment that connects the rest
5. `building`: What building my own tools taught me
6. `limits`: What I would not move yet
7. `agents`: The next user of desktop software is not a person

## Sources (primary first)

1. What Autodesk Forma announced at AU 2026 · Autodesk, October 2026 · https://www.autodesk.com/blogs/design-with-forma/what-autodesk-forma-announced-au-2026/ · the "Forma Connected Client" label and its definition (quoted)
2. Connection between Dlubal CALC and RFEM 6 · Dlubal Software, August 2026 · https://www.dlubal.com/en/support-and-learning/support/faq/005856 · CALC, Connector, RFEM chain; local connection; CALC as a panel in RFEM
3. Dlubal CALC overview · Dlubal Software, accessed December 2026 · https://www.dlubal.com/en/products/calc/calc-overview · what CALC connects and reads; origin of every number; "the final sign-off stays with you" (quoted)
4. Integration of RFEM 6 into AI applications via MCP server · Dlubal Software, accessed December 2026 · https://www.dlubal.com/en/support-and-learning/support/knowledge-base/002032 · MCP server for RFEM 6 (January 2026, as stated in article #2)

Also linked in the text (not a source): article #2, https://martinmotlik.com/insights/mcp-power-outlet-for-ai/

## Podcast

- **Sarah's case** (one practical situation that runs through the episode): her firm renews its software in January and the office is split. IT wants everything in the browser, the principal wants nothing in the browser, and her boss forwarded a vendor email asking whether their software is "AI-connected". She has to write one page for Monday. Details: `podcast/concept.md`.
- **2–3 standalone moments** for Instagram teasers:
  1. "That's not software. That's a website." and the same answer from the fifteen-year-old program.
  2. "So he was right." / "Half right. It is a website. And behind it is the software he trusts."
  3. "Desktop programs will be used more than ever, and opened less." / "You don't open the hood to drive."

## Visual

- Hero photo idea (Martin in the scene, landscape, ≥ 1672 px): Martin at his desk, the Mac with a browser in front, the second computer with RFEM behind it. Figures: `assets.md`.
