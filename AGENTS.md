# Estavo Brokers Landing Page — Brand, Content and Experience Handbook

This is the durable context document for any agent working in this directory. It explains what Estavo is, what this website is trying to accomplish, the decisions already made, why they were made, and how to extend the work without weakening the product story.

Read this file before changing public copy, information architecture, layouts, illustrations, motion, routes, or generated pages. For the detailed illustration specification, also read `DESIGN-GUIDELINES.md`.

Last consolidated from the working site: **19 September 2026**; homepage sections updated **6 October 2026**.

### Brand refactor — 5 December 2026 (owner direction, supersedes conflicting notes below)

The commercial model and public vocabulary changed. Where any section below disagrees, this section wins.

- **Model.** Free for every broker: the market (developer projects, prices, payment plans, news, the broker assistant, PDF offers), a website under the broker's own name, unlimited resale units on it, and client activity on the links they send. Paid upgrades only: (1) unit enhancement for resale units (photo enhancement, virtual furnishing/finishing, a tour inside the unit); (2) the primary market of chosen cities kept updated on the broker's or company's own website, instead of a data team. This reverses the 9 November instruction to remove free-website claims: say «موقعك ببلاش» / "your free website".
- **No prices on any public page.** No EGP amounts, top-up packs, allowances or package mechanics in copy, metadata, popups or JSON-LD. Internal pricing notes in §4 stay internal.
- **Broker network removed from public copy.** `/listings/` is out of routes, navigation, footer and sitemap and 301s to `/websites/` (`.htaccess`, `ops/nginx/knowledge.conf`). Do not mention distribution to other brokers, shared commission or the network until the owner brings it back.
- **Plain Arabic product names.** السوق (was Estavo Market) · مساعد البروكر (was Brokers AI) · موقعك / موقعك ووحداتك (was Estavo Sites) · مساعد موقعك (was Client AI) · نشاط عملاءك (was فهم العميل / العملاء والتسويق). English: the market, the broker assistant, your website, the website assistant, client activity. Keep "Estavo Daily" and the game names.
- **Positioning.** Estavo is for the serious, professional broker: «مجتمع البروكرز المحترفين في مصر». Homepage H1: «اشتغل زي البروكرز المحترفين» / "Work like a professional broker". The four things, in order: the market; your website and your resale units; your clients' activity; unit enhancement. No slogans beyond these plain statements.
- **Why send from your own website** (the core website argument): your own link instead of the screenshots every broker forwards; you see what each client opened, how often they returned and whether they checked the payment plan (WhatsApp only says "seen"); a listing-site link shows the client other brokers' units, yours shows only yours.
- **Navigation.** السوق (dropdown: المشاريع وخطط الدفع، أخبار السوق، المطورين، مساعد البروكر) · موقعك ووحداتك · نشاط عملاءك · للشركات. Jobs and games live in the drawer's «المجتمع» group and the footer.
- **Unit-enhancement page** is planned but not built: it needs real Estavo before/after results from the pilot, used with the broker's permission. Every edited image carries a "virtually staged" label; the original stays available; never hide defects or change size, view or layout.
- **Still to decide by the owner:** whether the website assistant and the Meta connection are free or paid (copy currently avoids stating a price or package for either), and the esBrokers logo vs the Estavo name.

### Website copy — 9 November 2026

Owner direction: remove free-website claims from all public copy, metadata, popups and onboarding. Use neutral website-creation wording. This supersedes earlier instructions below to advertise free Sites creation or preview; it does not change pricing logic, city grants or the separate free Market offer.

### Daily content editions — 4 November 2026

**Regression recovery:** The owner rejected the added “Estavo selections” sections and generic card replacements. Daily injection was re-enabled on 7 Nov 2026 as text-only bindings inside the approved home cards (see docs/daily-content.md). Do not reintroduce shelves, date chips, empty states, or global replacements of `.pd-win`, `.pd-phone`, `.pd-doc`, and destination artwork. Future daily bindings must preserve each original composition and aspect ratio, and pass visual review at desktop/mobile sizes.

Read [daily content](docs/daily-content.md) before changing live examples, caching, publication or data access. Home authoring now lives in `tools/home/index.html` and `tools/home/en.html`; service authoring remains in `tools/pages/`. `npm run build` renders all 32 pages preserving the approved source artwork. Never edit the generated daily cards in output HTML.

- The public API is a bounded, prebuilt publication, not a catalogue/search proxy. Its inventory pool never automatically expands. Keep credentials, original media URLs, contacts, full articles and game answers out.
- Visitors load local HTML and hashed thumbnails; daily fetching belongs only to the build host. Preserve schema/byte limits, media hash checks, atomic releases, Cairo dates and last-good expiry.
- Keep calculated plans and simulated customer/AI actions clearly illustrative. Never attach real selected project names to fictional payments, contacts or results.
- Production activation, installed timers and public availability must be verified separately. The implementation and local preview do not imply deployment.

### Content refresh — 4 November 2026

The current marketing surface is 32 pages: two homepages and 15 bilingual service routes in `tools/routes.json`. The November community layout and product-plus-3D direction remain in place. The homepage now leads with market data and broker tools for preparing a client reply; the destination section still introduces news, jobs, games, developers and Sites.

- Write Egyptian broker copy without Arabic diacritics. Prefer خطط الدفع and ريكويست العميل, while preserving source quotations and real product identifiers.
- Keep Market's free offer explicit. Sites creation/preview is free; selected city data, website AI and marketing features depend on the plan. The entire Estavo catalogue is not included on every website.
- Describe Meta events as observed actions, not inferred intent. Keep integration enquiries separate from free Market access.
- Signup requires phone verification; do not promise completion in one minute. The five-minute Sites proposition describes the preview/setup experience, not unconditional activation of all services.
- Edit service templates and route metadata, then rebuild. Keep visible FAQs and their JSON-LD aligned, including the homepage's FAQ inside `@graph`.
- Header copy is substituted by `tools/build-pages.js`. Preserve desktop/mobile label spans and keep the builder's source-label strings aligned with the shared header partials. `tests/content-contract.test.js` checks the generated product labels and service FAQs.

This refresh covers current marketing routes and their shared navigation/footer/popups. Historical snapshots, legal policies, referral infrastructure and the website onboarding application retain their separate responsibilities.

---

## 1. The short version

> **Repositioned 3 November 2026 (owner direction): Estavo is the AI-powered professional home for real-estate brokers in Egypt.**
> Everything a professional broker needs in one place — maintained inventory and developers, market news and launches, payment-plan maths, real-estate jobs, three broker games («الجاسوس», «تغيير وش», «اسرق البيعة»), selling tips and Brokers AI — plus Estavo Sites (the broker's personal brand and marketing) and a separate B2B data-integration offer.
> Arabic master line: «كل اللي محتاجه كبروكر. في مكان واحد، بالذكاء الاصطناعي.» · English: "Everything you need as a broker. In one place, with AI."
> The maintained primary-market data is why brokers trust Estavo; news, jobs, the games and the AI are why they come back daily; websites and business tools are how that turns into revenue. "Community" means a shared professional destination with daily useful content and activities — never promise a social feed, messaging, posts or member profiles. See §5.5 for the community pages and the product-truth table. The two-product model below still describes the commercial products underneath.

Estavo has **two main products**:

1. **Estavo Market** — the free broker-facing market product. It brings market data, Estavo's collection/update process, search, comparison, Brokers AI and branded PDF offers into one working experience.
2. **Estavo Sites** — the branded website product. Its commercial family covers websites for freelance brokers, websites for brokerage companies, AI for website visitors, Meta integration and distribution of the customer's properties to the Estavo Brokers network.

Custom Data + AI integration can support an existing platform, but it is a separately scoped enterprise service—not a third main product.

The master English proposition is:

> **Egypt’s real-estate market. Under your brand.**

The master Arabic proposition is:

> **السوق العقاري كله تحت اسمك.**

The strategic idea is not a flat catalogue of unrelated services. The maintained data is the foundation; Market lets brokers work with it, and Sites lets them present and activate it under their own name.

The visual equivalent is a product-data core connected to recognizable working surfaces. The product itself is the hero; stock property imagery and vague technology decoration are not.

---

## 2. What the brand must mean

### 2.1 Brand role

Estavo is the quiet infrastructure and practical working layer behind a broker’s business. It organizes changing project and unit information, then makes that information useful without asking the broker to surrender their identity to another consumer marketplace.

The brand should feel:

- informed, because the product understands the structure of property data;
- useful, because every section begins with a real broker or buyer task;
- calm, because property decisions already contain enough noise and pressure;
- honest, because data freshness, availability, prices, AI limits and commercial scope have boundaries;
- broker-enabling, because the broker’s name and relationship with the buyer remain visible;
- contemporary, because the system connects data, AI, websites and platforms without resorting to generic “future of real estate” language.

### 2.2 Brand promise

**Estavo maintains the property information; the customer chooses how to work with it.**

That promise has three layers:

1. **One maintained foundation:** developer, project, unit, price and payment-plan information for the cities in scope.
2. **Two clear products:** work with the market in Estavo Market, or present it under the customer's name with Estavo Sites.
3. **The customer remains in control:** their cities, their selected properties, their brand, their contact relationship, and a service scope agreed before sale.

### 2.3 Positioning boundaries

Estavo is:

- a maintained property-data and services business;
- a broker-facing property marketplace for search and comparison;
- a branded presentation layer for brokers and brokerages;
- property-aware AI tied to available information;
- an integration partner for existing platforms;
- a source of buyer context based on explicit statements and observed actions.

Estavo is not presented as:

- a generic property portal competing for the buyer relationship;
- a CRM replacement;
- a lead-scoring or buyer-intent oracle;
- a guaranteed source of live availability, returns or sales outcomes;
- an autonomous AI sales agent that replaces a team;
- a template-site agency whose primary product is web design;
- a repository of unverified listings, invented inventory or decorative dashboards.

### 2.4 Why “under your name” matters

Many brokers can have access to the same project. The commercial difference is often who owns the presentation and relationship. “Under your name” answers that tension: buyers see the broker’s or company’s identity, selected work and contact details. Estavo enables the experience without making Estavo the consumer-facing star.

Do not turn this into a white-label claim broader than the implemented service. Explain exactly where the broker’s identity appears: the website and buyer-facing AI experience, selected property presentation, and contact information.

---

## 3. Audiences and jobs to be done

### Independent broker

Needs to find relevant options quickly, compare the details that matter, send a credible link, and look established without manually building a data operation.

Primary routes: Estavo Market or the Estavo Sites page for freelance brokers.

### Brokerage company

Needs a shared, maintained information base; consistent presentation under the company name; useful tools for team members and buyers; and a defined commercial scope across cities and services.

Primary routes: the Estavo Sites page for brokerage companies, then its Client AI, Meta and property-distribution pages.

### Existing website or platform owner

Already has a customer experience and does not want to replace it. Needs selected data, AI, or both, with the field groups, cities, update method and integration method defined before implementation.

Primary routes: integrations, enterprise, data, AI.

### Buyer, as an indirect audience

The buyer needs to understand properties, ask questions and compare choices. This site does not primarily sell Estavo to the buyer; it sells the broker a better way to serve the buyer.

### Core jobs

- “Help me find options that match a real client request.”
- “Help me compare the details that will decide the choice.”
- “Keep project information current without my team repeatedly collecting it.”
- “Let me present my work professionally under my name.”
- “Let a buyer ask questions about the properties I present.”
- “Give my team context before they call, without pretending to know buyer intent.”
- “Put useful data or AI into the platform I already operate.”

Every new section or feature should connect to at least one of these jobs.

---

## 4. Product model and approved vocabulary

### The data foundation

The approved hierarchy is **cities and areas → developers → projects → units**, with relevant prices, payment plans and project information. Use these concrete customer-facing terms.

Avoid internal abstractions such as “coverage,” “property record,” “data core,” “sample developer,” or “recorded activity” in public copy. Those phrases may be useful in code or this handbook, but they expose the implementation instead of explaining the customer value.

### Product and service names

| Concept | English | Arabic guidance |
|---|---|---|
| Brand | Estavo | إستاڤو in Arabic prose; keep official Latin marks where designed |
| Broker-facing product | Estavo Market | Keep as `<bdi>Estavo Market</bdi>` |
| Branded-site product | Estavo Sites | Keep as `<bdi>Estavo Sites</bdi>` where the product name is needed |
| Data | Market data / property data | بيانات السوق / بيانات العقارات |
| Website | Branded website / your website under your name | موقع باسمك / موقع يحمل اسمك |
| Broker AI capability | Brokers AI inside Estavo Market | `<bdi>Brokers AI</bdi>`; keep it with the Market story |
| Buyer AI capability | Client AI inside Estavo Sites | مساعد الـ `<bdi>AI</bdi>` لعملاء موقعك |
| Integration | Integrations / connect your platform | الربط بمنصتك |
| Broker inventory | Your own listings | عقاراتك الخاصة / وحداتك بحسب context |
| Buyer context | Buyers & marketing | العملاء والتسويق / إشارات العميل بحسب context |
| Editorial material | Market insights | أخبار وتحليلات السوق |

“The market” means the broad Egyptian property market. **Estavo Market** is the product name. Do not use the two interchangeably.

### Current commercial truths reflected by the site

- Estavo Market is **completely free** (owner instruction, 29 October 2026): search, comparison, Brokers AI and branded PDF offers. Say «مجاني بالكامل» / "completely free" or «مجاني دلوقتي» / "free for now"; never "free forever", and never reintroduce Credits wording for Market until a new approved commercial source says so. (Website AI and city data on Estavo Sites still follow the Sites packages.)
- Estavo takes no cut of the broker's commission on clients they work through Estavo Market (owner statement, 29 Oct 2026). Say «من غير نسبة من عمولتك» / "no cut of your commission"; never the unbounded "keep 100% of your commission" form (qa.js forbids it because the broker-network product involves commission sharing between brokers).
- Website creation is free.
- Market data collection and updates for brokers belong to the Estavo Market story, not a separate data product.
- Estavo Sites may have optional paid data, domain, AI, entry or integration services; exact terms require a current approved commercial source.
- AI pricing depends on the type and amount of use.
- Integration cost and timing depend on the agreed platform, data and service scope.
- A customer does not need a new website to use Market or to discuss an integration.
- Estavo Sites visitors and enquiries submitted through a website are unlimited. A separate monthly allowance applies only to customer records that the website team deliberately creates and tracks in Estavo.
- New October 2026 packages scale both allowances by paid cities: Individual includes 50 Client Tracking Links and 100 Website AI messages per selected paid city monthly; Company includes 50 links and 100 AI messages × team members × paid cities monthly. Allowances are pooled, monthly resets apply to every billing term, and volume discounts reduce price rather than allowances. Existing active subscriptions remain on their recorded snapshots until deliberately changed.
- Website creation produces a free **preview** populated from the cities chosen in the wizard. Activation still grants the legacy launch scope used before a paid package (`WebsiteSelfActivationService::grantLiveScope`). Subscribing a Company on the October 2026 package replaces that scope with paid selected cities; it does not retain a free company city. Never promise every preview city's inventory on the live free site.
- A new, unassigned website starts with zero cities and zero tracked-lead allowance. Estavo can apply a launch grant of one free city and a free monthly allowance; the standard grant is five tracked leads per month.
- Approved monthly Individual top-ups are +25 / EGP 150, +50 / EGP 250, +100 / EGP 400 and +250 / EGP 800. New Company top-ups are +75 / EGP 450, +150 / EGP 750, +300 / EGP 1,200 and +750 / EGP 2,400. New Company packages have no free city; every selected city is paid. A customer does not need to buy another city to add a link pack.

Do not add exact prices, limits, timeframes or inclusions unless a current approved commercial source is supplied. “Ready in around five minutes” is an existing website-onboarding proposition; preserve its explanation and do not silently generalize it to integration or data setup.

---

## 5. The content strategy

### 5.1 Communication order

The site deliberately moves through this logic:

1. **Name the outcome:** the market, usable under the customer’s brand.
2. **Establish the foundation:** organized project and unit information.
3. **Acknowledge the operational problem:** the market changes and someone must maintain it.
4. **Present two products:** free Estavo Market for the broker, or Estavo Sites under the customer's name.
5. **Show Sites capabilities as one product family:** freelancer/company website, Client AI, Meta and property distribution.
6. **Route by customer type:** Market user, freelance Site owner, brokerage company, or existing platform.
7. **Explain commercial scope:** free Market access, free Site creation and approved optional/usage-based services.
8. **Resolve objections:** FAQs describe limits, not just benefits.
9. **Close with a concrete next step:** open Market, create a website, or discuss enterprise/integration needs.

This sequence exists to prevent feature soup. It first creates one mental model, then lets each service inherit meaning from it.

### 5.2 Homepage story

The current bilingual homepages are `index.html` and `en.html`. The 6 October consistency pass set the section leads to the reviewer-approved copy (hero: «إستاڤو بيجمع داتا السوق والعقارات واهتمام عملاءك، ويحللهم بالـAI…»); change them only with the same review. They are hand-maintained published files, not emitted by `tools/build-pages.js`.

**4 November 2026:** the hero's tabbed «إيه اللي محتاجه النهارده؟» window was replaced by a real-product composition (Market dashboard, AI chat phone, PDF offer + soft 3D objects, §9.0), and the market map, request board, browser preview and integrations flow by product compositions; destination tiles use 3D objects; `tests/homepage.test.js` asserts the new structure. The detailed notes below describe the October layouts and are history where they conflict.

Since **3 October 2026** the homepage positions Estavo as a real-estate data intelligence system: **السوق + العقار + العميل, connected by Estavo**. Headline: «معاك حد مذاكر السوق. وفاهم عميلك.» / "The market, studied. Your client, understood."

Since **4 October 2026** it is a **compact, visual-first parent page**; the **5 October balance pass** restored the explanation the one-sentence rule had cut. Each feature section has one short heading, **one compact paragraph (normally two short sentences) that says why the capability matters**, one explanatory graphic, a few meaningful labels or one disclosure, and one action with any price/usage boundary beside it. One complete explanation stays visible without opening anything; disclosures hold full comparisons or secondary demonstrations, never the main promise or offer conditions. There is **no word-count or percentage target**: counts and heights are diagnostics only (5 Oct, 390×844, closed disclosures: ~632 AR / ~805 EN painted words in `<main>`). Do not grow it with slogans, rhetorical questions, recaps or stacked lists, and do not cut the sentence that explains a feature to hit a number. A broker should be able to answer, without opening anything: what Estavo maintains, what its AI does with a request, whether clients can talk to the assistant, what a site under their name provides, how client interest is understood, how that informs advertising, and what is free.

It has exactly nine visible sections (`home-hero`, `home-market`, `home-request`, `home-website`, `home-client`, `home-growth`, `home-start-free`, `home-faq`, `home-closing`), enforced by `tests/homepage.test.js` and `tools/qa.js`:

- **Button hierarchy:**
  - Hero and closing carry both free doors: «اكتشف السوق مجانًا» (Market, primary), then «اعمل موقعك مجانًا» (website, secondary).
  - Each feature section has one action. The website section has exactly one creation button. Its timing line («في حوالي 5 دقايق» / "about 5 minutes", the approved onboarding claim) and the free/paid note sit beside it as text, not as a second button.
  - Start-free has two equal free cards, one paid-scope line and compact text links (pricing, company, platform, resale) to their own destinations.
  - The mobile sticky bar carries Market only. It hides while any other Market CTA or the footer is on screen, and while the drawer, the support chat or the keyboard is in use.
- **Free/paid boundary (every place it is stated):** Estavo Market is completely free, including Brokers AI and PDF offers (since 29 Oct 2026), and the basic website is free; city data on the website and website AI depend on the plan or credits. Never say "free website" in a way that implies free data, all cities or unlimited AI.
- **Proof strip (hero):**
  - Figures come only from `tools/data/home-proof.json`: the measured production count (`verified`), its source and date, and the published floor (`display`, shown with "+"). `display` may never exceed `verified`; `tools/qa.js` and the tests enforce both.
  - Units are labelled «نموذج وحدة» / "unit types": the count is active **unit models** (types with price ranges), not individual or available units. Never relabel it «وحدة» / "units" without a count of individual units.
  - Shown on a 2×2 grid on phones, with the snapshot date. The final number is in the HTML and is **never animated** (a count-up paints unverified intermediate values). `data-value` on each item is the figure `tools/qa.js` checks.
  - Refreshing requires a new production count. Run the queries in `HOMEPAGE-V2-GUIDE.md` §1.0 on the production API database (owner: product/engineering lead, with production access). Then update `verified`, `display` (round down) and `verified_at` together. A "+" is shown **only when `display` < `verified`** (110 areas is the exact count, so it shows "110"); `tools/qa.js` and the tests enforce it. Service pages read the units, brokers and projects floors from the same file through `tools/qa.js` (projects: 2,400+ since 6 Oct 2026, replacing the older approved 2,000).
- **Illustrative fixture — `tools/data/home-fixture.json`:**
  - This is the single source for the hero, Request, website preview and client visuals.
  - The request is New Cairo, 3 bedrooms, up to 8M, down payment up to 1.5M, priority lowest down payment, delivery flexible.
  - The units are أ 7.9M / 1.4M / 8 yrs / 2028 / 165 m², ب 8.0M / 1.2M / 7 yrs / 2027 / 158 m², and ج 8.3M / 1.5M / 6 yrs / ready / 180 m².
  - ب is selected because it has the **lowest down payment among the in-budget options**. ج is 300K over budget. Delivery is never the ranking reason.
  - The tests recompute the ranking and compare every surface to the file. Every surface carries «مثال توضيحي» / "Example".
  - Never add a purchase probability, an AI confidence score or instalment amounts derived without a real schedule.
- **Native disclosures:** only «قارن كل التفاصيل» / "Compare all details" (the full A/B/C table), «عندك وحدة؟ شوف مين ممكن تناسبه» / "Have a unit? See who it could suit" (reverse matching), and the FAQ. They are closed by default, work without JS, and their content ships in the HTML. Sections themselves are not accordions.
- **Egypt map:** the map is the graphic: `.es-home-board` has no card around it (just a small «Estavo Market» caption above the map frame).
  - **Geography source** is Natural Earth 1:50m (public domain), built by `tools/build-egypt-map.py` into `tools/data/egypt-map.json`: 22nd-parallel border, Halaib inside Egypt, never mirrored for RTL.
  - **Product coverage** is a separate decision: the nine Estavo Brokers main markets in `PINS` (`coverage_source`). A full-country outline is not a claim of coverage everywhere.
  - North Coast, Ain Sokhna and Red Sea pins sit at their true coordinates. The six Greater Cairo markets are marked by a ring and drawn in a Cairo inset (same paths via `<use>`), because at country scale they would overlap.
  - Never move a coordinate for spacing, and never put names on points.
  - The selected market (Sheikh Zayed) shows one example project card, joined to the selected inset pin by a mint rail (`.es-home-map__link`). The rail's geometry comes from `--sel-x`/`--sel-y` (selected-pin fractions of the frame, written by the map builder) and the board's `cqi`, so it survives resizing and enlarged text; on wide boards the card sits on the map's west side in both languages. The update («خطة السداد اتحدّثت») is labelled as an example and carries no live-looking date.
  - The lead explains what is maintained and the work it saves («بدل ما كل Request يرجعك لملف أسعار أو جروب»). There is no extra key list; the map and card carry the rest. Non-selected pins recede (lighter, 70% opacity) so the eye goes country → selected market → project/update.
- **Hero model (6 Oct graphics passes):** inputs first, converging into the Estavo core, then a mint rail to one result card («أنسب لأولويته», Project B, its reason). The three inputs keep their markup (`b` + one `small` line ≤4 words + a `.es-home-fw__data` line) but take **three different forms**: Market is an open, unboxed mark with a dotted-map icon; Property is a record card (blue top edge); Client is a navy speech bubble carrying the request and its priority. On phones (≤40rem) they keep name + one line; below 18rem (200% text) they stack as rows. Never repeat the A/B/C comparison in the hero.
- **Proof strip:** one continuous rail with a node per figure on wide screens; 2×2 with per-item rules on phones.
- **Request section — decision board:** one `.es-home-options` list for every layout (B first in the DOM). At ≥60rem it is a board: an `aria-hidden` `.es-home-criteria` header (Project · Price «حتى 8M» · Down payment «الأولوية · حتى 1.5M» · Plan · Handover · Area · Result) and A/B/C as aligned rows (visual order A, B, C via CSS `order`; `dt`s stay for screen readers). Price and down payment each carry an `aria-hidden` `.es-home-track`: a range, the client's limit as a tick (`--lim`) and the option as a dot (`--v`; price on 7.5–8.5M, down payment on 1.0–1.6M). Tracks run left→right in both languages, like the figures. Only C's price dot is `.is-over` (amber); only B's down-payment dot is `.is-best` (mint). B is the light row with «أنسب لأولويته» / "Best fit for their priority"; C has a dashed amber edge and a warm marker. There is no Estavo core/stem chain here. Below 60rem: criteria strip, B as the card (four facts in one row, 2×2 under 23rem), then A/C as short rows. The action links to the `/market/#ai-expert` explainer («شوف إزاي إستاڤو يحلل الطلب» / "See how Estavo analyses a request"); use a "Try" label only for a working analysis entry.
- **Website section:** the finished site is the visual hero (wider figure column via `.es-home-split--site`; the site shows the broker's own headline band, a large featured-property image with an area tag, and — on wide previews — the assistant beside the listing); the setup inputs (name, logo, cities) appear only in the caption. One browser preview modelled on the real Estavo Sites template (brand header with the broker's WhatsApp as the contact destination, a featured property with price/down payment/plan/handover, and the site's own assistant asking a clarifying question). Static, labelled once, no input, button or link. Never link an examples gallery from the homepage.
- **Client section:**
  - Three layers stay visually distinct: what happened (what the client said «قال» / "Said" as plain text, and what the site recorded «على موقعك» as an **interest constellation**) → what Estavo understood (text with a mint rule: «مهتم بمشروع ب، ومقارن بينه وبين أ») → what it suggests (a separate dashed-mint box: «اقتراح: ابعتله مقارنة الاستلام بين أ وب»). Never claim interest "increased", urgency or readiness.
  - "On your website" shows **where the behaviour lands**, as two property tiles (A, and B in mint focus) in the website-preview style. Each observed signal is a quiet chip pinned to what it concerns. The two about B ("returned twice", "requested details") sit above B, with one leader into it. The two about both ("compared A and B", "asked about handover") sit on a bracket joining A and B. The handover fact is marked (dashed) on both tiles because that is what was asked, so the suggestion visibly follows from the picture. No weights, counts or scores. Below a 22rem field the tiles stack and the bracket is dropped. The earlier constellation (hub, orbit, lines) was replaced on 6 Oct as visually weak; don't bring back free-floating node diagrams.
  - The reverse direction is stated in a visible line («من العميل للعقار، ومن العقار للعملاء المناسبين.») above the disclosure, which shows one unit against anonymous needs with concrete reasons (the immediate-handover need is only partly compatible with B's 2027 handover).
  - No names, pipeline, statuses, timelines or scores.
- **Growth section:**
  - **No dots or circles** (removed on 6 Oct at the user's request). «بيتكرر عند عملاءك» / "Repeating among your clients" shows three patterns as tag rows (`.es-home-cluster`): the recurring one (`--key`) is a raised row with a mint edge, labelled «اهتمام متكرر»; the other two are quiet. A mint line leads into the campaign card (`.es-home-campaign`): a property image with a tag, «معلومات لحملتك» (what to promote, what to lead with), and "use them in your campaigns on" + the **official Meta lockup**. Never present a pattern as an automatically created ad audience unless that workflow is verified end to end.
  - Meta is shown with its **official company lockup**, at the user's request (6 Oct 2026).
    - Source: the "Positive Primary" file from Meta's brand resource centre (meta.com/brand/resources/meta/company-brand, `Meta_Company-Lockup.zip`), only downscaled, never redrawn or recoloured. It lives at `assets/img/brand/meta-lockup-positive-{96,144}.png`.
    - Size: the file includes Meta's clear space (one symbol height each side), so it is shown 3rem tall, a 16px symbol (Meta's minimum is 12px).
    - **Approval:** Meta's page states that all use of the Meta logo requires approval through their Brand Review process (via a Meta counterpart). This is an open business/legal item for the owner. If approval is refused, swap the `<img>` back to the text "Meta".
    - Never use the Facebook/Instagram marks or unofficial redraws.
  - No audience sizes, connection statuses, objective/budget fields or performance claims.
- **Icons and rails:** one sprite (`assets/img/icons/estavo-home.svg`, 24px grid, 1.75px stroke, `currentColor`) and one rail system (`.es-home-rail--v`, `.is-resolved` = mint).
- **ROI** is prepared in a `<template data-feature-state="unavailable">` with input categories only. When the real calculator ships, it becomes a compact beat inside `#home-request` (never a tenth section), with its assumptions and data limits visible. Never publish the formula, weights or model logic, or sample ROI numbers the feature did not calculate.
- **Testimonials** are not part of the homepage plan; there is no dormant section.
- **Mascot:** the closing uses the approved guide character's waving pose (`assets/img/mascot/estavo-guide-waving-200.webp`, from the product app's `estavo_guide_waving_right_transparent` asset). No other slot is reserved, so a missing pose never leaves a blank area.
- **Mint** (`--es-art-mint`) on the homepage means "Estavo understood something": resolved results, the selected unit, the best-fit relationship. It is never used on CTAs, badges or small text on light surfaces.
- **Typography:** Cairo at the three loaded weights (400/500/600 — never declare 700, which renders as synthetic bold). Body 16–18px, useful diagram text 14–16px, key values ≥16px; only example/date/legal captions go to 13px. Sections take their natural height (no `100vh` sections, no clipping or line-clamp, no scaling of complete graphics).
- **Header at enlarged text:** below 20rem of viewport in text terms (e.g. 390px at 200% text) the homepage header hides its Market button so the menu button stays on screen; Market remains in the drawer and the sticky bar. It never applies at default text size.
- **Asset versions:** `home.css` / `home.js` carry content hashes (`?v=<sha256[:10]>`), stamped by the splice step like the service pages.
- **Graphic families (6 Oct refactor):** each section has its own grammar, so no two neighbours share one: hero = convergence around the Estavo core; Market = geography; Request = decision board; Website = the real product UI; Client = constellation; Growth = clusters on the open page; Start free = two editorial panels (a large «مجاني» over the name, one faint motif each: a dotted map, a browser outline; no rails). No section has more than two large bordered boxes except the Request comparison. Rails mean a real relationship (input → result, signal → topic, pattern → insight), never decoration.
- **Motion verbs:** hero converge (CSS-only on load), Market locate (documents → board → pin → card), Request evaluate (criteria → rows → dots placed against the limits → B glows), Website populate (fade), Client accumulate (points one by one → lines → hub → reading → suggestion), Growth cluster (dots gather). Closing settles.
- **Motion:** three signature sequences (hero, market, request). Everything else is at most a short fade, with no idle or autoplay animation. Below-fold figures are armed by `assets/js/home.js` only while off-screen. Without JS, or with reduced motion, every figure renders its final state.
- **Elevated pass (3 Nov 2026, owner chose "light, elevated"):** same markup, copy and graphics; a scale/depth/motion layer at the end of `assets/css/home.css` plus `assets/js/home-motion.js`.
  - Larger type and an 80rem canvas; figures are enlarged part by part, never by scaling a whole graphic. One elevation scale (`--elev-1..3`), hairline borders.
  - Hero and navy bands carry a faint blueprint grid, grain and a soft blue light layer (`.es-home-aura`, added by `home-motion.js`, decorative and `aria-hidden`). Mint is still never decoration.
  - The light-surface accent (`--home-accent-ink`) is Estavo blue `#163e69`, not plum. The website preview keeps plum because it shows a sample broker's brand.
  - Motion added: the frosted header tucks away on scroll down. Below-fold section copy rises in once, and `h2`s reveal word by word (whole words only, `<bdi>` runs as one unit). Primary buttons are magnetic, and the website preview and free cards tilt; both effects are fine-pointer only. The H1, the CTAs and the proof numbers are never animated.
  - Lenis smooth scroll and GSAP ScrollTrigger parallax (aura layers and figures only, never copy) load only at ≥64rem with a fine pointer and no reduced motion. They are self-hosted, version-pinned files in `assets/vendor/` (see its README).
  - Without JS or with reduced motion, nothing is hidden. The FAQ `summary` is block layout with a positioned chevron, because the flex row collapsed the spaces around `<bdi>AI</bdi>`.
  - No pinned/100vh sections: natural-height sections remain the rule.
  - **Graphics refactor (3 Nov 2026, same day):** the flat CSS/SVG skylines in the website listing, the two client tiles and the campaign card are replaced by the licensed example photos in `assets/img/home/` (`project-a/b/c.webp`, licences in its `provenance.json`; copied from `tools/data/market-photos/`). A is the dark apartment block and B the white resort building; the campaign uses B. The hero result card gains a Project B thumbnail (`.es-home-intel__thumb`). Each of these surfaces still carries its single «مثال توضيحي» / "Example" label.
    - Market: the sources are paper sheets. The map's sea rect is transparent so a survey dot-grid shows on the sea only, and the selected pin has a halo; it uses physical `left`, because the map is always LTR.
    - Request: glass rows on navy, with the best row lit and slightly raised (≥60rem).
    - Client: glass signal chips. The non-focus tile photo is desaturated.
    - The signal colour stays the owner's neutral `#a8b8cc` (the Oct 6 decision); the light-surface accent is `#163e69`.
  - **Signature graphics (3 Nov 2026, same day):**
    - **Hero:** the model sits in a frosted «Estavo Market» window. The `.es-home-intel__bar` is decorative, `aria-hidden` and absolutely positioned, so it stays outside the grid rows. The result card has a Project B photo banner, with two faint cards stacked behind it via box-shadows, to show that several options were weighed. The A/B/C comparison itself still lives only in Request.
    - **Client:** one glass panel read top to bottom along a single rail, with one node per reading: what happened (quiet) → what Estavo understood (filled, signal colour) → the suggestion (ring). The pinned signals, the bracket and the two tiles are unchanged.
    - **Growth:** at ≥68rem the patterns and the campaign sit side by side. The recurring row stretches and runs into an ad-style campaign card (image on top, Meta lockup at the foot). Narrower screens keep the stacked layout.
- **Analytics:** CTAs keep their existing `data-track` events, and `data-home-event` adds a diagnostic `home_*` name on the same deliberate click (one each; tested). Mark only the legacy events as GA4 key events so a click is never counted twice. `data-home-view` sends passive section views, which are never conversions. Disclosures and the FAQ send nothing.

### Remaining homepage art backlog

Only custom mascot poses remain; every other homepage graphic is implemented in code:

1. Hero — studying pose (faces inward; mirrored/re-rendered for English).
2. Website — presenting / step-back pose, outside the browser frame.

The layout slots are already styled in `home.css` (`.es-home-mascot`), but there is no markup until the art exists, so nothing is reserved and there is no stand-in. When the art lands, add the markup and update the "Mascot slots stay empty" assertion in `tests/homepage.test.js`.

- **Hero (studying):**
  - Files: `assets/img/mascot/estavo-guide-studying-320.webp` / `-640.webp` (transparent; full figure on a 152×240 CSS-px canvas, so export 304×480 @2x; feet on the bottom edge; facing right).
  - Phone bust: `estavo-guide-studying-bust-104.webp` / `-208.webp` (88×104 CSS px; export 176×208).
  - Placement: shown 15rem tall at the figure's outer edge, sharing the core → result rows; the result card moves to the inner side. On phones the bust is 6.5rem, beside the core.
  - English mirrors it via `.es-home-mascot--mirror`, unless `-en` files are supplied.
  - Markup, as the last child of `figure.es-home-intel`: `<div class="es-home-mascot es-home-mascot--mirror" aria-hidden="true"><picture><source media="(max-width: 40rem)" srcset="assets/img/mascot/estavo-guide-studying-bust-104.webp 1x, assets/img/mascot/estavo-guide-studying-bust-208.webp 2x"><img src="assets/img/mascot/estavo-guide-studying-320.webp" srcset="assets/img/mascot/estavo-guide-studying-640.webp 2x" alt="" decoding="async"></picture></div>`.
- **Website (presenting / stepping back):**
  - Files: `assets/img/mascot/estavo-guide-presenting-352.webp` / `-704.webp` (176×288 CSS px; export 352×576 @2x; open hand toward the left edge of the canvas, i.e. toward the browser in Arabic; facing right).
  - Placement: shown 18rem tall, behind and outside the frame's outer edge (`inset-inline-end: -6.5rem`), never inside the broker's site. Hidden below 60rem.
  - Markup, as the last child of `figure.es-home-build`: `<div class="es-home-mascot es-home-mascot--mirror" aria-hidden="true"><img src="assets/img/mascot/estavo-guide-presenting-352.webp" srcset="assets/img/mascot/estavo-guide-presenting-704.webp 2x" alt="" decoding="async"></div>`.
- Both slots were checked with the waving pose as a stand-in at 1440/390, in Arabic and English, with no overlap.

Homepage-only styles and behaviour live in `assets/css/home.css` (unlayered, `.es-home-*` scope) and `assets/js/home.js`. Their `?v=` query is a content hash; refresh it on change. The homepage `<main>` is edited as a fragment and installed with the splice step that also regenerates the FAQ JSON-LD from the visible FAQ. If you edit `index.html`/`en.html` directly, keep the JSON-LD FAQ identical to the visible questions and answers.

Price-history, inflation, purchase-cost and real-return analysis belong on the detailed Market page, not the homepage.

English and Arabic do not need literal sentence-by-sentence translation, but they must preserve the same product truth, information hierarchy, promise strength and CTA destination.

### 5.2.1 Market page (/market/) — rebuilt 29 October 2026

`tools/pages/market.{ar,en}.html` → `market/`, styled only by `assets/css/market.css` (scoped `.mk-*`, no `commercial.css`) and driven by `assets/js/market-landing.js`. It is a single-conversion page for real-estate professionals.

- **Nine sections** (the qa.js budget): hero workspace · market depth (`#data`) · 3-step workflow (`#how-it-works`, tabs) · priority comparison (`#compare`) · Brokers AI (`#ai-expert`, linked from the homepage) · branded PDF · data source · FAQ (+ matching FAQPage JSON-LD) · closing.
- **Colour:** Estavo navy for ink and the two dark bands, Estavo blue `#163e69` for actions and highlights, pale-blue tints. The owner briefly asked for the dark purple, then asked for Estavo blue instead (29 Oct); do not switch to plum.
- **Header:** `build-pages.js` gives this route an in-page nav (how it works, compare, Brokers AI, market data, FAQ) and the `es-route-market` body class; other products stay in the drawer and footer.
- **Example data** is the homepage fixture (`tools/data/home-fixture.json`): B best on lowest down payment, A longest plan, C ready but 300K over budget and always labelled an alternative. The priority switch re-ranks the board; without JS the default priority, all three steps and the whole chat stay visible.
- **Figures:** hero/depth/close use the `home-proof.json` floors (2,400+ projects, 26,000+ unit types, 700 developers, 110 areas in 16 cities, 6,600+ registered brokers). The PDF band cites 1,700+ PDF offers (1,729 measured on 2026-10-03, `HOMEPAGE-V2-GUIDE.md` §1.0); refresh both with the next production count.
- **Mixed-direction trap:** never make an element holding text + `<bdi>` a flex/grid container; the spaces around the Latin run collapse. Icons beside such text are positioned instead.
- **Illustrations are vector files, not HTML mock-ups** (29 Oct 2026): `tools/build-market-art.py` draws every product scene as a standalone SVG in `assets/img/market/` (hero animated + `-still`, record, step-ask/find/send, chat, pdf, change; `-mobile` compositions for phones; Arabic and English). They mirror the real Estavo Brokers app (ProjectCard, project page price card + payment plan, chatbot window and result cards, the PDF "Unit Details" page) with embedded property photos (`tools/data/market-photos/`, sources and licences in its `provenance.json`: Unsplash License photos, an Estavo app asset, and the app's AI-generated fictional demo agent «Omar»). Layouts are logical and mirrored for Arabic; text is measured with HarfBuzz (`pip install fonttools brotli uharfbuzz`); Plex Arabic subsets are embedded. Change copy in the script's `C` dict and re-run it, never hand-edit the SVGs. The comparison board stays live HTML because the priority switch re-ranks it.
- **Motion (29 Oct 2026, owner asked for "animated and futuristic"):** every illustration has an animated SVG and a `-still` twin. The HTML references the stills (no-JS, reduced motion, print); `market-landing.js` blanks each `picture[data-mk-anim]` with a same-ratio placeholder and swaps in the animated file when it scrolls into view, so scenes assemble in front of the visitor (the hero uses `<picture>` sources directly). The in-SVG motion library (rise, pop, light sweep over photos, pulse halos on the best result, flowing AI→card link, typing reveal, caret, grid data pulses, scan beams, typing dots) uses only transform/opacity, an electric accent `#4f9cf0` reserved for glows/flows, and is disabled by `prefers-reduced-motion`. Page level: hero aurora, moving grid + orb in the navy bands, button shine, stat line sweep, FLIP glide when comparison rows reorder.
- **Copy (29 Oct 2026 review):** Egyptian professional broker language (أسعار، مقدم، تقسيط، استلام — say «أسعار», never «برايس ليست», owner 4 Nov 2026), no "السوق كله / كل مشروع" promises, "لأكتر من 700 مطور" (data, not partnerships), unit types are not available units, "مجاني بالكامل حاليًا" + "من غير اشتراك مدفوع" everywhere. Every Market button says «تصفح السوق مجانًا» / "Open Estavo Market free"; feature-specific labels (جرّب Brokers AI، جهّز أول عرض) only once the link deep-opens that feature.
- **Subtitles ≤ about two lines** (owner rule, 29 Oct 2026): every `.mk-lead`, `.mk-hero__lead` and `.mk-close__sub` stays ≤140 Arabic / ≤170 English characters; `tools/qa.js` fails the build otherwise. Put detail in the illustration, list or FAQ. On phones the comparison shows one strip of price · down payment · installments · handover (area and tracks hidden) and the data steps form a 2×2 grid.
- **Try-it popup** (owner request, 29 Oct 2026): `[data-mk-pop]` in the page body, hidden without JS. `market-landing.js` opens it once per visit after ~45% scroll + 12s, or on desktop exit intent after 8s; never after a Market click, and not again for 3 days after it's closed (guarded localStorage/sessionStorage). Accessible dialog (focus on the CTA, Tab trap, Esc/backdrop close, focus restored), bottom sheet on phones, hides the sticky bar. Sends `market_popup_shown` / `market_popup_closed` to GA; its CTA is `market_opened` with position `popup`. The comparison section also carries a Market CTA (position `compare`).
- **Positioning (29 Oct 2026, owner direction):** Estavo Market is the broker's *daily market reference* first, tools and AI second. Hero «السوق بيتغيّر كل يوم. خليك دايمًا فاهمه.» with a dashboard illustration; section 2 «أخبار السوق» (Estavo Daily + new launches, `/estavo-daily`, `/launches` in the app). Only advertise what brokers can use today: daily news, launches, project/developer news, project data, monthly installment, the NPV "cash or installments" calculator, comparison, Brokers AI, PDF. Not advertised: location analysis (super-users only), ROI/rental-yield calculators and price-change alerts (not built). The 3-step workflow tabs are archived in a `<template>` to keep the 9-section budget.
- **Guide character:** only the app's "Project A / Project B" pose (`assets/img/mascot/estavo-guide-compare-*.webp`) beside the comparison heading, desktop only.

### 5.3 Route map and purpose

Metadata, navigation labels and route-level descriptions live in `tools/routes.json`. Service-page body copy lives in `tools/pages/{route}.{ar|en}.html`. Generated outputs live at `/{route}/index.html` and `/{route}/en.html`.

| Route | Visitor question | Page promise | Primary next step |
|---|---|---|---|
| `/data/` | What information exists and who keeps it current? | Supporting/legacy route; its product story is consolidated into Estavo Market. | Try Estavo Market free. |
| `/market/` | Can I work a live client request with organized market information? | Free broker market access, data/update process, search, comparison, Brokers AI and PDF offers. | Try Estavo Market free. |
| `/websites/` | Can I have a professional property website as a freelance broker? | An Estavo Site under the broker's own name. | Create a website at `/website/`. |
| `/ai/` | Can AI help visitors on my property website? | Client AI searches and compares only the inventory allowed on that Estavo Site. | Create a website at `/website/`. |
| `/integrations/` | Can this work inside what I already have? | Select data/AI, cities, field groups and update scope for an existing platform. | Discuss the integration. |
| `/marketing/` | What will I know before following up? | Supporting Sites capability: contact details, stated preferences and viewed content as separate evidence. | Create a website at `/website/`. |
| `/meta/` | Can my site's property events connect to my Meta account? | A transparent, customer-owned Meta connection for permitted Estavo Site events. | Create a website at `/website/`. |
| `/listings/` | Can other brokers help sell properties from my site? | Publish eligible properties on the Estavo Site and distribute them to the broker network with customer-controlled commission. | Create a website at `/website/`. |
| `/insights/` | How do I follow changes in my areas? | Dated, sourced updates and analysis connected to the broker’s work. | Open relevant information or Market. |
| `/enterprise/` | Can my brokerage company have an Estavo Site? | A company-branded website with shared inventory, team context and Sites capabilities. | Create a website at `/website/`. |
| `/examples/` | Can I see the product before choosing? | Prepared Market and Sites demonstrations. | Open the matching product. |
| `/developers/` | Who is this developer and what are they building? | Developer profiles in the app: overview, projects, news, sales contacts where available; 700 developers. | Free sign-up → `/developers` in the app. |
| `/jobs/` | Where are the open real-estate jobs? | The app's jobs board: refreshed daily from job sites and employer careers pages; apply on the original listing. | Free sign-up → `/jobs`. |
| `/challenges/` | Can I play and study the market with other brokers? | The three public broker games — «الجاسوس» (Spy), «تغيير وش» (Taghyeer Wesh) and «اسرق البيعة» (Steal the Deal): nickname only, no account. | The games hub `/games` in the app (each game section links its own game). |
| `/broker-ai/` | What can I ask Estavo's AI about my work? | Brokers AI (the broker's assistant, not the website Client AI at `/ai/`). | Open Estavo Market free. |

**Games relaunched at owner request (16 Nov 2026).** Navigation, homepage cards and sitemap entries are restored. The games-card referral opens /challenges/; game buttons preserve their public game destinations.

Since 3 Nov 2026 `/insights/` is «أخبار السوق» / "Market news" (Estavo Daily + launches in the app, CTA → `/estavo-daily`), and `/integrations/` is a B2B data page. Global nav (4 Nov 2026): Broker community («المخزون المحدّث» → /market/, news, jobs, games & challenges) · Your website & marketing (Sites pages) · Data integrations · Ask Estavo (broker-ai). **Removed on 4 Nov 2026 by the owner:** /roi/ (cash or installments), /pricing/ and the /guides/ selling tips, with every link to them; old URLs 301 to /market/, /websites/ and /insights/ (`.htaccess` and `ops/nginx/knowledge.conf`). /developers/ stays live but is out of the header (footer + homepage tile only). The Market hero now leads with the updated inventory, matching its menu label.

### 5.4 Page anatomy

A service page normally contains:

- one focused eyebrow, one H1 and one explanatory lead;
- a concrete product scene or example;
- an explanation of workflow, scope or responsibility;
- links to adjacent services only where they complete the reader’s task;
- FAQs that answer real objections and limits;
- a closing CTA whose label accurately names its destination.

Do not force every page into the exact same number of sections. Shared structure should create comprehension, not sameness.

### 5.5 Broker-community pages (3 November 2026)

**Page system.** `/developers/`, `/roi/`, `/jobs/`, `/challenges/`, `/broker-ai/`, `/insights/` and `/integrations/` reuse the Market page system (`assets/css/market.css`, `.mk-*`, `market-landing.js`) plus the shared layer `assets/css/pages/community.css` (`.cm-*`: sections, split, product window, example label, cards, steps, honest scope box, related destinations). `tools/build-pages.js` (`COMMUNITY_ROUTES`) auto-loads `assets/css/pages/<key>.css` and `assets/js/pages/<key>.js` when they exist, adds the `es-route-mk` body class and sets each page's header action. qa.js applies the ≤140 AR / ≤170 EN subtitle cap to all of them and a section budget (8; insights 7; integrations 7).

**Deep links.** Community CTAs open the matching app screen: `https://brokers.estavo.space/register?redirect=%2F{developers|jobs|estavo-daily|projects}` (the app keeps `redirect` through sign-up) and the public games hub `https://brokers.estavo.space/games` (game sections on /challenges/ may link `/games/spy`, `/games/exclusive` and `/games/steal-deal` directly). They carry `data-keep-path`, which makes `assets/js/referral.js` keep the path and add `?ref=` plus click ids instead of routing through `/go/` (the app's `/go` page drops destinations). qa.js fails any non-`/go/` platform link without `data-keep-path` (Credits links excepted).

**Product truth (verified against app/API `origin/main`, 3 Nov 2026).** Only advertise what a broker can use today:

| Pillar | Reality | Never claim |
|---|---|---|
| Developers | Directory + profile (overview, projects, developer news, sales contacts where available); Brokers AI knows the open developer; sign-in required | ratings, rankings, trust scores, partnerships |
| News & launches | Estavo Daily (sections, sources linked, Estavo summarises), launches of the last 90 days, entity news on project/developer/city pages; sign-in required; no public feed/API | "every news", full details for every launch |
| Payment maths (`/roi/`) | NPV cash-vs-installments check, side-by-side plan comparison with "value today", chat quarterly schedule → PDF; fixed 19% rate; app UI for these is English-only today | ROI / rental yield / appreciation / returns for brokers (admin-only), monthly schedules, custom rates, advice |
| Jobs | App board `/jobs`, refreshed daily from job sites and employer careers pages, filters with counts, organised details where available, apply on the original site; sign-in required | applying through Estavo, CVs, alerts, employer posting, verified employers, job counts, real employer logos |
| Games (`/challenges/`) | **Verified app/API origin/main, 17 Nov 2026.** Three free games at `/games`, playable with a nickname, room link/code, WhatsApp sharing and a phone per player. Sign-in links a seat even mid-match and adds game points to Estavo in counted matches; otherwise friendly play, no Estavo points. Minimum signed-in accounts: Taghyeer Wesh 3 (2 with Estavo AI), Steal the Deal 3, Spy 4. Games add at most 120 Estavo points/day; same group gets 3 counted matches/day. Own profile shows monthly/total points, monthly/all-time rank (#N of M), gap to next rank; ranking counts broker accounts with verified phones; no public profiles. Points also come from project/developer/payment-plan views, project downloads, Estavo AI questions and PDF offers (no per-action numbers). **«الجاسوس» / Spy (`/games/spy`):** 3–10 players, ~3 minutes; private project/developer/city cards, fewer than half are spies; host selects mixed/developers/cities/projects and spy help (category only or category + general fact). One spoken question each in turns; after 3 minutes or early host action, secret phone vote then reveal of most-voted players. Caught spy gets last topic guess from options; players win only if all spies caught and guess wrong; tie lets spy escape. Points: reveal 2, team win 5, correct vote 3, escape 12, correct spy guess 8. **«تغيير وش» / Taghyeer Wesh (`/games/exclusive`, never “Exclusive” / «إكسكلوسيف»):** 3–10 players or solo + Estavo AI practice; public rooms; scope: all/residential/commercial-admin-medical, mixed/project/developer/area/city answers, selected cities/destinations. Five stages: warmup, names, read the room, options narrow, finale. One timed question each round; answers lock before reveal. Unique correct 100 game points, hint options cap round at 50, duplicate (including AR/EN spellings)/invalid/empty 0; finish +100, first +200; 20 game points = 1 Estavo point in counted matches, capped daily. AI judges, host final review; correct answers and sources after each round; share own score without others’ names. **«اسرق البيعة» / Steal the Deal (`/games/steal-deal`):** 3–10 players, 5 rounds, ~10 minutes; developer/project questions; convincing wrong answer in AR/EN, name or number, up to 6 words, then pick truth. Beginner «بداية هادية» practical questions 90s write/45s pick; standard 60s/30s. Truth +3, each player fooled +1 (max 2/round), finish +5, first +10, Estavo conversion 1:1 in counted matches under daily cap. Reconnect from same browser to retain answers/points. Cards/questions use Estavo catalogue; prices/availability are dated snapshots, unit types in games do not confirm current sale availability | public leaderboards, prizes, weekly new questions, player counts, current prices, in-game voice |
| Brokers AI | Project search for a client request, 2–4 project comparison, project/developer details, launches, assets, quarterly schedule, PDF offers, AR/EN; free for now (no credits wording) | jobs/news/investment tools, live availability, investment advice |
| Integrations | See `/integrations/` source comments for the verified delivery method and fields | public docs, self-service keys, webhooks/feeds or real-time guarantees unless the API proves them |

---

## 6. Voice and tone

### 6.1 Voice attributes

**Specific, not inflated.** Say “compare payment plans” instead of “unlock powerful insights.” Name the property task, information and surface.

**Direct, not abrupt.** Start with the user’s work: “Start from your client’s request.” Avoid long company introductions.

**Confident, not absolute.** Explain what Estavo maintains and what the service can do. Do not promise perfect availability, guaranteed results, comprehensive national inventory or omniscient AI.

**Human, not cute.** The brand can be warm and conversational, especially in Egyptian Arabic, but it is dealing with high-value decisions. Avoid jokes, hype, emojis and breathless punctuation.

**Transparent, not defensive.** A useful limit increases trust: AI answers from the information available; when it does not know, it says so and hands over to the team.

**Broker-centered, not self-centered.** Prefer “your client,” “your work,” “your name,” and the action enabled. Use “Estavo” when ownership of data maintenance or a product name needs to be clear.

### 6.2 Writing pattern

The strongest Estavo copy usually follows:

> real situation → concrete capability → customer control or boundary

Example:

> A buyer asks about a project. Compare the available unit and payment details in one place, then present the options through the service that fits your work.

Headings should usually make one claim. Leads explain how it works. Supporting copy supplies evidence, scope or a boundary. CTAs name a real action.

### 6.3 English

- Use plain international English and short sentences.
- Prefer active verbs: search, compare, choose, review, present, connect, ask.
- Use “real-estate” when adjectival in established titles; keep usage consistent within a page.
- Use sentence case for headings and controls.
- Avoid venture/technology clichés: seamless, revolutionary, cutting-edge, ecosystem, leverage, supercharge, unlock, game-changing.
- Avoid vague business claims: better leads, smarter decisions, higher conversion, complete market, real-time data, unless they are defined and evidenced.

### 6.4 Arabic

Arabic public copy uses clear, contemporary Egyptian Arabic suited to a professional broker. It should sound spoken and direct, not bureaucratic Modern Standard Arabic and not slang-heavy banter.

Established forms include:

- شغلك، عميلك، موقعك، باسمك
- دور وقارن
- اختار، اعرف، ضيف، كلمنا
- جوّه when the tone is conversational and the surface supports it

Preserve professional clarity. Avoid overly formal constructions when a shorter Egyptian phrase exists, but do not use jokes, exaggerated street language or ambiguous shortcuts.

Technical Latin runs inside RTL prose must be isolated with `<bdi>`, including `<bdi>AI</bdi>`, `<bdi>Estavo Market</bdi>`, `<bdi>Meta</bdi>` and `<bdi>WhatsApp</bdi>`.

Arabic is adaptation, not transliteration. Preserve the English meaning and claim strength, then write the sentence naturally for an Egyptian broker. Check line breaks and visual balance independently; Arabic display text needs more line height.

### 6.5 Preferred and forbidden language

| Prefer | Avoid | Why |
|---|---|---|
| available information | complete/live inventory | Availability and completeness require proof. |
| Estavo follows and publishes updates | always real-time | Describes a maintainable process. |
| what the buyer viewed / explicitly shared | intent score / qualified buyer | Observation is not inferred intent. |
| example | fake/sample/demo developer | Keeps examples honest without looking unfinished. |
| project/unit data | property record/data core | Customer language beats system language. |
| cities you work in | coverage | Concrete and understandable. |
| choose the services you need | all-in-one platform | Avoids forcing unrelated services into one claim. |
| AI based on available property data | AI that knows everything | States the knowledge boundary. |
| discuss the integration | connect instantly | Integration requires discovery and scope. |

The automated forbidden-copy checks in `tools/qa.js` are minimum safeguards, not a complete editorial review.

---

## 7. Claims, examples and data ethics

Honesty is part of the product design.

### Approved example policy

- Label illustrative product surfaces at component level with “Example” / “مثال”.
- Ordinary non-commercial values may make an example legible: area, room count, property type, or schematic payment duration.
- The request and displayed result must agree. Do not invent a preference the example user did not state.
- Use ordinary fictional project/company names only when needed; never let placeholder language look published.
- Separate broker-entered own listings from Estavo-maintained project data.

### Claims that require a verified, current source

- price or starting price;
- availability or inventory count;
- ROI, growth or yield percentage;
- advertising performance, reach or conversion;
- update frequency stated as a guaranteed interval;
- rankings, ratings or review counts;
- implementation time or usage limits beyond currently approved copy;
- city/project completeness;
- commission outcomes.

If a verified value is not available, change the visual or sentence so it demonstrates structure instead of fabricating proof. Use “حسب الوحدة” or “حسب خطة السداد” where appropriate. Redaction is useful only when a hidden price is materially part of a comparison, not as filler on every field.

### Buyer-context policy

Distinguish:

- what a buyer explicitly stated;
- what pages or properties they viewed;
- what comparisons or questions they performed;
- the team’s later interpretation.

The interface may summarize the first three. It must not label a person “qualified,” “ready to book,” “high intent,” or prescribe “call now” from behavior alone.

### AI policy in copy

- Tie answers to the projects and units available to the service.
- Show that the AI can clarify a request, compare information and hand over context.
- When information is missing, the approved behavior is to say it does not know and refer to the team.
- Never suggest the AI replaces a sales team, negotiates, guarantees correctness, or independently knows live availability.

---

## 8. Calls to action and journey design

A CTA is a promise. Its label and destination must agree.

### Primary actions

- **Try/open Estavo Market free** → the Market referral URL on `brokers.estavo.space`.
- **Create/start my Estavo Site** → `https://estavo-brokers.com/website/`.
- **Discuss an integration / tell us what your company needs** → the appropriate enquiry route or form.
- **Try an example** → a real prepared example, never a blank placeholder.

Every Market/data/update/Brokers-AI primary CTA uses the first destination. Every freelancer-site, company-site, Client-AI, Meta and broker-network primary CTA uses the second destination.

### CTA hierarchy

- One primary next step per decision context.
- Use a secondary action only when two audience paths are genuinely parallel, as in the homepage close.
- Text links are for learning more or moving to an adjacent service.
- Do not style illustration nodes as CTAs. Interactive affordances belong to the real page, not decorative diagrams.
- Do not use “Learn more” when a more specific label is available.

### Referral constraint

Platform links must retain the `https://brokers.estavo.space` origin where expected. `assets/js/referral.js` carries the active `?ref` slug forward; changing the origin can silently break attribution.

Current defaults in `tools/routes.json`:

- Market: `https://brokers.estavo.space/go/?ref=default-landing-page-market`
- Website in the current code: `https://brokers.estavo.space/go/?ref=default-landing-page` (must migrate to `https://estavo-brokers.com/website/` during the commercial-page implementation)
- WhatsApp: `https://wa.me/201069528393`

Treat `tools/routes.json` as canonical for routes, contact details, social links and shared metadata.

---

## 9. Visual identity

### 9.0 Real product + soft 3D — current art direction (4 November 2026, owner-approved)

History: on 4 Nov the owner asked for "more visualized, more icons, futuristic illustrations… not cards and tabs, better cool animations". A dark "signal stage" direction (glowing glass plates on navy) was built and **rejected as "old and bad"**; do not bring it back. From four hero samples (real product · soft 3D objects · photo + live data · bold type) the owner chose **"combine A with B" and "apply to all pages and all sections"**. This overrides the calmer rules in §9.1–§11 and the matching anti-patterns in §16 wherever they conflict; product truth, bilingual quality, accessibility and no-JS/reduced-motion completeness still win (§17).

- **Idea:** the real Estavo product, shown beautifully. Real screens (the app art in `assets/img/market/`, the Sites art `assets/img/estavo-*.svg`, or HTML app screens) tilt in light 3D space with soft shadows, and soft matte 3D objects (house, coins, trophy, briefcase, AI chat bubble, newspaper…) float around them. Light paper backgrounds, Estavo blue, no neon, no dark stages.
- **No tabs, no card grids as graphics.** Card grids that hold copy are flattened into icon-led lists by `assets/css/fx-site.css`; scenario tabs were turned into sequential steps. Real interactive things stay HTML (forms, FAQ, the /roi/ calculator — it gets two floating 3D objects — and the /market/ comparison board).
- **Files:** `assets/css/pd.css` (composition kit: `.pd` stage, `.pd__scene`, `.pd-win` window with address bar, `.pd-phone`, `.pd-doc`, `.pd-chip`, `.pd-obj`, HTML app screens `.pd-app*`, `.pd-code`), `assets/js/pd.js` (arms the intro when a stage enters: screens rise, objects pop; swaps `data-pd-anim` to the animated product art; pauses the float off screen; fine-pointer tilt) and `assets/css/fx-site.css` (hero layouts for all page families, section art, card flattening, homepage destination objects). `tools/build-pages.js` and `scripts/build_knowledge.py` load them on every route; the homepage links them by hand.
- **Markup:** every child is positioned in % of the stage with `--x` (inline-start, so AR/EN mirror), `--y`, `--w`, `--z` (depth, px) and `--d` (intro delay). Stages are `aria-hidden`; the copy carries the meaning. Section art sits in `figure.fxp-sec-art` with a «مثال توضيحي» / "Example" caption; example data is the shared fixture (B 8.0M / 1.2M / 7 yrs).
- **3D objects:** `python3 tools/build-3d.py` writes 23 standalone SVGs to `assets/img/3d/` (one lighting model, Estavo blue + paper, mint for payments, amber only for the game). Never hand-edit them; add objects in the script. Homepage destination tiles use one object per pillar.
- **App screens with no existing art** (developer profile, jobs board, game screens, integration JSON) are HTML in the page sources, fictional and labelled as examples («شركة مثال للتطوير»), never real employers or counts.
- **Motion:** intro once per stage, gentle float on objects, pointer tilt; nothing animates under reduced motion or without JS, and everything is visible in both cases.

### 9.1 Overall direction (September 2026 — superseded where §9.0 conflicts)

The September 2026 direction is **Estavo products in motion**: recognizable product surfaces, precise line geometry, restrained depth and visible data relationships, built from the Estavo palette.

The design should feel like a calm, editorial product explanation—not a portal full of listing cards and not a neon AI startup. Product specificity creates the premium quality.

### 9.2 Palette

Use variables from `assets/css/v3/tokens.css`; do not introduce raw colors in page components.

| Role | Token | Current value |
|---|---|---|
| Deep brand ground | `--es-navy-950` | `#0b2239` |
| Raised navy | `--es-navy-900` | `#102b45` |
| Structural blue | `--es-blue-700` | `#163e69` |
| Primary Estavo blue | `--es-blue-600` | `#28567f` |
| Secondary blue | `--es-blue-500` | `#47749a` |
| Main ink | `--es-ink` | `#13283c` |
| Page ground | `--es-paper` | `#fafcff` |
| Panel ground | `--es-white` | `#ffffff` |
| Alternating surface | `--es-mist` | `#f1f5f8` |
| Secondary structure | `--es-mist-2` | `#e8eef3` |
| Positive accent | `--es-positive` | `#27a06f` |

Homepage illustrations use navy, Estavo blue, pale blue and paper. Since October 2026, `--es-art-mint` appears on the homepage only as the intelligence-result signal (see §5.2). It remains a restrained status accent in legacy service scenes. External brand color is allowed only where a third-party mark or recognizable interface genuinely requires it.

Why: a limited palette makes many data-heavy scenes read as one system and keeps the site from looking like a collection of unrelated SaaS templates.

### 9.3 Typography

- Page UI uses **Cairo** in Arabic and English, weights 400, 500, 600 and 700.
- The shared family makes bilingual pages feel like the same brand rather than two parallel designs.
- Body is normally 400; headings and labels use deliberate emphasis. Avoid indiscriminate heavy bold.
- Current premium caps are roughly 56px for homepage hero, 52px for service H1, 37px for section H2 and 22px for card H3.
- Phone ranges are roughly 31–38px hero, 26–30px section heading and 16px body.
- Arabic display leading is approximately 1.38–1.45; body copy uses generous leading around 1.85.
- Standalone SVG documents cannot inherit page fonts. Their current self-contained type system embeds subsetted Plex Arabic regular/medium files from `assets/fonts/`.

Why: the product contains dense data and two scripts. Readability, line rhythm and stable rendering matter more than a fashionable display face.

### 9.4 Layout and surfaces

- Maximum page container: `--es-container: 75rem`.
- Reading width: `--es-container-reading: 45rem`.
- Use generous but bounded section spacing from the token system.
- Alternate paper and mist sections to create rhythm without excessive borders.
- Use a small number of navy sections for emphasis; the buyer-context and closing moments benefit from contrast.
- Corners are controlled, not bubbly: 0.375rem controls, 0.5rem rows, 0.75rem panels and 1rem theatres in current tokens.
- Shadows use a broad ambient layer plus a small contact layer. Avoid floating glass cards everywhere.

Copy normally occupies the narrower side of a split; the working product scene gets the wider side. A figure is allowed more space because its labels must remain readable, not because art outranks content.

### 9.5 Logos, marks and icons

- Approved primary assets live in `assets/logo/`.
- The vector Estavo mark is `assets/logo/estavo-mark.svg`.
- Use the connected Estavo mark once as the main data/brand anchor in a scene.
- The AI chat avatar uses a distinct symmetric four-point AI glyph. Do not reuse the Estavo mark as every avatar.
- Homepage art uses native, flat line icons at one shared stroke weight.
- The dimensional icons in `assets/img/icons/` are legacy/service-scene assets, not the direction for new homepage illustrations.
- The `chat` mark represents Estavo’s assistant; `messages` represents external conversations. Do not swap their meanings.

### 9.6 Photography and property imagery

Do not use a large building render, stock skyline or lifestyle photograph as the central hero idea. Property photography makes the site look like an inventory portal and says nothing about the maintained-data model.

Small property thumbnails are acceptable inside a meaningful listing or website example. Native plans, comparison tables, charts and product surfaces should carry the main explanatory load.

Existing experimental raster assets are not automatically approved merely because they are in `assets/img/`.

---

## 10. Illustration system

The governing sentence is:

> **Every graphic is an argument about the product, drawn from real product structure.**

If removing a graphic loses no meaning, the graphic is decoration and should be redesigned.

### 10.1 Composition logic

| Scene | What it must demonstrate |
|---|---|
| Homepage hero | One maintained project-data source feeding two products: Market and Sites; Client AI appears inside the Sites experience, not as a third product. |
| Market explorer | A searchable broker marketplace with comparable inventory, not generic cards. |
| Market updates | Change events entering one review workflow and becoming a current record. |
| Brand unified | A brokerage website containing/connecting the assistant and current data. |
| AI conversation | Buyer question, useful clarification and matching property results. |
| Client context | Lead identity plus stated preferences and observed journey becoming a pre-call brief. |
| ROI | Price history, purchase inputs and inflation informing a real-return/sell-or-hold conversation. |
| Meta signals | Website events becoming an audience input, without a performance promise. |
| Listings reach | Broker-entered unit moving through controlled publishing/network steps. |
| Pricing/enterprise | Shared Estavo foundation connected to readable service selection. |

Adjacent scenes should not all share the same silhouette. Common materials create family resemblance; composition should follow the task.

### 10.2 Desktop/mobile contract

Every major homepage illustration has two compositions:

- desktop SVG: usually `1024×640`, with a larger `1024×900` hero stage;
- mobile SVG: purpose-built at `390×430`.

Never shrink the desktop scene onto a phone. Mobile preserves the argument while removing repeated fields, shortening labels and changing geometry so text remains legible.

Useful mobile structures include radial hubs, converging sources and a single compact workspace. A vertical list with a decorative line is not a diagram.

### 10.3 Product-scene rules

- Draw recognizable structures: comparison rows, a client brief, a floor plan, calculation inputs, a browser-hosted brokerage website, or a chat exchange.
- Browser chrome is only used when “this is the broker’s website” carries meaning. Do not add generic three-dot window bars to every surface.
- Keep controls inside a depicted product. Diagram nodes outside it must not look tappable.
- Use one visual example label at the component level.
- Keep request and result content consistent.
- Make connector endpoints visible and attached.
- Scope SVG gradient/filter IDs per instance.
- Do not embed raster fills or require a third-party animation player.

### 10.4 Hero specifics

The hero composition contains:

- one large maintained project surface as the anchor;
- an integrated navy floor plan;
- a restrained open blue orbit/connection system;
- two recognizable product destinations: an Estavo Market comparison surface and an Estavo Site under the customer's brand;
- Client AI shown inside or attached to the Site surface, so it reads as a Sites capability rather than a third main product.

The record shows only key attributes and grouped output ports. Do not add a dense form, repeated room counts or captions that compete with the destinations. The Sites destination should read as a brokerage homepage with property search and its Client AI, not a single-unit advertisement. The Market destination should read as a searchable broker marketplace with comparable inventory, not a dashboard of invented metrics.

For the full geometry, content and animation constraints, `DESIGN-GUIDELINES.md` is authoritative.

---

## 11. Motion

Motion explains relationships and gives the product surfaces quiet life. It must never become the proposition.

### Approved motion layers

1. **Section entrance:** subtle fade/translate/scale when a section enters the viewport.
2. **Composition drift:** a connected scene moves as one group by only a few pixels over 12–14 seconds.
3. **Connection energy:** a soft luminance sweep travels over an always-visible solid connection.
4. **Meaningful local state:** typing dots or a selected state may pulse.
5. **Pointer depth:** a very small camera movement on fine-pointer devices only.

Do not use marching dashes, flying packets, constant icon motion, spinning logos, exaggerated parallax or animation that detaches a connector from its node.

Every animated SVG needs a complete `*-still.svg` companion. HTML selects the still asset under `prefers-reduced-motion: reduce`. Reduced motion must restore visible end states; cancelling an entrance while it is at `opacity: 0` is a failure.

The page must remain complete and usable with JavaScript disabled. `assets/js/v3/estavo-v3.js` is progressive enhancement only.

---

## 12. Interaction, accessibility and privacy

### Baseline requirements

- Exactly one H1 per page.
- A skip link appears before navigation.
- Semantic headings preserve reading order.
- Decorative illustrations are `aria-hidden="true"` or use empty `alt` text.
- Product meaning must also exist in adjacent prose; do not make an SVG the only source.
- All images declare intrinsic width and height.
- Keyboard focus is visible.
- Menus, drawers, tabs, prepared examples, FAQs and carousels retain keyboard semantics.
- The mobile drawer traps focus while open and returns it to its trigger.
- The full experience works at 320px without horizontal scrolling.
- English pages stay on English routes and Arabic pages stay on Arabic routes until the visitor switches language.

### RTL

- Use logical properties for flow, but measure the result; assumptions about start/end have caused real wrong-side bugs.
- Use explicit grid areas for positional diagrams.
- Remember that the first grid track is visually rightmost in RTL.
- Isolate Latin text in Arabic with `<bdi>`.
- Avoid a two-line label beside a single-line sibling where the grid expects equal rhythm.

### Analytics and privacy

`assets/js/v3/estavo-v3.js` tracks categorical UI events. It must never send raw buyer requests, field values, names, contact details or other identifying content.

Existing event vocabulary includes:

- `market_opened`
- `website_preview_started`
- `service_selected`
- `coverage_viewed` (legacy analytics name; avoid “coverage” in public copy)
- `ai_demo_completed`
- `integration_enquiry_submitted`
- `listing_flow_started`
- `pricing_city_selected`
- `prepared_sample_changed`
- `report_opened`
- `whatsapp`

Reuse a semantically correct event before inventing a near-duplicate. Add only categorical, non-identifying properties such as position, language or prepared-example key.

---

## 13. Technical source of truth

The site is static HTML with dependency-free build utilities. There is no package manifest or framework runtime.

### Edit these sources

| Concern | Source of truth |
|---|---|
| Shared route names, metadata, CTAs, contact/social data | `tools/routes.json` |
| Service-page body copy | `tools/pages/*.ar.html`, `tools/pages/*.en.html` |
| Shared service header/footer | `tools/partials/header.*.html`, `tools/partials/footer.*.html` |
| Design tokens | `assets/css/v3/tokens.css` |
| Component/layout/motion styles | `assets/css/v3/*.css` |
| Page behavior | `assets/js/v3/estavo-v3.js` |
| Illustration generation | `tools/build-illustrations.py`, `tools/build-home-illustrations-v2.py` |
| Illustration translation strings | `tools/illustration-copy-en.json`, `tools/illustration-mobile-copy-en.json` |
| Homepage published copy/layout | `index.html`, `en.html` |
| Homepage-only styles / behaviour | `assets/css/home.css`, `assets/js/home.js` |
| Homepage proof figures (and service-page units/brokers floors) | `tools/data/home-proof.json` |
| Homepage illustrative example (A/B/C fixture) | `tools/data/home-fixture.json` |
| Homepage map geography / main-market pins | `tools/build-egypt-map.py` → `tools/data/egypt-map.json` |
| Detailed visual rules | `DESIGN-GUIDELINES.md` |
| Planned commercial-page expansion and claims gate | `COMMERCIAL-SERVICE-PAGES-PLAN.md` |
| Page-level copy, conversion and art briefs | `commercial-page-briefs/README.md` and its six linked briefs |
| Static publication checks | `tools/qa.js` |

### Generated outputs—do not hand-edit

- `assets/css/estavo-v3.css` is concatenated from `assets/css/v3/*.css`.
- Service outputs in `data/`, `market/`, `developers/`, `roi/`, `jobs/`, `challenges/`, `broker-ai/`, `websites/`, `ai/`, `integrations/`, `marketing/`, `meta/`, `insights/`, `listings/`, `enterprise/`, `pricing/` and `examples/` are generated from `tools/pages/` plus shared partials.
- Most `assets/img/estavo-*.svg` files are generated by the illustration builders.
- `tools/partials/critical.css` and the inline critical styles are refreshed from the source modules by the premium refresh process.

If an output must change, find and change its source first. A direct edit will be lost during the next build and can create language drift.

### Route and repository boundaries

The current v3 marketing system consists of two homepages plus 34 generated service pages:

- `/index.html` and `/en.html` are the Arabic and English homepages;
- each of the 17 service directories in the route table contains Arabic `index.html` and English `en.html`.

Other files in this repository have related but different responsibilities:

- `/websites/` is the marketing page that explains the branded website service;
- `/website/` is the actual website-creation/onboarding experience, supported by `assets/css/website-wizard.css`, `assets/js/website-referral.js` and its own server-side/manual-profile flow;
- `go/` and `go.php` are referral/redirect infrastructure, not marketing-content templates;
- `privacy*`, `terms*`, `data-deletion*` and Google Calendar pages are legal or integration-support pages;
- `404.html` is the error route;
- `index.old.html` and `en.old.html` are retained historical snapshots, not authoring sources;
- `estavo-brokers*.html`, `what-is-estavo-brokers*.html` and other older standalone pages are outside the generated v3 service-page shell unless a task explicitly brings them into scope.

Do not assume that a similarly named directory is interchangeable. In particular, never send “create my website” traffic to the `/websites/` explainer when the promised action is the `/website/` flow or the configured referral URL.

### SEO and sharing contract

- Every public content page has one descriptive title and meta description in its own language.
- Arabic is the directory/default route; English uses `en.html`.
- Canonical URLs and `hreflang` pairs must stay aligned, including `x-default`.
- Open Graph and Twitter metadata reuse the page’s approved proposition and the language-specific `assets/og/og-ar.jpg` or `og-en.jpg` image.
- Structured data is subject to the same evidence rules as visible copy. Never add invented prices, ratings, availability or aggregate reviews to JSON-LD.
- `sitemap.xml`, `robots.txt` and `site.webmanifest` are publication assets; update them when a route or public identity changes.
- Keep page descriptions concrete. They should name the information and task, not repeat generic brand language.

The page builder escapes titles/descriptions before inserting them into markup. Preserve that behavior; raw ampersands or quotes in `<title>` and metadata can make the document invalid.

### Build order

Use only the steps relevant to the change, in this dependency order:

```sh
# Rebuild vector illustration families when their source changed.
python3 tools/build-illustrations.py
python3 tools/build-home-illustrations-v2.py

# Install/refresh generated art and shared critical treatment.
python3 tools/refresh-home-illustrations-v2.py
python3 tools/refresh-premium-design.py

# Regenerate the 22 bilingual service outputs after templates,
# routes, partials or shared critical CSS changed.
node tools/build-pages.js

# Rebuild the production stylesheet after any CSS module change.
# Then run build-pages.js again: it stamps every local CSS/JS reference
# with a content hash (?v=…), because /assets is served immutable for 30 days.
sh tools/build-css.sh

# Run the static publication gate.
node tools/qa.js
```

Some illustration builds require `fonttools` and `brotli`. Do not rewrite a working generator merely to avoid installing its documented build dependency.

Serve the root for reliable previewing:

```sh
sh tools/serve.sh 8731
```

Then use `http://127.0.0.1:8731/`. Subdirectory pages and root-style asset paths are not reliably represented by arbitrary `file://` previews.

---

## 14. Agent workflow

### Before changing content

1. Identify the audience and job.
2. State the claim the section or page needs to make.
3. Identify which source file owns the copy.
4. Check both languages and the matching route metadata.
5. Check whether the claim needs commercial/data approval.
6. Decide the CTA and verify that its destination exists.

### Before changing visuals

1. Write the product argument in one sentence.
2. Identify the real product structure that can demonstrate it.
3. Design desktop and mobile as separate compositions.
4. Plan the still/reduced-motion state at the same time as motion.
5. Confirm whether the asset is generated and edit its generator.
6. Re-read `DESIGN-GUIDELINES.md` for the exact figure constraints.

### Before changing structure or code

1. Preserve no-JavaScript readability.
2. Preserve route/language pairing, referral propagation and analytics semantics.
3. Edit modules/templates, not generated artifacts.
4. Rebuild in dependency order.
5. Test the changed surface and all generated dependants.

### Definition of done

- The page still communicates the maintained-data foundation.
- Copy names a real customer task and does not overclaim.
- Arabic and English preserve the same truth and destination.
- Every example is visibly labelled and internally consistent.
- No invented prices, availability, performance or intent appears.
- The CTA label matches its destination.
- Desktop and mobile art remain legible and semantically equivalent.
- Reduced motion, keyboard use and no-JavaScript reading work.
- No horizontal overflow exists at 320px.
- The changed pages pass `node tools/qa.js`.
- Screenshots were visually reviewed, not only measured.

---

## 15. Required visual QA matrix

Render the affected pages at:

- desktop: 1280, 1440, 1512 and 1728px;
- mobile: 390, 360 and 320px;
- both Arabic/RTL and English/LTR;
- ordinary motion and `prefers-reduced-motion: reduce`.

Check:

- desktop hero stays within one fold where intended;
- figure width remains inside its grid track;
- type is not clipped, especially Arabic punctuation/descenders;
- labels remain readable at rendered size;
- connectors terminate at their subjects;
- no product illustration appears tappable unless it truly is;
- lazy loading does not delay the hero/LCP asset;
- below-fold reveal still works when reached later;
- content remains visible with JavaScript disabled and when printed;
- all SVGs parse and render, including still companions;
- the page has no horizontal scroll at 320px.

Use `tools/shot.js` and `tools/measure.js` when appropriate. Measurements confirm constraints; screenshots decide whether the composition actually reads.

---

## 16. Anti-patterns and the reason behind them

### Generic proptech hero

**Do not:** use a skyline, glass tower, smiling agent, glowing globe or abstract AI brain.

**Why:** it could belong to any company and hides Estavo’s actual differentiator—the maintained data flowing into the broker’s chosen surface.

### Feature-card wallpaper

**Do not:** turn every idea into a bordered icon card, or use cards or tabs as a section's graphic (4 Nov 2026: graphics are real product compositions with soft 3D objects, §9.0).

**Why:** repeated card anatomy makes the page feel like a menu and prevents the visitor from seeing relationships or workflow.

### Dashboard theatre

**Do not:** fill screens with decorative charts, fake totals and generic window chrome.

**Why:** specificity builds trust only when the interface demonstrates a real task. Unverified numbers actively damage trust.

### Shrunk desktop diagrams

**Do not:** scale a 1024px SVG until it technically fits 390px.

**Why:** labels become illegible and the hierarchy collapses. Mobile requires a new composition.

### AI overclaiming

**Do not:** call buyers qualified, imply purchase readiness, or present AI answers beyond available data.

**Why:** observed behavior and available data do not justify those conclusions.

### Literal bilingual copying

**Do not:** translate word for word or force the same line breaks.

**Why:** English and Arabic have different rhythm, direction and professional idiom. They need equivalent meaning, not identical syntax.

### Generated-file patches

**Do not:** fix only a published service HTML file or bundled stylesheet.

**Why:** the next generation step will erase the change and reintroduce drift.

### Motion as decoration

**Do not:** animate all icons or send dashed packets around the page.

**Why:** it competes with reading, makes the product feel less credible and creates accessibility debt.

---

## 17. Decision hierarchy when instructions conflict

Use this order:

1. Verified product/commercial truth and legal/privacy obligations.
2. Accessibility and correct bilingual behavior.
3. This handbook’s brand and content strategy.
4. `DESIGN-GUIDELINES.md` for detailed visual implementation.
5. `tools/routes.json`, templates and source modules for current implementation facts.
6. Existing generated output.

If implementation and this handbook disagree because the product has changed, update the source implementation and this document together. Do not quietly preserve a known contradiction.

---

## 18. Final test for any new idea

Before shipping, an agent should be able to answer all five questions in one short paragraph:

1. Which broker problem does this solve?
2. Which maintained information or product workflow makes it possible?
3. Why is this under the customer’s control or brand?
4. What is the honest boundary of the claim?
5. What exact action should the visitor take next?

If those answers are vague, the idea is not ready for the site.

## Production branch and deployment

`main` is the production branch. Keep the production server checkout on `main`;
fetch and fast-forward it from `origin/main` after validation. Promote work from
`develop` by merging both histories and preserving production hotfixes. Do not
replace `main` with a snapshot or force-push to reconcile branches. Back up and
review any server-local edits before switching or pulling; keep application fixes
committed so the repository and deployed files stay in sync.

### Brand pass — 5 December 2026 (evening)
- Every product page carries a serious-broker strip before its closing CTA: the community eyebrow, one plain line per page (`pro` in `tools/routes.json`) and three facts. Injected by `withProStrip()` in `tools/build-pages.js`; styles in `assets/css/v3/premium.css` (`.es-pro-strip`). It is an `<aside>`, so it does not count toward section budgets.
- New page `/enhance/` (تحسين الوحدات / Unit enhancement): photo enhancement, virtual furnishing and finishing, virtual tour. No prices; "cost is shown before you order". Rule: virtual furnishing/finishing is always labelled illustrative; never change size or view, never hide real defects. Real before/after images are still to come from the pilot; do not use invented ones.
- Desktop nav now shows the four parts of the offer: السوق، موقعك ووحداتك، نشاط عملاءك، تحسين الوحدات، plus للشركات.
- Homepage order: hero → destinations → website → enhancement → data → assistant → today → integrations → FAQ → closing (home section budget 10).
- The news product is called أخبار السوق / market news; Estavo Daily is the daily summary inside it.
- Hero art SVG labels no longer say "Estavo Market".
- Every inner page hero shows the community label (`withHeroCommunity()` in build-pages, `.es-hero-community` in v3/premium.css), hidden on ≤352px phones so the free button stays on the first screen.
- Homepage: the integrations section was removed (platforms are not the broker audience); it stays reachable from the FAQ, menu and footer. The homepage also carries the serious-broker band before its closing, which now leads with both free actions. Home section budget is back to 9.
- The homepage's local CSS/JS links are restamped by `stampHome()` in build-pages; never hand-edit their `?v=` hashes.
- Enterprise page addresses the company owner in the singular throughout.
- Meta and website assistant: buttons say only that the website is free, because whether Meta and the assistant are free is still an open decision.

### Deep audit fixes — 5 December 2026 (night)
- Share image is now `assets/og/og-{ar,en}-v2.jpg` (community positioning, current figures). The old og-ar/og-en.jpg showed the retired "مستشار البروكرز الذكي" brand; do not point pages back to them.
- Retired and deleted: `estavo-brokers*.html`, `what-is-estavo-brokers*.html`, `index.old.html`, `en.old.html`, `listings/`. 301s to the homepage in `.htaccess` and `ops/nginx/knowledge.conf`; removed from the sitemap.
- Search data (JSON-LD Organization/SoftwareApplication) and `site.webmanifest` describe Estavo as the professional broker community, matching the page copy.
- Service pages link the shared design layer as `/assets/css/site-critical.css` (written by build-pages from `tools/partials/critical.css`) instead of inlining ~129 KB per page.
- Header/footer logos use the 320/400px WebP files, not the 1563/4884px PNGs.
- Homepage phone bar: home.css now carries the fixed-bar rules (the homepage does not load estavo-v3.css); before this it rendered under the footer and was never visible.
- Still open: AI names (رغد support, مساعد البروكر, مساعد موقعك, Estavo AI game bot), stats dated 3 Oct 2026 (needs a fresh production count in tools/data/home-proof.json), page length on phones.
- Brand line is now «الجيل الجديد من البروكرز المحترفين في مصر» / "The new generation of professional brokers in Egypt" everywhere (hero chips, strips, footer, share images v3, search data, manifest); only the homepage eyebrow keeps the community wording so it does not repeat the H1. Homepage hero (owner, 6 Dec 2026): H1 «الجيل الجديد / من البروكرز المحترفين» ("The new generation / of professional brokers") with a one-line lead: know every market update easily and fast, show all your units on a website under your name. Keep the lead short.
- Homepage destinations grid (6 Dec 2026): 8 tiles; the four work tools are wide (السوق، موقعك ووحداتك، تحسين الوحدات بالـ AI، عروض PDF), the four community tiles are small. Hero lead also names AI-enhanced photos and virtual tours.
- Homepage destination cards end with a visible next step (`.es-home-dest__go`) and a free pill; wide cards show a larger product screen.
- Destination covers v2: no stock-photo backgrounds or 3D icons on the homepage cards; each cover is one product screen plus outcome chips (`.dc-out`). The enhancement cover shows a labelled example before/after made from one photo with a CSS filter; replace it with a real pair when the pilot has one.
- Destination covers v3 (owner asked for more visual, representative images): each homepage card cover is a purpose-built scene (`.dest-cover.sc`, styles at the end of fx-site.css): project cards + payment plan, phone + sent link + client activity, full-bleed before/after, PDF sheet with the broker footer, developer logos, news cards, job rows, games podium. The scenes keep the daily-edition hooks (.dc--inv/.mk-row, .dc--devs/.dv-logo, .dc--newsfeed/.nw-row, .dc--board/.jb-row) so real data still binds.
- Copy and mobile pass (6 Dec 2026, owner: "not too much unnecessary talking"): homepage section leads are one short sentence and card lines are under ten words. On phones (≤40rem) helper sentences, step lists, section leads under headings on product pages, CTA sub-lines, 3D objects in product compositions and the later "today" stories are hidden by CSS (home.css, v3/premium.css, fx-site.css). Limits, data dates and honesty notes always stay visible. When adding copy, write the heading so it stands alone on a phone.
- Scene CSS for homepage covers is scoped under `.sc__in`: short class names like `.ba`, `.dv`, `.ph` collide with page classes (broker-ai uses `.ba-*`) if left global.
- Websites page copy (owner, 6 Dec 2026): the argument is "do not send like every other broker". Screenshots look the same from everyone; a Bayut or Property Finder page shows competing brokers' units next to yours; WhatsApp only says "seen". Name بيوت and بروبرتي فايندر, state only how listing sites work (similar units from other brokers appear), never disparage them. Use the word لينك sparingly (once on the page); say "موقعك" instead.
- Graphics direction (owner, 6 Dec 2026: "poor graphics"): no text-only card grids, no grey placeholder blocks, no unrelated stock icons. A card that makes a claim carries a small scene that shows it (real photos, a phone, a sent message, a before/after, logos). Done on: homepage cards, websites page (concept cards, example site, "usual way" reasons), enhance page (before/after hero, pictured panels). Still text-only and to be redone the same way: enterprise, marketing, ai, meta card grids; then market, broker-ai, developers, insights, jobs, challenges, integrations, examples.
