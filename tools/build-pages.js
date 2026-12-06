#!/usr/bin/env node
/* ============================================================
   Estavo v3 — service page builder

   The eleven service destinations share one shell: head,
   analytics, header, drawer and footer are identical, and only
   the <main> content differs. Authoring that by hand 22 times
   would guarantee drift between languages and routes, so the
   shell is generated here from tools/routes.json and the page
   bodies in tools/pages/.

   Every page it emits must still pass tools/qa.js.

   Usage: node tools/build-pages.js
   ============================================================ */
'use strict';

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const ROOT = path.join(__dirname, '..');
const OUTPUT = process.env.LANDING_OUTPUT_DIR || ROOT;
const routes = JSON.parse(fs.readFileSync(path.join(__dirname, 'routes.json'), 'utf8'));
const SITE = 'https://estavo-brokers.com';
const { applyDaily } = require('./daily/render');
function withDaily(html, key, lang) { return applyDaily(html, key, lang); }


/* Commercial pages share the reading rhythm and interaction layer, while
   route assets remain responsible for the product demonstration. Keeping the
   manifest here prevents every commercial route from inheriting Market's
   browser, AI and PDF payload. */
const ROUTE_ASSETS = {
  /* Market is a self-contained page system (.mk-*): it no longer uses the
     shared commercial card layer. */
  market: {
    styles: ['/assets/css/market.css'],
    scripts: ['/assets/js/market-landing.js'],
  },
  websites: {
    styles: ['/assets/css/commercial.css', '/assets/css/pages/websites.css'],
    scripts: ['/assets/js/commercial-page.js'],
  },
  ai: {
    styles: ['/assets/css/commercial.css', '/assets/css/pages/ai.css'],
    scripts: ['/assets/js/commercial-page.js', '/assets/js/ai-conversation.js'],
  },
  listings: {
    styles: ['/assets/css/commercial.css', '/assets/css/pages/listings.css'],
    scripts: ['/assets/js/commercial-page.js'],
  },
  enterprise: {
    styles: ['/assets/css/commercial.css', '/assets/css/pages/enterprise.css'],
    scripts: ['/assets/js/commercial-page.js'],
  },
  meta: {
    styles: ['/assets/css/commercial.css', '/assets/css/pages/meta.css'],
    scripts: ['/assets/js/commercial-page.js'],
  },
  enhance: {
    styles: ['/assets/css/pages/enhance.css'],
    scripts: [],
  },
};

/* Broker-community pages (Nov 2026) share the Market page system (.mk-*)
   plus a small shared layer (pages/community.css) and their own optional
   page stylesheet/script, so every destination looks like one product. */
const COMMUNITY_ROUTES = ['developers', 'jobs', 'challenges', 'broker-ai', 'insights', 'integrations'];
for (const key of COMMUNITY_ROUTES) {
  const own = (rel) => (fs.existsSync(path.join(ROOT, rel.replace(/^\//, ''))) ? [rel] : []);
  ROUTE_ASSETS[key] = {
    styles: ['/assets/css/market.css', '/assets/css/pages/community.css', ...own(`/assets/css/pages/${key}.css`)],
    scripts: ['/assets/js/market-landing.js', ...own(`/assets/js/pages/${key}.js`)],
  };
}
const MK_FAMILY = new Set(['market', ...COMMUNITY_ROUTES]);

/* Static assets are served with a long immutable cache, so every local
   CSS/JS reference carries a deterministic content hash: a rebuilt file
   gets a new URL, an unchanged one keeps its cached copy. */
function versioned(url) {
  const file = path.join(ROOT, url.replace(/^\//, ''));
  const hash = crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex').slice(0, 10);
  return `${url}?v=${hash}`;
}

/* Real product + soft 3D (owner-approved 4 Nov 2026): every route loads the
   composition kit (pd.css/pd.js) and the site layer (hero layouts, flattened
   card grids). They come last so they win over page systems. */
const FX_STYLES = ['/assets/css/pd.css', '/assets/css/fx-site.css'];
const FX_SCRIPTS = ['/assets/js/pd.js', '/assets/js/try-popup.js'];
/* Sites pages convert to website creation; every other page to free Estavo Market. */
const TRY_AUDIENCE = { websites: 'individual', enterprise: 'company' };
const SITE_ROUTES = new Set(['websites', 'enterprise', 'ai', 'marketing', 'meta', 'listings', 'examples', 'enhance']);

function routeStyles(key) {
  return [...(ROUTE_ASSETS[key]?.styles || []), ...FX_STYLES]
    .map((href) => `    <link rel="stylesheet" href="${versioned(href)}" />`)
    .join('\n');
}

function routeScripts(key) {
  return [...(ROUTE_ASSETS[key]?.scripts || []), ...FX_SCRIPTS]
    .map((src) => `    <script src="${versioned(src)}" defer></script>`)
    .join('\n');
}

/* Analytics markup is copied verbatim from the parent page so
   measurement stays consistent across every route. */
const GTAG = `    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-NVFZMXPPLF"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag() { dataLayer.push(arguments); }
        gtag('js', new Date());

        gtag('config', 'G-NVFZMXPPLF');
    </script>
    <!-- Meta Pixel Code -->
    <script>
        !function (f, b, e, v, n, t, s) {
            if (f.fbq) return; n = f.fbq = function () {
                n.callMethod ?
                    n.callMethod.apply(n, arguments) : n.queue.push(arguments)
            };
            if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0';
            n.queue = []; t = b.createElement(e); t.async = !0;
            t.src = v; s = b.getElementsByTagName(e)[0];
            s.parentNode.insertBefore(t, s)
        }(window, document, 'script',
            'https://connect.facebook.net/en_US/fbevents.js');
        fbq('init', '1693755678488065');
        fbq('track', 'PageView');
    </script>
    <noscript><img height="1" width="1" style="display:none"
            src="https://www.facebook.com/tr?id=1693755678488065&ev=PageView&noscript=1" /></noscript>
    <!-- End Meta Pixel Code -->`;

/* Titles and descriptions land inside attributes and <title>,
   so a raw & or quote would produce invalid markup. Two English
   titles legitimately contain "&" (Data & coverage, Buyers &
   marketing), so escaping is required, not optional. */
function esc(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

/* The shared design layer used to be inlined (≈129 KB) into every service
   page. It is now written once to a hashed, cacheable stylesheet and linked,
   so a broker moving between pages downloads it only once. The font
   preconnect/link tags before it stay inline. */
function criticalCss() {
  const raw = fs.readFileSync(path.join(__dirname, 'partials', 'critical.css'), 'utf8');
  const open = raw.indexOf('<style id="es-design-critical">');
  if (open < 0) return raw;
  const close = raw.indexOf('</style>', open);
  const css = raw.slice(open + '<style id="es-design-critical">'.length, close);
  const rel = '/assets/css/site-critical.css';
  const file = path.join(ROOT, rel.slice(1));
  if (!fs.existsSync(file) || fs.readFileSync(file, 'utf8') !== css) fs.writeFileSync(file, css);
  return raw.slice(0, open) + `<link rel="stylesheet" href="${versioned(rel)}" />` + raw.slice(close + '</style>'.length);
}

function partial(name) {
  return fs.readFileSync(path.join(__dirname, 'partials', name), 'utf8');
}

/* Keep the persistent conversion action aligned with the page's intent.
   Market/editorial visitors should not see a competing Sites button, while
   integration visitors need the enquiry on the page rather than a product
   detour. The homepage keeps the default Sites action and presents Market as
   its parallel hero action. */
function header(route, lang) {
  const isAr = lang === 'ar';
  const marketRoutes = new Set(['data', 'market', 'broker-ai']);
  /* Community destinations open the matching app screen. Their links keep
     their path through referral.js (data-keep-path) and survive sign-up. */
  const deepActions = {
    developers: { href: routes.cta.developers, track: 'developers_opened', label: isAr ? 'تصفح المطورين' : 'Browse developers', shortLabel: isAr ? 'المطورين' : 'Developers' },
    jobs: { href: routes.cta.jobs, track: 'jobs_opened', label: isAr ? 'شوف الوظائف المتاحة' : 'See open jobs', shortLabel: isAr ? 'الوظائف' : 'Jobs' },
    challenges: { href: routes.cta.game, track: 'game_opened', label: isAr ? 'العب دلوقتي' : 'Play now', shortLabel: isAr ? 'العب' : 'Play' },
    insights: { href: routes.cta.daily, track: 'daily_opened', label: isAr ? 'تابع أخبار السوق' : 'Follow market news', shortLabel: isAr ? 'أخبار السوق' : 'News' },
  };
  const action = deepActions[route.key]
    ? { ...deepActions[route.key], keepPath: true }
    : marketRoutes.has(route.key)
    ? {
        href: routes.cta.market,
        track: 'market_opened',
        label: isAr ? 'تصفح السوق مجانا' : 'Open the market free',
        shortLabel: isAr ? 'تصفح السوق' : 'Open Market',
      }
    : route.key === 'integrations'
      ? {
          href: '#request',
          track: 'integration_enquiry_submitted',
          label: isAr ? 'كلمنا عن الربط' : 'Discuss an integration',
          shortLabel: isAr ? 'تواصل معنا' : 'Contact us',
        }
      : route.key === 'enterprise'
        ? {
            href: routes.cta.website_company,
            track: 'website_preview_started',
            label: isAr ? 'ابدأ موقع شركتك ببلاش' : 'Start your company website free',
            shortLabel: isAr ? 'موقع شركتك' : 'Company site',
          }
      : route.key === 'websites'
        ? {
            href: routes.cta.website_individual,
            track: 'website_preview_started',
            label: isAr ? 'اعمل موقعك ببلاش' : 'Create your free website',
            shortLabel: isAr ? 'موقعك ببلاش' : 'Free website',
          }
      : {
          href: routes.cta.website,
          track: 'website_preview_started',
          label: isAr ? 'اعمل موقعك ببلاش' : 'Create your free website',
          shortLabel: isAr ? 'موقعك ببلاش' : 'Free website',
        };

  const defaultLabel = isAr
    ? 'اعمل موقعك ببلاش'
    : 'Create your free website';
  const defaultShortLabel = isAr ? 'موقعك ببلاش' : 'Free website';
  const marketLabel = isAr
    ? 'تصفح السوق مجانا'
    : 'Open the market free';
  const marketShortLabel = isAr
    ? 'تصفح السوق'
    : 'Open Market';

  const directRoutes = {
    data: 'market',
    market: 'market',
    websites: 'websites',
    ai: 'ai',
    integrations: 'integrations',
    marketing: 'marketing',
    meta: 'meta',
    insights: 'insights',
    listings: 'listings',
    enterprise: 'enterprise',
    examples: 'examples',
    enhance: 'enhance',
    developers: 'developers',
    jobs: 'jobs',
    challenges: 'challenges',
    'broker-ai': 'broker-ai',
  };
  const activeKey = directRoutes[route.key];
  const activeHref = activeKey
    ? `/${activeKey}/${isAr ? '' : 'en.html'}`
    : null;

  let markup = partial(`header.${lang}.html`)
    .replaceAll(routes.cta.website, action.href)
    .replaceAll(routes.cta.market, action.href)
    .replaceAll('website_preview_started', action.track)
    .replaceAll('market_opened', action.track)
    .replaceAll(defaultLabel, action.label)
    .replaceAll(defaultShortLabel, action.shortLabel)
    .replaceAll(marketLabel, action.label)
    .replaceAll(marketShortLabel, action.shortLabel);

  if (activeHref) {
    markup = markup.replaceAll(`href="${activeHref}"`, `href="${activeHref}" aria-current="page"`);
  }

  if (action.keepPath) {
    markup = markup.replaceAll(`data-track="${action.track}"`, `data-track="${action.track}" data-keep-path`);
  }

  if (MK_FAMILY.has(route.key)) {
    markup = markup.replace('<body class="es es-landing">', '<body class="es es-landing es-route-mk">');
  }

  /* The Market page is a single-conversion page: its desktop nav moves
     through the page instead of offering the other products (they stay in
     the drawer and footer). */
  if (route.key === 'market') {
    const links = isAr
      ? [['#daily', 'أخبار السوق'], ['#data', 'بيانات المشاريع'], ['#compare', 'المقارنة'], ['#ai-expert', 'مساعد البروكر'], ['#faq', 'الأسئلة الشائعة']]
      : [['#daily', "What's new"], ['#data', 'Project data'], ['#compare', 'Compare'], ['#ai-expert', 'Broker assistant'], ['#faq', 'FAQ']];
    const nav = links.map(([href, label]) => `                <a href="${href}">${label}</a>`).join('\n');
    markup = markup
      .replace(/(<nav class="es-header__nav"[^>]*>)[\s\S]*?(<\/nav>)/, `$1\n${nav}\n            $2`)
      .replace('<body class="es es-landing es-route-mk">', '<body class="es es-landing es-route-mk es-route-market">');
  }

  return markup;
}

function decorateLandingBody(body, route, lang) {
  if (MK_FAMILY.has(route.key) || body.includes('data-word-reveal')) return body;

  const heading = /<h2([^>]*)>([\s\S]*?)<\/h2>/g;
  const headings = Array.from(body.matchAll(heading));
  if (headings.length) {
    const minimum = lang === 'ar' ? 35 : 55;
    const selected = headings.find((match) => match[2].replace(/<[^>]*>/g, '').trim().length >= minimum) || headings[0];
    const attrs = selected[1];
    const content = selected[2];
    const classMatch = attrs.match(/\bclass="([^"]*)"/);
    const nextAttrs = classMatch
      ? attrs.replace(classMatch[0], `class="${classMatch[1]} es-tagline-reveal"`)
      : `${attrs} class="es-tagline-reveal"`;
    const replacement = `<h2${nextAttrs} data-word-reveal><span class="es-tagline-line">${content}</span></h2>`;
    return body.slice(0, selected.index) + replacement + body.slice(selected.index + selected[0].length);
  }

  return body;
}

/* Published service pages live one directory below the site root.
   Keep authoring templates readable with root-style paths, then
   emit depth-aware relative paths so navigation and assets work
   both on the production domain and in a local folder preview. */
function relativizeForServicePage(doc) {
  return doc
    .replace(/\b(href|src|action)="\/(?!\/)/g, '$1="../')
    .replace(/url\((['"]?)\//g, 'url($1../');
}

function head(opts) {
  const { lang, dir, canonical, altUrl, ogImage, ogLocale, altLocale } = opts;
  const title = esc(opts.title);
  const description = esc(opts.description);
  const isAr = lang === 'ar';
  const styles = routeStyles(opts.key);
  return `<!DOCTYPE html>
<html lang="${lang}" dir="${dir}">

<head>
    <meta charset="UTF-8" />
${GTAG}
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="theme-color" content="#fafcff" />
    <meta name="author" content="Estavo" />

    <title>${title}</title>
    <meta name="description" content="${description}" />

    <meta name="robots" content="${opts.noindex ? 'noindex, follow' : 'index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1'}" />

    <link rel="canonical" href="${canonical}" />
    <link rel="alternate" hreflang="${isAr ? 'ar' : 'en'}" href="${canonical}" />
    <link rel="alternate" hreflang="${isAr ? 'en' : 'ar'}" href="${altUrl}" />
    <link rel="alternate" hreflang="x-default" href="${isAr ? canonical : altUrl}" />

    <meta property="og:site_name" content="Estavo" />
    <meta property="og:title" content="${title}" />
    <meta property="og:description" content="${description}" />
    <meta property="og:image" content="${SITE}/assets/og/${ogImage}" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:locale" content="${ogLocale}" />
    <meta property="og:locale:alternate" content="${altLocale}" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="${canonical}" />

    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:site" content="@estavospace" />
    <meta name="twitter:title" content="${title}" />
    <meta name="twitter:description" content="${description}" />
    <meta name="twitter:image" content="${SITE}/assets/og/${ogImage}" />

    <link rel="icon" type="image/png" sizes="32x32" href="/assets/logo/Estavo%20Icon.png" />
    <link rel="shortcut icon" href="/assets/logo/Estavo%20Icon.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="/assets/logo/Estavo%20Icon.png" />
    <link rel="manifest" href="/site.webmanifest" />

${styles}
${criticalCss()}

    <link rel="preload" as="style" href="${versioned('/assets/css/estavo-v3.css')}"
        onload="this.onload=null;this.rel='stylesheet'" />
    <noscript>
        <link rel="stylesheet" href="${versioned('/assets/css/estavo-v3.css')}" />
    </noscript>
</head>
`;
}


/* Serious-broker strip (Dec 2026 brand pass): every product page carries the
   community mark and one plain line on how a professional broker uses that
   tool. It sits just before the page's closing call to action. */
const PRO_FACTS = {
  ar: ['من غير نسبة من عمولتك', 'السوق وموقعك ونشاط عملاءك مجانا', '6,600+ بروكر مسجل'],
  en: ['No cut of your commission', 'The market, your website and client activity are free', '6,600+ registered brokers'],
};
function proStrip(route, lang) {
  const line = route[lang] && route[lang].pro;
  if (!line) return '';
  const isAr = lang === 'ar';
  const facts = PRO_FACTS[lang].map((f) => `<li>${esc(f)}</li>`).join('');
  return `<aside class="es-pro-strip" aria-label="${isAr ? 'الجيل الجديد من البروكرز المحترفين' : 'New generation of professional brokers'}"><div class="es-pro-strip__in" data-reveal><p class="es-pro-strip__eyebrow">${isAr ? 'إستاڤو · الجيل الجديد من البروكرز المحترفين في مصر' : 'Estavo · The new generation of professional brokers in Egypt'}</p><p class="es-pro-strip__line">${isAr ? esc(line).replace(/([A-Za-z][A-Za-z0-9+ .]*[A-Za-z0-9+])/g, '<bdi>$1</bdi>') : esc(line)}</p><ul class="es-pro-strip__facts">${facts}</ul></div></aside>\n`;
}
function withProStrip(body, route, lang) {
  const strip = proStrip(route, lang);
  if (!strip) return body;
  const at = body.lastIndexOf('<section');
  return at < 0 ? body + strip : body.slice(0, at) + strip + body.slice(at);
}

/* Community label in every hero (Dec 2026 brand pass): the same mark the
   homepage opens with, placed just above the page's own eyebrow so a
   visitor sees it without scrolling. */
function withHeroCommunity(body, route, lang) {
  if (!(route[lang] && route[lang].pro)) return body;
  const first = body.indexOf('<section');
  const end = first < 0 ? -1 : body.indexOf('</section>', first);
  if (end < 0) return body;
  const hero = body.slice(first, end);
  const m = hero.match(/<(p|span) class="(?:mk-eyebrow|hero-eyebrow|es-eyebrow)[^"]*"[^>]*>/);
  if (!m) return body;
  const label = lang === 'ar' ? 'إستاڤو · الجيل الجديد من البروكرز المحترفين في مصر' : 'Estavo · The new generation of professional brokers in Egypt';
  const chip = `<span class="es-hero-community"><span class="es-hero-community__chip">${esc(label)}</span></span>`;
  const at = first + m.index;
  return body.slice(0, at) + chip + body.slice(at);
}

function buildPage(route, lang) {
  const isAr = lang === 'ar';
  const meta = route[lang];
  const bodyFile = path.join(__dirname, 'pages', `${route.key}.${lang}.html`);
  if (!fs.existsSync(bodyFile)) return null;

  const canonicalPath = route.canonical_to || route.path;
  const canonical = isAr ? `${SITE}${canonicalPath}` : `${SITE}${canonicalPath}en.html`;
  const altUrl = isAr ? `${SITE}${canonicalPath}en.html` : `${SITE}${canonicalPath}`;

  const scripts = routeScripts(route.key);
  const websiteDestination = route.key === 'enterprise'
    ? routes.cta.website_company
    : route.key === 'websites'
      ? routes.cta.website_individual
      : routes.cta.website;
  const body = fs.readFileSync(bodyFile, 'utf8').replaceAll(routes.cta.website, websiteDestination);
  const doc = head({
    key: route.key,
    lang,
    dir: isAr ? 'rtl' : 'ltr',
    title: meta.title,
    description: meta.description || meta.blurb || meta.title,
    canonical,
    altUrl,
    ogImage: isAr ? 'og-ar-v3.jpg' : 'og-en-v3.jpg',
    ogLocale: isAr ? 'ar_EG' : 'en_US',
    altLocale: isAr ? 'en_US' : 'ar_EG',
    noindex: Boolean(route.canonical_to || route.noindex),
  })
    + header(route, lang)
    + '\n    <main id="main">\n'
    + decorateLandingBody(withHeroCommunity(withProStrip(body, route, lang), route, lang), route, lang)
    + '\n    </main>\n'
    + partial(`footer.${lang}.html`)
    + partial(`try.${SITE_ROUTES.has(route.key) ? 'site' : 'market'}.${lang}.html`)
        .replace(/https:\/\/estavo-brokers\.com\/website\/"/g, `https://estavo-brokers.com/website/${TRY_AUDIENCE[route.key] ? `?audience=${TRY_AUDIENCE[route.key]}` : ''}"`)
    + `
    <script src="${versioned('/assets/js/referral.js')}" defer></script>
${scripts ? `${scripts}\n` : ''}    <script src="${versioned('/assets/js/v3/estavo-v3.js')}" defer></script>
</body>

</html>
`;

  const outDir = path.join(OUTPUT, route.path.replace(/^\//, ''));
  const outFile = path.join(outDir, isAr ? 'index.html' : 'en.html');
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(outFile, withDaily(relativizeForServicePage(doc), route.key, lang));
  return path.relative(OUTPUT, outFile);
}

/* The homepage is hand-authored, so its local CSS/JS links are restamped
   here with the same content hash the service pages use. A hand-written
   hash would keep serving a stale file from the immutable cache. Links
   with a non-hex tag (e.g. a dated loader) are left alone. */
function stampHome(html) {
  return html.replace(/(href|src)="(assets\/[^"?]+\.(?:css|js))\?v=[0-9a-f]{10}"/g,
    (m, attr, rel) => `${attr}="${versioned('/' + rel).slice(1)}"`);
}

function main() {
  const written = [];
  for (const [file, lang] of [['index.html', 'ar'], ['en.html', 'en']]) {
    const source = path.join(__dirname, 'home', file);
    if (fs.existsSync(source)) {
      fs.writeFileSync(path.join(OUTPUT, file), withDaily(stampHome(fs.readFileSync(source, 'utf8')), 'home', lang));
      written.push(file);
    }
  }
  for (const route of routes.routes) {
    if (route.key === 'home') continue;
    for (const lang of ['ar', 'en']) {
      const out = buildPage(route, lang);
      if (out) written.push(out);
    }
  }
  written.forEach((w) => console.log(`  ${w}`));
  console.log(`\n${written.length} page(s) written.`);
}

main();
