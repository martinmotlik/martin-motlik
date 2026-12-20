# Review notes · Your desktop just became a backend

Page: `insights/desktop-became-a-backend/index.html`, built 2026-12-16 by
`build-page.py` from `article.md` (Claude doc, tab "Article", rev 13) on the
template of article #1, with the components approved for article #2.
Screenshots: `review/desktop-1440.png` and `review/mobile-390.png` (full page,
headless Chrome, before cookie consent, so the banner shows at the bottom).

**Text check** (rebuilt 2026-12-20 after the lists became paragraphs): all 47
text blocks (lead, 7 H2s, paragraphs, the key takeaway; no lists are left), the one link in the text (article #2) and
the 4 sources on the page match `article.md` word for word (compared after
removing Markdown syntax and normalizing quotes). Changes are typographic
only: straight quotes and apostrophes became ’ “ ”, as on the rest of the
site. The `[n]` references became the site's superscript source links.

**Not approved yet:** the brief (title, `<title>`, dek, meta description,
tags, slugs) and the text (README → "Open before approval").

**2026-12-20, prep finished (all still waiting for Martin's approval):**
- The `[TK]` in `calc` is filled with Martin's own words from the EP 03
  transcript (the steel hall, 24.0 mm, the RFEM results table, 0.944 in).
- Figure 1 (the week diagram) was drawn, then removed at Martin's request;
  the article has five figures, all Martin's captures.
- EN copy edits: "alongside solver speed", "a review of an RFEM model",
  "PDF drawings", "choosing a connector over a chatbot of my own".
- Rhino and Grasshopper removed at Martin's request (`tabs` paragraph, Figure 1
  card "Model" and its alt text, EN/CS/DE): "And the modeling program where I
  built my test building."
- New paragraph before "Prefer to listen?" (EN/CS/DE): "If you want to see it
  for yourself, you can try Dlubal CALC in your browser…", linking
  https://calc.dlubal.com/.
- CS and DE are translated and proofread (`insights/<slug>/i18n/`), with the
  list card on /insights/, `llms.txt` and the sitemap. `build-i18n --check`
  passes; EN/CS/DE checked at 1440 px and 375 px (no overflow, no broken
  images or links, no console errors). Screenshots in `review/`.

**Cover 2026-12-20:** Martin's cover (Browser ↔ Desktop, 1920 × 1080) replaces
the planned desk photo: hero up to 1920 px with the AVIF LCP preload, and the
OG/Twitter crop `desktop-article-01-hero-og-1200.jpg` (1200 × 630). Alt text
in `assets.md`, not approved yet.

**Cut 2026-12-18 (Martin):** the last section "Try this: sort your tools into
three columns" with the five questions and Figure 5. The key takeaway, "My own
view" and the podcast line now close the section `agents`.

**Images 2026-12-19:** Martin's four screen captures (1920 × 1080 JPG) are on
the page, rendered by `npm run images` to 400–1920 px AVIF/JPEG; the lightbox
opens the 1920 px file.

| Figure | Image | Where |
|---|---|---|
| 1 | `desktop-article-02-week` (placeholder) | `tabs` |
| 2 | `desktop-article-03-chain`: ask, bridge, compute | `backend`, replaces the planned diagram |
| 3 | `desktop-article-07-servers`: CALC's MCP servers | `calc`, after "A design-standard question…" |
| 4 | `desktop-article-04-calc`: question, result, source | `calc`, after the demos paragraph |
| 5 | `desktop-article-08-check`: 24.0 mm = 0.944 in | `calc`, after the sign-off paragraph |
| 6 | `desktop-article-05-doors` = article #2's main figure (`mcp-article-06-main`, reused 2026-12-19, no copy; lightbox up to 3840 px) | `building`, after "The link is the feature" |

Figures 3 and 5 have no figure note in `article.md`; `build-page.py` places
them after their paragraph (`AFTER`). Captions and alt texts are in
`assets.md` and need Martin's approval. Visible in the captures: the model
name "Skladova_hala_D12" (Figure 5; not on the forbidden list) and "4
Credits" as the cost of the calculation (Figure 2).

## Choices made on the page (change any)

- **H1 / `<title>` / dek / meta description / closing text** exactly as
  proposed in `brief.md`. The closing box heading is article #1's "Working on
  a similar challenge?" (the proposed "Sorting your own tools into columns?"
  went with the cut section).
- **Lead:** the four paragraphs before the first H2 (`intro.*`), the first as
  `p.lead`, as in article #1.
- **On this page** (short TOC labels): My week already runs in tabs ·
  Connectivity is the parameter · The desktop became a backend · Dlubal CALC ·
  What building my own tools taught me · What I would not move yet · The next
  user is not a person.
- **Figure captions** come from `assets.md` (Description), not from the
  bracketed notes in `article.md`; both say the same thing.
- **No lists or bold lead-ins** (user, 2026-12-20): the three cases,
  the three limits and the three futures are written as paragraphs. Only the
  Sources stay numbered, because the `[n]` references point to them. **Key
  takeaway** as the `.takeaway` box.
- **Sources** shown as "Title · Publisher, Month Year", as in article #1;
  all four also in `citation[]` of the JSON-LD.
- **Read time:** 2,069 words → 9 min read.
- **Keep reading:** articles #2 and #1 (newest first).

## Not done yet (on purpose)

- `package.json` has no `site` block, so `tools/build-i18n.py` does not build
  CS/DE, sitemap or `llms.txt` for this article yet; `/insights/` is
  unchanged. That comes after the page is approved (skill, step 4 of
  `claude-code-task.md`).
- No podcast markers filled (the episode does not exist).
- "Keep reading" on articles #1 and #2 does not link this article yet.

## Language edits 2026-12-20 (after release, branch `copy/desktop-backend-language-edits`)

Language only: no change to content, facts, links, slugs, images, dates or
the podcast transcript. Every string was found as given.

**EN** (`article.md`, caption in `assets.md`)
1. "Three things from my own year convinced me." → "Three things I saw in my own work this year convinced me."
2. "Then my own article was checked through it." → "Then it checked my own article."
3. "One count I had planned turned out differently…" → "One count I had expected turned out differently…"
4. "…it takes three steps." → "…it goes through three steps."
5. "…licensed and running on that computer, and it does not have to be reachable…" → "…, but it does not have to be reachable…"
6. "One thing does not move." → "One thing does not change." (`build-page.py` anchors Figure 4 to this sentence; updated)
7. "It is knowing what the program should be asked, …" → "It is knowing what to ask the program, …"
8. Figure 4 caption: "RFEM's own color scale" → "RFEM’s own color scale"

**CS** (`i18n/cs.json`)
1. tabs.p4: "…ve kterém jsem vymodeloval svou testovací budovu." → "…ve kterém vznikla moje testovací budova."
2. tabs.p6: "tady export, tam nahrát" → "tady exportovat, tam nahrát"
3. connectivity.p6: "…jinak, a text byl opraven…" → "…jinak a text byl opraven…"
4. connectivity.p9: "…stejně jako rychlost řešiče nebo podporované normy." → "…vedle rychlosti řešiče a podporovaných norem."
5. backend.p5: "Connector ho přes Dlubal API, tedy rozhraní, …, předá programu RFEM 6." → "Connector ho předá programu RFEM 6 přes Dlubal API, tedy přes stejné rozhraní, …"
6. backend.p5: "Jen už se jím nemusím proklikávat krok za krokem." → "Jen už se nemusím proklikávat jeho okny krok za krokem."
7. calc.p3: "Načte soubory IFC…" → "CALC načte soubory IFC…"
8. building.p8: "…nechat lidi, ať si přinesou AI asistenta…" → "…nechat lidi přinést si AI asistenta…"
9. agents.p2: "…víc než kdy dřív a otevírat méně." → "…víc než kdy dřív, ale otevírat méně často."
10. agents.p10: "…že se místo nahrazování propojují." → "…že se propojují, místo aby je něco nahradilo."

**DE** (`i18n/de.json`)
1. intro.p2: "eine Linie zwischen Programmen" → "eine Leitung zwischen Programmen"
2. intro.p4: "beruht auf dieser Arbeit" → "beruht auf genau dieser Arbeit"
3. tabs.p4: "…in dem ich mein Testgebäude modelliert habe." → "…in dem mein Testgebäude entstanden ist."
4. tabs.p5: "Das Erstellen blieb schwer." → "Das Erstellen blieb schwergewichtig."
5. connectivity.p2: "…bestimmt das, was es erreicht, und das, was auf es zugreifen kann." → "…hängt davon ab, was es erreicht und was darauf zugreifen kann."
6. connectivity.p5: "…habe ich in Eine Steckdose für KI beschrieben." → "…habe ich im Beitrag „Eine Steckdose für KI“ beschrieben." (link stays on the title)
7. connectivity.p6: "Dann wurde mein eigener Beitrag darüber geprüft." → "Dann wurde über den Prototyp sogar mein eigener Beitrag geprüft."
8. backend.p4: "…bitte mit diesem Wissen." → "…bitte vor diesem Hintergrund."
9. calc.p2: "Was ich an CALC schätze, ist nicht der Chat. Es ist, dass …" → "An CALC schätze ich nicht den Chat, sondern dass …"
10. agents.p2: "…mehr genutzt werden als je zuvor, aber seltener geöffnet." → "…künftig mehr genutzt werden als je zuvor, aber seltener geöffnet werden."

Checks: `build-i18n.py --check` passes; EN/CS/DE at 1440 and 375 px: no
horizontal overflow, no broken links or images; numbers and links still
identical per block across the three languages.

## IFC Verify removed 2026-12-20 (after release, branch `copy/remove-ifc-verify`)

At Martin's request the article no longer names IFC Verify. One sentence
changed in `building.p3`; nothing else in the paragraph moved. The podcast
transcript never named it, so the audio and transcript stay as they are.
IFC Verify stays on the homepage and the references pages, which are not
part of this article.

- EN: "I have two browser tools for IFC models: IFC Verify, a public checker, and the model-review prototype." → "My own browser tool for IFC models is the model-review prototype."
- CS: „Mám dva prohlížečové nástroje pro modely IFC: veřejný kontrolní nástroj IFC Verify a prototyp na kontrolu modelů.“ → „Mým vlastním prohlížečovým nástrojem pro modely IFC je prototyp na kontrolu modelů.“
- DE: „Ich habe zwei Browser-Tools für IFC-Modelle: IFC Verify, einen öffentlichen Checker, und den Prototyp für die Modellprüfung.“ → „Mein eigenes Browser-Tool für IFC-Modelle ist der Prototyp für die Modellprüfung.“
