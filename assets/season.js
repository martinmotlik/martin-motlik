/* Season's greetings, shared by every page (styles: /assets/season.css).
 *
 * From START until the end of 1 January 2027 (Prague time) every page gets
 * a small gift button in the header, left of the language switch (left of the
 * menu button on phones). It opens the card over the current page; Escape,
 * the close button or "Back to the page" return to where the visitor was.
 * From 2 January 2027 the script adds nothing at all, so the site looks
 * exactly as before; the two <head> lines can then be removed at leisure.
 *
 *   first visit   the gold dot pulses and a small hint opens under the
 *                 button; it is shown once per browser (localStorage
 *                 "mm-season-2026") and closes with ×, the card, or by itself
 *   #greetings    a link to any page with this hash opens the card on arrival
 *   ?season-preview=2027-01-02   test any date (local only, nothing stored)
 *
 * Copy: EN, CS, DE from the page's <html lang>. The photo comes from the image
 * pipeline (Sources/originals/images/season-greeting-2026.jpg, slug
 * season-greeting-2026, portrait ladder 360-1080, AVIF + JPEG). */
(function () {
  var START = Date.parse('2026-12-20T00:00:00+01:00');
  var END = Date.parse('2027-01-02T00:00:00+01:00');      // shown up to and including 1 January 2027
  var KEY = 'mm-season-2026', HASH = '#greetings';

  var now = Date.now();
  var m = /[?&]season-preview=(\d{4}-\d{2}-\d{2})/.exec(location.search);
  if (m) now = Date.parse(m[1] + 'T12:00:00+01:00');
  if (!(now >= START && now < END)) return;

  var COPY = {
    en: {
      button: 'Season’s greetings – open the card',
      hintTitle: 'Season’s greetings', hintLink: 'Open my card →', dismiss: 'Dismiss',
      dialog: 'Season’s greetings', close: 'Close', back: 'Back to the page',
      title: 'Merry Christmas & Happy New Year 2027',
      text: [
        'Christmas is about good moments and a little fun, so this year I brought in some help: Hettie, my dachshund, who is celebrating her very first Christmas with me.',
        'Thank you to the whole community around me for the great collaboration in 2026. The new year will bring plenty of challenges, and one rule still applies: the more AI we have, the more work there is for us.',
        'Wishing you a wonderful Christmas with your loved ones and a happy, successful 2027!'
      ],
      sign: 'Martin',
      alt: 'Christmas card: Martin in a Santa hat holding Hettie, his dachshund, with the words Merry Christmas and Happy New Year 2027'
    },
    cs: {
      button: 'Vánoční přání – otevřít',
      hintTitle: 'Vánoční přání', hintLink: 'Otevřít přání →', dismiss: 'Skrýt',
      dialog: 'Vánoční přání', close: 'Zavřít', back: 'Zpět na stránku',
      title: 'Veselé Vánoce a šťastný nový rok 2027',
      text: [
        'Vánoce jsou o krásných chvílích a troše zábavy, a tak jsem si letos přizval posilu: jezevčici Hettie, která se mnou slaví své úplně první Vánoce.',
        'Děkuji celé komunitě kolem sebe za skvělou spolupráci v roce 2026. Nový rok přinese spoustu výzev a jedno pravidlo platí dál: čím víc AI, tím víc práce pro nás.',
        'Přeji vám krásné Vánoce v kruhu nejbližších a šťastný a úspěšný rok 2027!'
      ],
      sign: 'Martin',
      alt: 'Vánoční přání: Martin v santovské čepici drží jezevčici Hettie, nápis Merry Christmas and Happy New Year 2027'
    },
    de: {
      button: 'Weihnachtsgruß – Karte öffnen',
      hintTitle: 'Weihnachtsgruß', hintLink: 'Karte öffnen →', dismiss: 'Ausblenden',
      dialog: 'Weihnachtsgruß', close: 'Schließen', back: 'Zurück zur Seite',
      title: 'Frohe Weihnachten und ein gutes neues Jahr 2027',
      text: [
        'Weihnachten steht für schöne Momente und ein bisschen Spaß – deshalb habe ich mir dieses Jahr Verstärkung geholt: meine Dackeldame Hettie, die mit mir ihr allererstes Weihnachtsfest feiert.',
        'Vielen Dank an die ganze Community um mich herum für die großartige Zusammenarbeit im Jahr 2026. Das neue Jahr bringt viele Herausforderungen mit sich, und eine Regel gilt weiterhin: Je mehr KI, desto mehr Arbeit für uns.',
        'Ich wünsche Ihnen ein wunderschönes Weihnachtsfest im Kreis Ihrer Liebsten und ein glückliches, erfolgreiches Jahr 2027!'
      ],
      sign: 'Martin',
      alt: 'Weihnachtskarte: Martin mit Weihnachtsmütze hält seine Dackeldame Hettie, dazu der Schriftzug Merry Christmas and Happy New Year 2027'
    }
  };
  var t = COPY[(document.documentElement.lang || 'en').slice(0, 2)] || COPY.en;
  var root = document.documentElement;
  var IMG = '/assets/img/season-greeting-2026-';
  var W = [360, 540, 720, 1080];
  var srcset = function (ext) { return W.map(function (w) { return IMG + w + '.' + ext + ' ' + w + 'w'; }).join(', '); };
  var GIFT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/></svg>';
  var esc = function (s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); };
  var reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var seen = false;
  try { seen = localStorage.getItem(KEY) === '1'; } catch (e) {}

  var nav, lang, logo, btn, dot, hint, wrap, lastFocus;

  /* ── Header button: copies the language switch's fill and corners and the
     logo's ink, so it follows the header from dark (home hero) to white. */
  function theme() {
    if (!btn) return;
    var g = getComputedStyle(lang), ink = getComputedStyle(logo).color;
    btn.style.setProperty('--sg-bg', g.backgroundColor);
    btn.style.setProperty('--sg-radius', g.borderTopLeftRadius);
    btn.style.setProperty('--sg-ink', ink);
    if (lang.offsetHeight) btn.style.setProperty('--sg-size', lang.offsetHeight + 'px');
    else btn.style.removeProperty('--sg-size');
  }
  function retheme() { theme(); setTimeout(theme, 350); }   // header colours fade over 0.3 s

  function mountButton() {
    nav = document.getElementById('main-nav') || document.querySelector('nav.nav');
    lang = nav && nav.querySelector('.lang-group');
    logo = nav && nav.querySelector('.nav-logo');
    if (!lang || !logo || nav.querySelector('.sg-btn')) return false;
    btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'sg-btn';
    btn.setAttribute('aria-label', t.button);
    btn.setAttribute('aria-haspopup', 'dialog');
    btn.title = t.hintTitle;
    btn.innerHTML = GIFT + '<span class="sg-dot' + (seen || reduced ? '' : ' is-pulse') + '" aria-hidden="true"></span>';
    dot = btn.querySelector('.sg-dot');
    lang.parentNode.insertBefore(btn, lang);
    btn.addEventListener('click', function () { open(); });
    theme();
    // Headers fade their colours in on load and on scroll: read them again once that ends.
    nav.addEventListener('transitionend', function (e) { if (e.target !== btn) theme(); });
    window.addEventListener('load', retheme);
    new MutationObserver(retheme).observe(nav, { attributes: true, attributeFilter: ['class'] });
    new MutationObserver(function () { retheme(); if (root.classList.contains('menu-open')) closeHint(); })
      .observe(root, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', function () { theme(); placeHint(); }, { passive: true });
    return true;
  }

  /* ── One-time hint */
  function placeHint() {
    if (!hint || !btn) return;
    var r = btn.getBoundingClientRect(), vw = document.documentElement.clientWidth;
    var gutter = parseFloat(getComputedStyle(root).getPropertyValue('--gutter')) || 24;
    var w = hint.offsetWidth, cx = r.left + r.width / 2;
    var left = Math.min(Math.max(gutter, cx + 48 - w), vw - gutter - w);
    hint.style.left = left + 'px';
    hint.style.top = Math.round(r.bottom + 12) + 'px';
    hint.querySelector('.sg-hint-caret').style.left = Math.round(cx - left) + 'px';
  }
  function showHint() {
    if (seen || !btn || root.classList.contains('menu-open') || wrap) return;
    if (!btn.offsetParent) return;                          // header button not on screen
    seen = true;
    try { localStorage.setItem(KEY, '1'); } catch (e) {}
    hint = document.createElement('div');
    hint.className = 'sg-hint';
    hint.setAttribute('role', 'status');
    hint.innerHTML =
      '<span class="sg-hint-caret" aria-hidden="true"></span>' +
      '<div class="sg-hint-box">' +
        '<button type="button" class="sg-hint-open"><img src="' + IMG + '360.jpg" alt="" width="40" height="50">' +
        '<span class="sg-hint-t"><strong>' + esc(t.hintTitle) + '</strong><span>' + esc(t.hintLink) + '</span></span></button>' +
        '<button type="button" class="sg-hint-x" aria-label="' + esc(t.dismiss) + '">×</button>' +
      '</div>';
    document.body.appendChild(hint);
    placeHint();
    hint.querySelector('.sg-hint-open').addEventListener('click', function () { open(); });
    hint.querySelector('.sg-hint-x').addEventListener('click', function () { closeHint(); });
    requestAnimationFrame(function () { hint && hint.classList.add('is-in'); });
    setTimeout(closeHint, 15000);
  }
  function closeHint() {
    if (!hint) return;
    var h = hint; hint = null;
    h.classList.remove('is-in');
    setTimeout(function () { h.remove(); }, 400);
  }

  /* ── The card */
  function behind(on) {
    [].forEach.call(document.body.children, function (el) {
      if (el === wrap || /^(SCRIPT|STYLE|TEMPLATE)$/.test(el.tagName)) return;
      if ('inert' in el) el.inert = on;
    });
  }
  function open() {
    if (wrap) return;
    closeHint();
    if (dot) dot.classList.remove('is-pulse');
    lastFocus = document.activeElement;
    wrap = document.createElement('div');
    wrap.className = 'sg-wrap';
    wrap.innerHTML =
      '<div class="sg-backdrop"></div>' +
      '<button type="button" class="sg-close" aria-label="' + esc(t.close) + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>' +
      '<div class="sg-stage">' +
        '<div class="sg-dialog" role="dialog" aria-modal="true" aria-labelledby="sg-title">' +
          '<picture><source type="image/avif" srcset="' + srcset('avif') + '" sizes="(max-width: 859px) 320px, 424px">' +
          '<img class="sg-photo" src="' + IMG + '720.jpg" srcset="' + srcset('jpg') + '" sizes="(max-width: 859px) 320px, 424px" width="1600" height="2000" alt="' + esc(t.alt) + '"></picture>' +
          '<div class="sg-text">' +
            '<h2 id="sg-title">' + esc(t.title) + '</h2>' +
            t.text.map(function (p) { return '<p>' + esc(p) + '</p>'; }).join('') +
            '<p class="sg-sign">' + esc(t.sign) + '</p>' +
            '<button type="button" class="sg-back">' + esc(t.back) + '</button>' +
          '</div>' +
        '</div>' +
      '</div>';
    document.body.appendChild(wrap);
    root.classList.add('sg-open');
    behind(true);
    wrap.querySelector('.sg-close').addEventListener('click', function () { close(); });
    wrap.querySelector('.sg-back').addEventListener('click', function () { close(); });
    wrap.querySelector('.sg-stage').addEventListener('click', function (e) { if (e.target === e.currentTarget) close(); });
    requestAnimationFrame(function () { requestAnimationFrame(function () { wrap && wrap.classList.add('is-in'); }); });
    setTimeout(function () { wrap && wrap.querySelector('.sg-back').focus({ preventScroll: true }); }, 60);
  }
  function close() {
    if (!wrap) return;
    var w = wrap; wrap = null;
    w.classList.remove('is-in');
    w.classList.add('is-out');
    root.classList.remove('sg-open');
    behind(false);
    if (location.hash === HASH) history.replaceState(null, '', location.pathname + location.search);
    setTimeout(function () { w.remove(); }, reduced ? 0 : 240);
    var f = lastFocus && document.contains(lastFocus) && lastFocus !== document.body ? lastFocus : btn;
    if (f) f.focus({ preventScroll: true });
  }
  document.addEventListener('keydown', function (e) {
    if (!wrap) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    if (e.key !== 'Tab') return;                            // keep Tab inside the card
    var items = [].slice.call(wrap.querySelectorAll('button'));
    var i = items.indexOf(document.activeElement);
    if (e.shiftKey && i <= 0) { e.preventDefault(); items[items.length - 1].focus(); }
    else if (!e.shiftKey && i === items.length - 1) { e.preventDefault(); items[0].focus(); }
  });
  window.addEventListener('hashchange', function () { if (location.hash === HASH) open(); });

  function init() {
    mountButton();
    if (location.hash === HASH) open();
    else setTimeout(showHint, 1200);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
