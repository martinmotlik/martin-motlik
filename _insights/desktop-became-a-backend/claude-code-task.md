# Zadání pro Claude Code: stránka článku „Your desktop just became a backend“

Balíček: `_insights/desktop-became-a-backend/` · větev `feature/insights-desktop-became-a-backend` · EP 03
Připraveno 2026-12-16. Pravidla: `.claude/skills/insights-article/SKILL.md` a jeho `references/`. Toto zadání je jen doplňuje o to, co je u tohoto článku jinak.

## Cíl

Sestavit anglickou stránku `insights/desktop-became-a-backend/index.html` z textu v `article.md` na šabloně webu a ukázat ji Martinovi v náhledu (desktop a telefon). Nic nenasazovat.

## Než začneš

1. Načti skill `insights-article` a `references/article.md`.
2. Přečti `README.md` tohoto balíčku (stav, rozhodnutí, „Open before approval“), `brief.md` a `assets.md`.
3. Spusť `python3 tools/insights/check-package.py desktop-became-a-backend` a ukaž Martinovi, co chybí.
4. Pracuj na větvi `feature/insights-desktop-became-a-backend`.

## Krok 1: dvě brány před stavbou

Skill vyžaduje schválení briefu a textu dřív, než se staví stránka. Obojí je zatím jen návrh.

- **Brief:** ukaž Martinovi tabulku „Title and slugs“ z `brief.md` (H1, `<title>`, dek, meta description, kategorie, čtyři tagy, slugy EN/CS/DE) a nech ji schválit nebo upravit.
- **Text:** projdi s Martinem jedenáct bodů v `README.md` → „Open before approval“. Jsou to věty o jeho vlastní práci a jedno místo `[TK]` v sekci `calc`.
- Text je Martinův a zůstává slovo od slova. Měň ho jen na jeho pokyn. Zkušenosti, čísla ani detaily z ukázek nedoplňuj sám.
- Každé schválení zapiš s datem do `README.md` (Status a Decisions).

Pokud Martin chce náhled dřív, než text schválí, stránku postav i tak: `[TK]` se zobrazí zvýrazněně (`<mark class="tk">`) a `check-package.py` bude vydání blokovat, dokud nezmizí.

## Krok 2: stavba stránky

Vzor je `_insights/mcp-power-outlet-for-ai/build-page.py` (stránka článku č. 2 postavená z `article.md` na šabloně článku č. 1). Zkopíruj ho do tohoto balíčku jako `build-page.py` a uprav:

- Konstanty `PATH`, `CS`, `DE`, `H1`, `TITLE`, `DESC`, `DEK`, `CLOSING`, `SHORT`, `CATEGORY`, `TAGS`, `DATE` podle `brief.md`.
- ID sekcí v tomto pořadí: `tabs`, `connectivity`, `backend`, `calc`, `building`, `limits`, `agents` (sekce `three-columns` vypuštěna 2026-12-18). Jsou to i kotvy kapitol podcastu, po vydání se nemění.
- Mapování figur na obrázky z `assets.md`: Figure 1 → `desktop-article-02-week`, Figure 2 → `desktop-article-03-chain`, Figure 3 → `desktop-article-04-calc`, Figure 4 → `desktop-article-05-doors`, hero → `desktop-article-01-hero`.

Čím se tento článek liší od článku č. 2:

- **Úvod stojí před prvním H2.** První odstavec je `p.lead`, další tři běžné odstavce, jako u článku č. 1. Dek je v `brief.md`, v `article.md` není.
- **Key takeaway** je v textu jako citace (`> **Key takeaway.** …`). Na stránce z něj udělej box `.takeaway`.
- **Zdroje jsou čtyři.** Každý patří do seznamu na stránce i do `citation[]` v JSON-LD. Odkaz na článek č. 2 v textu zdrojem není.
- **Obrázky zatím nejsou.** Použij schválené zástupné rámečky 16 : 9 s ID obrázku, dokud Martin nedodá finální soubory.
- **Blok podcastu:** značky `podcast:start/end` nech na místě podle šablony, epizoda zatím neexistuje. Tag „Podcast · N min“ na `/insights/` přidej až s epizodou.
- H2 piš holé (`<h2 id>`), `.h2-row` doplňuje `tools/build-podcast.py`.

Po stavbě: náhled na dev serveru, snímky celé stránky pro desktop 1440 px a telefon 390 px do `review/`, a `REVIEW_NOTES.md` s kontrolou, že text na stránce odpovídá `article.md` slovo od slova (stejně jako u článku č. 2).

## Krok 3: obrázky

- Plán a metadata jsou v `assets.md` (Title, Alt text, Tags, Description, Copyright; tagy oddělené čárkami). Alt texty jsou návrhy, přepiš je podle finálního obrázku.
- Hero je fotka Martina u stolu (Mac s prohlížečem vpředu, druhý počítač s RFEM vzadu). Originál patří do `Sources/originals/images/`, registrace v `tools/build-images.mjs` a OG ořez 1200 × 630 podle `references/article.md` → „Images“.
- Schémata (Figure 1, 2 a 5) ve stylu webu, 16 : 9, se širokými volnými okraji. Nic nesmí být natlačené k hranám.
- Figure 3 je Martinův vlastní záběr z CALC a RFEM. Figure 4 může znovu použít hlavní obrázek článku č. 2.
- V žádném obrázku nesmí být název prototypu, testovacího projektu ani platformy klienta.

## Krok 4: zbytek webu (až po schválení stránky)

Podle `references/article.md` → „The rest of the site“:

- `/insights/`: nový článek jako `a.featured`, článek č. 2 do mřížky, počty u filtrů, `Blog` JSON-LD, `insights/i18n/{cs,de}.json`.
- `llms.txt` → „## Insights“: věcné shrnutí, Key points, Topics, řádky s CS a DE titulkem.
- `package.json` → blok `site` (`lastmod`, `english_markers`), z něj čte `tools/build-i18n.py`.
- „Keep reading“ na všech třech článcích.

Překlady CS a DE, scénář podcastu (koncept je v `podcast/concept.md`), série příspěvků a Instagram story jsou další fáze skillu a přijdou až po schválení textu a stránky.

## Čeho se držet

- Nasazení (push do `main`) jen po Martinově výslovném „nasaď na produkci“.
- Před každým commitem, který se dotýká webu: `python3 tools/build-i18n.py --check`.
- Nikdy necommituj `services.html`. Neměň slugy publikovaných článků, `guid` epizod ani URL feedu.
- Na stránkách se nesmí objevit slova z `package.json` → `forbidden`. V textu je prototyp „my own model-review software“ a platforma klienta „a learning platform I work on for a client“.
- Dlubal CALC je v tomto článku jmenovitě a záměrně. Dvě sekce, které ho popisují (`backend` a `calc`), má před vydáním přečíst produktový tým Dlubalu.
- Odpovídej Martinovi česky, web piš v americké angličtině.

## Co Martinovi na konci ukázat

1. Výpis `check-package.py`.
2. Náhled stránky pro desktop a telefon.
3. Seznam toho, co čeká na jeho rozhodnutí: body z „Open before approval“, obrázky, pořadí dílů.
