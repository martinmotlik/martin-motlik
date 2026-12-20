# Your desktop just became a backend: the age of connectors

Insights package `desktop-became-a-backend` · EP 03 · rules: `.claude/skills/insights-article/SKILL.md`
Check anytime: `python3 tools/insights/check-package.py desktop-became-a-backend`

| | |
|---|---|
| Article | EN `/insights/desktop-became-a-backend/` · CS `/cs/insights/desktop-se-stal-backendem/` · DE `/de/insights/desktop-wird-zum-backend/` (live 2026-12-20) |
| Podcast | EP 03 · `podcast/episodes/ep003-desktop-became-a-backend.md` · solo script `podcast/script.md` + `scenes.json` (the earlier two-voice draft: `podcast/script.two-voice-draft.md`) · producer notes `podcast/audio-final-README.md` |
| Social | `social.md` |
| Instagram | `tools/ig-story/teasers/ep003-….json` |
| Drive | (folder link once archived) |
| Branch | `feature/insights-desktop-became-a-backend` (from `main`) |
| Inputs | text: `article.md` (from the Claude doc https://claude.ai/artifact/HkHByKkLQLYPQW13bCb6xv, tab "Article", rev 13, 2026-12-16) · images: none yet, plan in `assets.md` · task for Claude Code: `claude-code-task.md` |

## Status

- [x] 1 Brief approved · 2026-12-20, by Martin's release instruction ("vypublikuj vše na produkci")
- [x] 2 Article text approved · 2026-12-20 (release instruction); `[TK]` filled from his podcast words, Rhino/Grasshopper removed, Figure 1 removed, CALC link added
- [x] 2 Page built and approved (desktop + phone) · 2026-12-20, five figures, see `REVIEW_NOTES.md`
- [x] 3 CS + DE translations, `--check` passes (2026-12-20, proofread; list card, llms.txt, sitemap)
- [x] 4 Podcast script approved · solo script as recorded (v2 master)
- [x] 4 Audio delivered (MP3 + transcript .md + .vtt): v2 master 2026-12-20, 12:52, 772 s, 18,525,661 B, −16.3 LUFS, peak −1.7 dBFS; scenes 1, 3, 5 re-recorded at 44.1 kHz (`podcast/AUDIO_FIX.md`)
- [x] 5 Episode integrated and previewed · v2 master on the page and in the feed 2026-12-20, `podcast-audio-check` OK, chapters/chips/mini player checked; `published` 2026-12-20 12:45; "Podcast · 13 min" tag on the /insights/ card
- [ ] 6 Social posts approved
- [ ] 6 Instagram teaser approved and rendered
- [x] 7 QA done 2026-12-20: `check-package.py` (all pre-release items), `build-i18n --check`, EN/CS/DE preview 1440/375 px, SEO/GEO (title, description ≤ 165, canonical, hreflang ×4, OG/Twitter, TechArticle + PodcastEpisode + BreadcrumbList JSON-LD, 4 citations, sitemap with alternates, llms.txt, robots.txt), numbers and links identical per block in EN/CS/DE, feed item (guid, enclosure length, duration, chapters, captions)
- [x] 8 Released 2026-12-20 (commit 1b78a2a on `main`), live checks: EN/CS/DE article, /insights/, podcast page, sitemap, llms.txt, feed item (12:45, enclosure 18,525,661 B via op3), MP3, VTT, chapters, cover · Apple Podcasts and Spotify pick it up from the feed within hours
- [ ] 9 Archived on Drive, `package.json` → `drive` filled

## Open before approval

Martin confirms or changes each of these; they describe his own work and were
written from earlier sessions, not from a published text.

1. The lead: the list of connections and "More than ten."
2. The "In tabs" and "On the desktop" lists in `tabs`, and "I was the connection: export here, upload there."
3. `connectivity`: article #2's numbers checked through the six tools, one planned count corrected.
4. `connectivity`: the learning-platform example (a client's platform; publish or cut).
5. `calc`: the three demos (model from a drawing, cross-section from a catalog sheet, instability diagnosed), the sentence "in structural analysis, I see CALC as a pioneer", and January 2026 for the RFEM 6 MCP server.
6. `calc`: the `[TK]` (one concrete detail from a recording, in his words).
7. `building`: the model-review prototype as Martin's browser tool for IFC models (IFC Verify removed from the article on 2026-12-20 at his request); section planes, ambient shading, spatial index; the Revit plug-in as "scoped"; the connector instead of his own chatbot as something he is weighing.
8. `agents`: the agent on his Mac that acts only after "Approved."
9. `building`: Vancouver and Munich as the location examples; the closing "My own view" paragraph.
10. The two sections that name Dlubal CALC should be read by Dlubal's product team before release.
11. Episode order: EP 03 assumes this article ships before any other planned one.

## Decisions

- 2026-12-20 · Release: Martin's "vypublikuj vše na produkci" (with a final check of the article, podcast, translations and SEO/GEO). Article date set to the release day, Dec 20, 2026 (it was the Dec 16 placeholder); episode `published` 2026-12-20 12:45. The Scene 1 line "connecting our software this way is exactly the path we're on" stays in the audio (script unchanged in v2). German meta description shortened to 165 characters. Social posts, the Instagram teaser and the Drive archive follow after release.
- 2026-12-20 · Audio v2 master integrated (scenes 1, 3, 5 re-recorded at 44.1 kHz), `podcast-audio-check` OK; see `podcast/AUDIO_FIX.md`.

- 2026-12-20 · Audio not final (Martin heard 0:00–0:39 sound duller): scenes 1, 3 and 5 are cut above 8 kHz (takes saved at 16 kHz), and the whole episode's voice is darker than EP 01/02 (Text to Speech instead of Text to Dialogue). Martin: the parts that don't pass get regenerated in ElevenLabs. Brief and numbers in `podcast/AUDIO_FIX.md`; new check `tools/podcast-audio-check.mjs`, now part of the integration step. Release waits for the new master.

- 2026-12-20 · Episode delivered as a solo episode (Martin's voice clone only, no Sarah), a deliberate exception to the two-voice rule; reason in `podcast/script.md`. Integrated without re-encoding. Changes on integration: `hero_alt` in `podcast.json` describes the new cover (the draft still described a CALC screenshot); the `h2` chapter starts follow the transcript (262, 416, 489, 590 s instead of the delivered 263, 417, 490, 591: the site builds chapters from the transcript, the delivered `chapters.json` rounded up); trailing spaces removed from the transcript's chapter headings. `published` 2026-12-20 09:00 is a placeholder: set it to the release time when deploying. The audio was recorded before the lists became paragraphs, so the spoken wording differs slightly from the article in places; the transcript follows the audio and stays as it is. To check by ear: Scene 1 says "connecting our software this way is exactly the path we're on", which sounds like a Dlubal insider, while the article says Dlubal is his main client.
- 2026-12-20 · Martin: no numbered or bulleted lists in the article, written as personal prose in paragraphs. The three cases (`connectivity`, `building`), the three limits (`limits`) and the three futures (`agents`) are now paragraphs; only the Sources stay numbered. To do: the same changes in the Claude doc (Martin).

- 2026-12-20 · Cover: Martin's Browser ↔ Desktop image replaces the planned desk photo (`desktop-article-01-hero`, OG crop 1200 × 630, `package.json` → `hero`). Only Figure 1 (week) is still a placeholder.

- 2026-12-19 · Martin delivered four screen captures; on the page as Figures 2–5 (`assets.md`, `REVIEW_NOTES.md`): the three-step capture replaces the planned chain diagram, the MCP-servers settings and the 24.0 mm = 0.944 in check are new figures in `calc`. Still missing: hero, Figure 1 (week). Same day: Figure 6 (doors) reuses article #2's main figure `mcp-article-06-main` (Martin's yes), via `Source slug` in `assets.md`. Captions and alt texts not approved yet.

- 2026-12-18 · Martin cut the last section "Try this: sort your tools into three columns" (the three columns, the five questions, Figure 5 `desktop-article-06-columns`). The key takeaway, "My own view" and the podcast line stay and now close the section `agents`. The closing box falls back to article #1's heading "Working on a similar challenge?". To do: the same cut in the Claude doc (Martin), and chapter 10 / the ending of `podcast/concept.md` still builds on the three columns.

- 2026-12-16 · Title keeps the claim Martin chose on 2026-11-07, "Your desktop just became a backend"; second half "the age of connectors" proposed with the new thesis (not approved yet).
- 2026-12-16 · The article is written from Martin's own work with few external sources (his instruction): four sources, three of them Dlubal's own pages. The market overview (WebGPU, WebAssembly, other vendors, pricing) was cut.
- 2026-12-16 · Dlubal CALC is named and has its own section (his instruction), with the sentence that Dlubal Software is his main client. "Pioneer" is stated as his opinion; no "first on the market" claim.
- 2026-12-16 · Not on the page: the prototype's name, the test project's name, the client platform's name and the agent's name (`package.json` → `forbidden`).

## Published

(Date · where: LinkedIn, Facebook, X, Threads, Instagram, WhatsApp.)
