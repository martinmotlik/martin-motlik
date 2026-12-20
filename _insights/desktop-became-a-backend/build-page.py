"""Builds insights/desktop-became-a-backend/index.html from article.md (the
text, word for word) on the template of article #1, with the components
approved for article #2 (numbered figures, the five-questions card, the
16:9 placeholders with the image ID, [TK] marks). Rerun it after article.md,
brief.md or assets.md change, until the page is approved; after that the page
is edited by hand like articles #1 and #2.

    python3 _insights/desktop-became-a-backend/build-page.py . _insights/desktop-became-a-backend/assets.md

While an image in assets.md has no files (Status: planned), its place shows a
placeholder with the image ID; once the image is registered in
tools/build-images.mjs and rendered (npm run images), set its Status to
`done` and rerun: the placeholder becomes the real <picture>.
"""
import html, json, os, re, subprocess, sys
from urllib.parse import quote

ROOT, ASSETS_MD = sys.argv[1], sys.argv[2]
PKG = f'{ROOT}/_insights/desktop-became-a-backend'
GEO = open(f'{ROOT}/insights/ai-visibility-for-aec/index.html', encoding='utf-8').read()
SITE = 'https://martinmotlik.com'
PATH = '/insights/desktop-became-a-backend/'
CS, DE = '/cs/insights/desktop-se-stal-backendem/', '/de/insights/desktop-wird-zum-backend/'   # proposed 2026-12-16, not approved
URL = SITE + PATH
H1 = 'Your desktop just became a backend: the age of connectors'       # proposed 2026-12-16 (57 characters)
TITLE = 'Your Desktop Just Became a Backend: The Age of Connectors'
DESC = ('BIM is the baseline in AEC. What decides competitiveness now is connectivity. '
        'A view from my own work, with Dlubal CALC and RFEM as the example.')
DEK = ('BIM is the baseline now. What decides who stays competitive is connectivity: what your software, '
       'your data and your team can talk to. This is what that looks like in my own work, with Dlubal CALC '
       'as the clearest example I know.')
CLOSING_H = 'Working on a similar challenge?'   # article #1's heading; the brief's "Sorting your own tools into columns?" went with the three-columns section (2026-12-18)
CLOSING = ('If you’re deciding what to connect, what moves to the browser and what stays on the desktop, '
           'I’d be happy to compare notes.')
SHORT = 'Desktop as a backend'
CATEGORY = 'AI in AEC'
TAGS = ['Model Context Protocol', 'Dlubal CALC', 'Structural analysis software', 'BIM']
DATE = '2026-12-20'          # the date of the article text; set to the release date when published
DATE_TXT = 'Dec 20, 2026'
IMG = 'desktop-article-'
esc = lambda s: html.escape(s, quote=True)


# ── image metadata from assets.md ────────────────────────────────────────────
meta = {}
for block in open(ASSETS_MD, encoding='utf-8').read().split('\n## ')[1:]:
    name = block.split('\n', 1)[0].strip()
    meta[name] = dict(re.findall(r'^- \*\*([^*]+):\*\* (.*)$', block, re.M))


MANIFEST = json.load(open(f'{ROOT}/assets/img/manifest.json', encoding='utf-8'))


def slug(name):
    """The rendered image: its own, or another article's ("Source slug" in assets.md)."""
    return meta[name].get('Source slug', name).strip()


def ready(name):
    """An image is used once assets.md says it is done and npm run images has rendered it."""
    return meta[name].get('Status', '').strip().startswith('done') and slug(name) in MANIFEST


def zoom_widths(name):
    """Renditions the lightbox may load: 1400 px and up (all of them for a small source)."""
    ws = [v['w'] for v in MANIFEST[name]['widths']]
    return [w for w in ws if w >= 1400] or ws[-1:]


def picture(slug, sizes, alt, mx, eager=False, indent=0):
    args = ['node', 'tools/picture.mjs', slug, '--sizes', sizes, '--alt', alt, '--max', str(mx), '--indent', str(indent)]
    if eager:
        args.append('--eager')
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=True).stdout.rstrip('\n')


def placeholder(name, indent):
    """Approved component (article #2, 2026-10-24): a 16:9 frame with the image ID."""
    p = ' ' * indent
    return (f'{p}<div class="img-ph" role="img" aria-label="{esc(meta[name]["Alt text"])}">\n'
            f'{p}  <span class="img-ph-id">{esc(name)}</span>\n'
            f'{p}  <span class="img-ph-t">{esc(meta[name]["Title"])}</span>\n'
            f'{p}</div>')


COL = '(min-width: 1004px) 700px, (min-width: 861px) calc(100vw - 304px), min(700px, calc(100vw - 48px))'
ZOOM_IC = ('<span class="fig-ic" aria-hidden="true"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
           'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6"></path><path d="M9 21H3v-6"></path>'
           '<path d="M21 3l-7 7"></path><path d="M3 21l7-7"></path></svg></span>')
fig_no = 0


def figure(img, key):
    """A numbered figure: the image links to its largest rendition (lightbox with JS)."""
    global fig_no
    fig_no += 1
    name = IMG + img
    m = meta[name]
    cap = re.sub(r'^Figure \d+\.\s*', '', m['Description'])
    label = f'<span class="fig-n">Figure {fig_no}</span> '
    if ready(name):
        src = slug(name)
        pic = picture(src, COL, esc(m['Alt text']), 1920, indent=10).replace('alt="', f'data-i18n-attr="alt:fig{fig_no}_alt" alt="', 1)
        zw = zoom_widths(src)
        frame = (f'        <a class="fig-zoom" href="/assets/img/{src}-{zw[-1]}.jpg" data-zoom-widths="{" ".join(map(str, zw))}" '
                 f'aria-label="Enlarge figure {fig_no}" data-i18n-attr="aria-label:zoom_fig:{fig_no}">\n{pic}\n          {ZOOM_IC}\n        </a>\n')
    else:
        frame = placeholder(name, 8) + '\n'
    return (f'      <figure class="fig" id="fig-{fig_no}">\n{frame}'
            f'        <figcaption data-k="{key}">{label}{esc(cap)}</figcaption>\n'
            f'      </figure>')


# ── the article text: _insights/<slug>/article.md, word for word ─────────────
# Markdown subset: ## headings, paragraphs, "- " and "1. " lists, **bold**,
# [links](url), [n] source references, \[ \] escapes, "> " quote (key
# takeaway); the italic figure notes "*\[Figure N: …\]*" become figures.
MD = open(f'{PKG}/article.md', encoding='utf-8').read()
IDS = {   # the ids are also the podcast chapter anchors: never change them after release
    'My working week already runs in tabs': ('tabs', 'My week already runs in tabs'),
    'BIM is the baseline. Connectivity is the parameter.': ('connectivity', 'Connectivity is the parameter'),
    'The desktop did not die. It became a backend.': ('backend', 'The desktop became a backend'),
    'Dlubal CALC: one environment that connects the rest': ('calc', 'Dlubal CALC'),
    'What building my own tools taught me': ('building', 'What building my own tools taught me'),
    'What I would not move yet': ('limits', 'What I would not move yet'),
    'The next user of desktop software is not a person': ('agents', 'The next user is not a person'),
}
FIGS = {'Figure 2:': '03-chain', 'Figure 3:': '04-calc', 'Figure 4:': '05-doors'}
# Captures with no figure note in article.md (the doc), placed after a paragraph:
# (section id, start of the paragraph) -> image. Numbering follows the page order.
AFTER = {('calc', 'A design-standard question'): '07-servers',
         ('calc', 'One thing does not change'): '08-check'}


def smart(s):
    """Typographic quotes as on the rest of the site (’ “ ”); the words stay."""
    s = s.replace("'", '’')
    s = re.sub(r'"(?=[\w\[(])', '“', s)
    return s.replace('"', '”')


cited = set()


def cite(m):
    n = m[1]
    first = n not in cited
    cited.add(n)
    idattr = f' id="cite-{n}"' if first else ''
    return f'<a class="cite"{idattr} href="#src-{n}" aria-label="Source {n}">{n}</a>'


def fmt(s):
    s = html.escape(smart(s), quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\[TK: (.+?)\]', lambda m: f'<mark class="tk">[TK: {m[1]}]</mark>', s)


def inline(t):
    t = t.replace('\\[', '[').replace('\\]', ']')
    out = []
    for seg in re.split(r'(\[[^\]]+\]\([^)]+\))', t):
        m = re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)', seg)
        if m:
            out.append(f'<a href="{esc(m[2])}" target="_blank" rel="noopener">{fmt(m[1])}</a>')
        else:
            out.append(re.sub(r' ?\[(\d)\]', cite, fmt(seg)))
    return ''.join(out)


text, sources_md = MD.split('\n## Sources\n')
blocks = [b.strip() for b in text.split('\n\n') if b.strip()]
assert blocks[0] == '# ' + H1, blocks[0]
assert blocks[1].startswith(DATE_TXT), blocks[1]
blocks = blocks[2:]

SECTIONS, body = [], []
sid, n = 'intro', 0     # the lead paragraphs stand before the first H2, as in article #1


def key(tag):
    global n
    n += 1
    return f'{sid}.{tag}{n}'


for b in blocks:
    if b.startswith('## '):
        title = b[3:]
        sid, short = IDS[title]
        SECTIONS.append((sid, short))
        n = 0
        # A bare H2, as in article #1: tools/build-podcast.py wraps the H2s that get
        # a chapter in <div class="h2-row"> with their "Listen from" chip.
        body.append(f'      <h2 data-k="{key("h2")}" id="{sid}">{inline(title)}</h2>')
        continue
    fig = next((v for k, v in FIGS.items() if b.startswith('*\\[' + k) or b.startswith('*[' + k)), None)
    if fig:
        body.append(figure(fig, key('figcaption')))
        continue
    if b.startswith('> '):
        m = re.fullmatch(r'> \*\*Key takeaway\.\*\* (.+)', b, re.S)
        assert m, b[:80]
        body.append(f'      <div class="takeaway">\n'
                    f'        <div data-k="{key("div")}" class="t"><span class="dot"></span>Key takeaway</div>\n'
                    f'        <p data-k="{key("p")}">{inline(m[1])}</p>\n'
                    f'      </div>')
        continue
    lines = b.split('\n')
    if all(l.startswith('- ') for l in lines):
        items = '\n'.join(f'        <li data-k="{key("li")}">{inline(l[2:])}</li>' for l in lines)
        body.append(f'      <ul>\n{items}\n      </ul>')
        continue
    if all(re.match(r'\d+\. ', l) for l in lines):
        items = [inline(re.sub(r'^\d+\. ', '', l)) for l in lines]
        # numbered items with a bold lead-in, as "My rules" in article #1
        lis = '\n'.join(f'        <li data-k="{key("li")}">' + re.sub(r'^<strong>(.+?)</strong>', r'<span class="lead-in">\1</span>', i) + '</li>' for i in items)
        body.append(f'      <ol class="steps">\n{lis}\n      </ol>')
        continue
    assert len(lines) == 1, b[:80]
    lead = ' class="lead"' if sid == 'intro' and n == 0 else ''
    body.append(f'      <p data-k="{key("p")}"{lead}>{inline(b)}</p>')
    extra = next((v for (s_, start), v in AFTER.items() if s_ == sid and b.startswith(start)), None)
    if extra:
        body.append(figure(extra, key('figcaption')))

assert fig_no == 5, fig_no
SOURCES = []   # "1. [Title](url) · Publisher, Month Year"
for l in sources_md.strip().split('\n'):
    m = re.fullmatch(r'\d+\. \[(.+?)\]\((.+?)\) · (.+)', l)
    assert m, l
    SOURCES.append((m[1], m[2], m[3]))
assert cited == {str(i) for i in range(1, len(SOURCES) + 1)}, cited

plain = re.sub(r'<[^>]+>', ' ', '\n'.join(b for b in body if '<figure' not in b))
plain = re.sub(r'<a class="cite".*?</a>', '', plain)
WORDS = len(re.findall(r'\w[\w\-’\']*', html.unescape(plain)))
READ = round(WORDS / 230)

toc = '\n'.join(f'        <a data-k="toc.a{i + 1}" href="#{s}">{esc(t)}</a>' for i, (s, t) in enumerate(SECTIONS))
toc_m = toc.replace('        <a', '          <a')

# ── head ─────────────────────────────────────────────────────────────────────
HERO = IMG + '01-hero'
hero_alt = meta[HERO]['Alt text']
head_top = GEO[:GEO.index('    <title>')]
head_assets = GEO[GEO.index('    <link rel="icon"'):GEO.index('    <!-- Preload only AVIF')]
geo_ld = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', GEO, re.S).group(1))
person = next(x for x in geo_ld['@graph'] if x['@type'] == 'Person')
ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'TechArticle', '@id': URL + '#article', 'headline': H1, 'description': DESC, 'inLanguage': 'en-US',
     'datePublished': DATE, 'dateModified': DATE,
     'author': {'@id': SITE + '/#martin-motlik'}, 'publisher': {'@id': SITE + '/#martin-motlik'},
     'mainEntityOfPage': URL,
     'image': [f'{SITE}/assets/img/{HERO}-1920.jpg', f'{SITE}/assets/img/{HERO}-og-1200.jpg'],
     'isPartOf': {'@id': SITE + '/insights/#blog'}, 'articleSection': CATEGORY,
     'keywords': ['connectivity', 'Model Context Protocol', 'MCP', 'Dlubal CALC', 'Dlubal Connector', 'RFEM 6',
                  'structural analysis software', 'desktop software', 'web applications', 'BIM', 'IFC', 'AEC software'],
     'about': [{'@type': 'Thing', 'name': 'Software connectivity in the AEC industry'},
               {'@type': 'SoftwareApplication', 'name': 'Dlubal CALC', 'applicationCategory': 'Structural analysis software'},
               {'@type': 'Thing', 'name': 'Architecture, engineering and construction industry'}],
     'wordCount': WORDS,
     'citation': [{'@type': 'CreativeWork', 'name': t, 'url': u,
                   'publisher': {'@type': 'Organization', 'name': p.split(',')[0]}} for t, u, p in SOURCES],
     'workTranslation': [{'@id': SITE + CS + '#article'}, {'@id': SITE + DE + '#article'}]},
    person,
    {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Insights', 'item': SITE + '/insights/'},
        {'@type': 'ListItem', 'position': 3, 'name': SHORT}]},
]}
ld_txt = json.dumps(ld, ensure_ascii=False, indent=2).replace('\n', '\n    ')
og_alt = hero_alt

if ready(HERO):
    preload = picture(HERO, '(min-width: 1128px) 1032px, calc(100vw - 48px)', esc(hero_alt), 1920, eager=True, indent=8)
    m = re.search(r'srcset="([^"]+\.avif[^"]*)"', preload)
    avifs = ' '.join(m[1].split())
    lcp = re.search(r'/assets/img/\S+-1280\.avif', avifs)
    preload_tag = (f'    <!-- Preload only AVIF: the cover is the LCP image. -->\n'
                   f'    <link rel="preload" as="image" type="image/avif" fetchpriority="high"\n'
                   f'          href="{lcp[0] if lcp else ""}"\n          imagesrcset="{avifs}"\n'
                   f'          imagesizes="(min-width: 1128px) 1032px, calc(100vw - 48px)">\n')
else:
    preload_tag = '    <!-- The cover is a placeholder until the hero photo exists (assets.md): nothing to preload. -->\n'

head = head_top + f'''    <title>{esc(TITLE)}</title>
    <meta name="description" content="{esc(DESC)}">
    <meta name="author" content="Martin Motlík">
    <link rel="canonical" href="{URL}">

    <!-- Language versions (tools/build-i18n.py). Every version lists all of them. -->
    <link rel="alternate" hreflang="en" href="{URL}">
    <link rel="alternate" hreflang="cs" href="{SITE}{CS}">
    <link rel="alternate" hreflang="de" href="{SITE}{DE}">
    <link rel="alternate" hreflang="x-default" href="{URL}">
    <link rel="alternate" type="application/rss+xml" title="Insights with Martin Motlík (podcast)" href="https://martinmotlik.com/podcast/feed.xml">

    <meta property="og:type" content="article">
    <meta property="og:site_name" content="Martin Motlík">
    <meta property="og:locale" content="en_US">
    <meta property="og:locale:alternate" content="cs_CZ">
    <meta property="og:locale:alternate" content="de_DE">
    <meta property="og:title" content="{esc(H1)}">
    <meta property="og:description" content="{esc(DESC)}">
    <meta property="og:url" content="{URL}">
    <meta property="og:image" content="{SITE}/assets/img/{HERO}-og-1200.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:type" content="image/jpeg">
    <meta property="og:image:alt" content="{esc(og_alt)}">
    <meta property="article:published_time" content="{DATE}">
    <meta property="article:modified_time" content="{DATE}">
    <meta property="article:author" content="https://martinmotlik.com/#martin-motlik">
    <meta property="article:section" content="{CATEGORY}">
''' + ''.join(f'    <meta property="article:tag" content="{esc(t)}">\n' for t in TAGS) + f'''
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@martinmotlik">
    <meta name="twitter:creator" content="@martinmotlik">
    <meta name="twitter:title" content="{esc(H1)}">
    <meta name="twitter:description" content="{esc(DESC)}">
    <meta name="twitter:image" content="{SITE}/assets/img/{HERO}-og-1200.jpg">
    <meta name="twitter:image:alt" content="{esc(og_alt)}">

''' + head_assets + preload_tag + f'''
    <script type="application/ld+json">
    {ld_txt}
  </script>

'''

# ── CSS: the template's, plus the components approved for article #2 ───────
css = GEO[GEO.index('    <style>\n        :root {'):GEO.index('</head>')]
NEW_CSS = '''/* ── 12 · FIGURES ────────────────────────────────────────────────────────────
   An image in the text column with its caption below. The image links to its
   3840 px file; with JS it opens in a native <dialog> (Esc, click outside or
   × closes it), with a link to the full-resolution file. */
article figure.fig{margin:var(--sp-6) 0}
.ins article a.fig-zoom{position:relative;display:block;aspect-ratio:16/9;border-radius:var(--r-panel);overflow:hidden;background:var(--s3);cursor:zoom-in;text-decoration:none}
.fig-zoom img{display:block;width:100%;height:100%;object-fit:cover}
.fig-zoom::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px rgba(28,43,51,.08);pointer-events:none}
.fig-ic{position:absolute;right:12px;bottom:12px;width:36px;height:36px;border-radius:50%;background:rgba(255,255,255,.94);color:var(--ink);display:grid;place-items:center;box-shadow:0 1px 2px rgba(28,43,51,.12),0 8px 20px -10px rgba(28,43,51,.35);transition:transform .2s}
.fig-zoom:hover .fig-ic{transform:scale(1.08)}
article figure.fig figcaption{margin-top:var(--sp-3);font-size:14px;line-height:1.55;color:var(--m1);text-wrap:pretty}
.fig-n{font-weight:600;color:var(--ink);margin-right:2px}
html:has(.zoom[open]){overflow:hidden}
.zoom{width:100vw;height:100dvh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:transparent;color:#fff}
.zoom::backdrop{background:rgba(9,9,11,.92)}
.zoom[open]{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:64px var(--gutter) 20px}
.zoom img{display:block;max-width:100%;max-height:calc(100dvh - 150px);width:auto;height:auto;border-radius:12px;background:#fff}
.zoom-foot{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:center;gap:6px 16px;max-width:900px;font-size:13px;line-height:1.5;text-align:center;color:rgba(255,255,255,.78)}
.zoom-foot a{color:#fff;font-weight:600;white-space:nowrap;text-decoration:none}
.zoom-foot a:hover{text-decoration:underline}
.zoom-x{position:fixed;top:12px;right:12px;width:44px;height:44px;border:0;border-radius:50%;background:rgba(255,255,255,.12);color:#fff;font:400 24px/1 Inter,system-ui,sans-serif;cursor:pointer}
.zoom-x:hover{background:rgba(255,255,255,.22)}
.zoom :focus-visible{outline:2px solid var(--on-dark-label);outline-offset:2px}

/* 13 · Placeholder for an image that does not exist yet: a 16:9 frame with the
   image ID from assets.md. A page with one must not be published. */
.img-ph{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;aspect-ratio:16/9;padding:24px;border:1.5px dashed rgba(28,43,51,.24);border-radius:var(--r-panel);background:repeating-linear-gradient(135deg,var(--s1) 0 14px,#fff 14px 28px);text-align:center}
.cover .img-ph{height:100%;border-radius:inherit}
.img-ph-id{font:600 13px/1.3 ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--blue);background:#fff;padding:4px 10px;border-radius:999px;box-shadow:0 0 0 1px rgba(28,43,51,.08)}
.img-ph-t{font-size:15px;font-weight:600;line-height:1.35;color:var(--m1);max-width:36ch}

/* 14 · A list inside the highlighted card (questions to ask), and the TK marks
   for text that is still missing: a page with one must not be published. */
.takeaway ol.steps{margin:var(--sp-4) 0 0}
.takeaway.ask ol.steps{margin:0}
/* Bulleted lists (article #1 had none): the paragraph rhythm below them too. */
article ul{margin:0 0 1.375rem}
.takeaway ol.steps>li::before{background:#fff}
mark.tk{padding:1px 6px;border-radius:6px;background:#FEF3C7;color:#92400E;font-weight:500;-webkit-box-decoration-break:clone;box-decoration-break:clone}

@media (prefers-reduced-motion:reduce){.fig-ic{transition:none}}

'''
anchor = '/* ── 11 · PODCAST'
assert anchor in css
css = css.replace(anchor, NEW_CSS + anchor, 1)

# ── body ─────────────────────────────────────────────────────────────────────
nav = GEO[GEO.index('<body>'):GEO.index('<main class="ins">')]
for old, new in (('/insights/ai-visibility-for-aec/', PATH), ('/cs/insights/data-aec-pro-vyhledavani-s-ai/', CS),
                 ('/de/insights/aec-daten-fuer-ki-suche/', DE)):
    assert f'href="{old}"' in nav, old
    nav = nav.replace(f'href="{old}"', f'href="{new}"')

byline = GEO[GEO.index('        <div class="byline" id="byline">'):GEO.index('          <span data-k="hero.span5" id="vo-meta">')]
if ready(HERO):
    cover = picture(HERO, '(min-width: 1128px) 1032px, calc(100vw - 48px)', esc(hero_alt), 1920, eager=True, indent=8)
    cover = cover.replace('alt="', 'data-i18n-attr="alt:cover_alt" alt="', 1)
else:
    cover = placeholder(HERO, 8)


def share(block):
    old_url = quote(SITE + '/insights/ai-visibility-for-aec/', safe='')
    old_title = quote('Be the source: getting AEC data ready for AI search', safe='')
    assert block.count(old_url) >= 6 and block.count(old_title) >= 3
    return block.replace(old_url, quote(URL, safe='')).replace(old_title, quote(H1, safe=''))


share_side = share(GEO[GEO.index('      <div class="share" role="group" aria-labelledby="share-h-side">'):GEO.index('    </aside>')])
share_row = share(GEO[GEO.index('      <div class="share-row">'):GEO.index('      <div class="tags">')])
closing = GEO[GEO.index('      <section class="closing"'):GEO.index('      <div class="share-row">')]
closing, k = re.subn(r'(<p data-k="closing.p3" class="cl-d">).*?(</p>)', lambda m: m.group(1) + esc(CLOSING) + m.group(2), closing)
assert k == 1
closing, k = re.subn(r'(<p data-k="closing.p2" class="cl-t" id="closing-h">).*?(</p>)', lambda m: m.group(1) + esc(CLOSING_H) + m.group(2), closing)
assert k == 1, 'closing heading not found'
author = GEO[GEO.index('      <div class="author">'):GEO.index('      <!-- Keep reading: the other articles.')]


def more_card(href, img, alt, n, title, date, date_txt, read, pod):
    shot = picture(img, '(min-width: 621px) 200px, 112px', alt, 900, indent=10).replace('alt="', f'data-i18n-attr="alt:more_a{n}_alt" alt="', 1)
    return f'''        <a class="more-card" href="{href}">
          <span class="mc-shot">
{shot}
          </span>
          <span class="mc-txt">
            <span class="mc-cat" data-i18n="cat_ai">AI in AEC</span>
            <span class="mc-t" data-i18n="more_a{n}_title">{title}</span>
            <span class="mc-m"><time datetime="{date}" data-i18n="more_a{n}_date">{date_txt}</time> &middot; <span data-i18n="read_{read}">{read} min read</span> &middot; <span data-i18n="podcast_tag">Podcast</span> {pod} min</span>
          </span>
        </a>
'''


more = ('      <!-- Keep reading: the other articles, newest first. -->\n'
        '      <section class="more" aria-labelledby="more-h">\n'
        '        <h2 class="src-h" id="more-h" data-i18n="more_title">Keep reading</h2>\n'
        + more_card('/insights/mcp-power-outlet-for-ai/', 'mcp-article-01-hero',
                    'ChatGPT&#x27;s answer next to a web-based 3D viewer where three doors missing fire-rating data are red',
                    2, 'A power outlet for AI: what MCP means for AEC', '2026-10-25', 'Oct 25, 2026', 14, 14)
        + more_card('/insights/ai-visibility-for-aec/', 'ai-search-hero',
                    'Martin Motl&iacute;k working on a laptop, surrounded by the icons of AI assistants',
                    1, 'Be the source: getting AEC data ready for AI search', '2026-10-06', 'Oct 6, 2026', 8, 14)
        + '        <p class="all-link"><a href="/insights/" data-i18n="more_all">All insights →</a></p>\n'
        '      </section>\n')

tags = '\n'.join(f'        <span data-k="tags.span{i + 1}">{esc(t)}</span>' for i, t in enumerate(TAGS))
src_items = '\n'.join(
    f'          <li id="src-{i}"><a href="{esc(u)}" target="_blank" rel="noopener"><span class="src-n">[{i}]</span>'
    f'<span data-k="sources-h.span{i + 1}" class="src-t"><strong>{fmt(t)}</strong> · {esc(p)}</span><span class="src-arr" aria-hidden="true">↗</span></a></li>'
    for i, (t, u, p) in enumerate(SOURCES, 1))
sources = f'''      <section class="sources" aria-labelledby="sources-h">
        <h2 data-k="sources-h.h21" class="src-h" id="sources-h">Sources</h2>
        <ol class="src-list" lang="en">
{src_items}
        </ol>
      </section>
'''

main = f'''<main class="ins">
  <section class="hero">
    <div class="glow" aria-hidden="true"></div>
    <div class="wrap hero-in">
      <nav class="crumbs" aria-label="Breadcrumb" data-i18n-attr="aria-label:crumbs_aria"><a href="/insights/" data-i18n="nav_insights">Insights</a><span>/</span><span data-k="hero.span1">{CATEGORY}</span></nav>
      <div class="head">
        <div data-k="hero.div2" class="cat">{CATEGORY}</div>
        <h1 data-k="hero.h13">{esc(H1)}</h1>
        <p data-k="hero.p4" class="dek">{esc(DEK)}</p>

{byline}          <span data-k="hero.span5" id="vo-meta"><time datetime="{DATE}">{DATE_TXT}</time> &middot; <span data-i18n="read_{READ}">{READ} min read</span></span>
        </div>
      </div>

      <div class="cover">
{cover}
      </div>
    </div>
  </section>

  <div class="body">
    <aside class="toc">
      <div class="lbl" data-i18n="toc_label">On this page</div>
      <nav id="toc" class="toc-links" aria-label="On this page" data-i18n-attr="aria-label:toc_aria">
{toc}
      </nav>
<!-- toc-pod:start · generated by tools/build-podcast.py -->
<!-- toc-pod:end -->
{share_side}    </aside>

    <article>

      <!-- One-column layouts: the sidebar is hidden and the contents fold up here. -->
      <details class="toc-m" id="toc-m">
        <summary><span id="toc-m-h" data-i18n="toc_mobile">In this article</span><svg class="chev" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg></summary>
        <nav class="toc-links" aria-labelledby="toc-m-h">
{toc_m}
        </nav>
      </details>

''' + '\n\n'.join(body) + f'''

<!-- podcast:start · generated by tools/build-podcast.py from podcast/podcast.json -->
<!-- podcast:end -->

{sources}
{closing}{share_row}      <div class="tags">
{tags}
      </div>

{author}{more}    </article>
  </div>

</main>

<p class="sr" id="sr-live" role="status" aria-live="polite"></p>

<!-- Figures open here, full size (script below); without JS their links open the file. -->
<dialog class="zoom" id="zoom" aria-label="Enlarged image" data-i18n-attr="aria-label:zoom_aria">
  <button class="zoom-x" type="button" data-zoom-close aria-label="Close" data-i18n-attr="aria-label:zoom_close">×</button>
  <picture><source id="zoom-avif" type="image/avif" sizes="100vw"><img id="zoom-img" alt="" sizes="100vw" decoding="async"></picture>
  <div class="zoom-foot"><span id="zoom-cap"></span><a id="zoom-full" href="#" target="_blank" rel="noopener" data-i18n="zoom_full">Open full resolution ↗</a></div>
</dialog>

<!-- pod-mini:start · generated by tools/build-podcast.py -->
<!-- pod-mini:end -->
'''

tail = GEO[GEO.index('<!-- pod-mini:end -->') + len('<!-- pod-mini:end -->\n'):]
tail = re.sub(r'<!-- pod-data:start.*?<!-- pod-data:end -->', '<!-- pod-data:start · generated by tools/build-podcast.py -->\n<!-- pod-data:end -->', tail, flags=re.S)
ZOOM_JS = '''
// — Figures: the image link opens the full-size file in the <dialog>. Plain
//   clicks only; modified clicks (new tab) and no-JS keep the link.
(function(){
  var dlg = document.getElementById('zoom');
  if (!dlg || !dlg.showModal) return;
  var avif = document.getElementById('zoom-avif'), img = document.getElementById('zoom-img');
  var cap = document.getElementById('zoom-cap'), full = document.getElementById('zoom-full');
  document.querySelectorAll('a.fig-zoom').forEach(function(a){
    a.addEventListener('click', function(e){
      if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      var href = a.getAttribute('href'), base = href.replace(/-\\d+\\.jpg$/, '');
      var widths = (a.getAttribute('data-zoom-widths') || '1400 1920 2560 3840').split(' ');
      var set = function(ext){ return widths.map(function(w){ return base + '-' + w + '.' + ext + ' ' + w + 'w'; }).join(', '); };
      avif.srcset = set('avif');
      img.srcset = set('jpg');
      img.src = href;
      img.alt = a.querySelector('img').alt;
      var fc = a.closest('figure').querySelector('figcaption');
      cap.textContent = fc ? fc.textContent.replace(/\\s+/g, ' ').trim() : '';
      full.href = href;
      dlg.showModal();
    });
  });
  dlg.addEventListener('click', function(e){
    if (e.target === dlg || e.target.closest('[data-zoom-close]')) dlg.close();
  });
  dlg.addEventListener('close', function(){ avif.removeAttribute('srcset'); img.removeAttribute('srcset'); img.removeAttribute('src'); });
})();
'''
i = tail.rindex('</script>')
tail = tail[:i] + ZOOM_JS + tail[i:]

page = head + css + '</head>\n' + nav + main + tail
os.makedirs(f'{ROOT}{PATH}', exist_ok=True)
open(f'{ROOT}{PATH}index.html', 'w', encoding='utf-8').write(page)
print('figures:', fig_no, ' placeholders:', page.count('class="img-ph"'), ' words:', WORDS, ' read:', READ,
      ' sources:', len(SOURCES), ' TK:', page.count('class="tk"'), ' bytes:', len(page.encode()))
