# Estavo landing page

Static Arabic/English landing pages for Brokers and Sites. Publish the HTML and `assets/` directory through the site's existing hosting setup.

## Raghad support widget

Raghad appears on `index.html`, `en.html`, `website/index.html`, and `website/en.html`. The shared `assets/js/raghad.js` and `assets/css/raghad.css` use the page language, preserve the existing design, and keep the launcher above the bottom call-to-action bar.

All four routes use `assets/js/raghad-loader.js`, which enables guest access without sign-in. The public `estavo-brokers.com` and `www.estavo-brokers.com` hosts call `https://api-brokers.estavo.space/api/public/support/chat`; preview/staging hosts keep the staging API. Configure a local test API with the loader's `data-endpoint` attribute. The loader keeps the approved support link in sync with the API's `RAGHAD_SUPPORT_URL`.

Deploy the corresponding API change and its private FAQ resources first. The API needs `CLOUD_FLARE_AI_GATE_WAY` and `CLOUDFLARE_ACCOUNT_ID` (see the API release guide). **Never add model credentials to this repository or the browser.** No npm dependency is needed to serve the site; jsdom is used only for tests.

Replies stream in as they are written (server-sent events, see the API's `docs/RAGHAD_SUPPORT.md`); the widget falls back to the plain JSON reply when the API does not stream. The API connection is pre-opened when the visitor hovers, focuses or taps the launcher.

The conversation is kept in tab memory only, and refresh/new chat clears it. The API returns an encrypted, expiring conversation token; the widget never sends a client-authored assistant/system history. Model text is rendered as text, not HTML. Failed requests preserve the draft, and support contact stays available when the model is unavailable.

The main page's automatic promotional modal is suppressed while the support panel is open. New asset URLs carry a version query because the hosting rules cache CSS/JS for one year; bump that version on changes to these assets.

## Tests

```sh
npm ci --ignore-scripts
npm test
```

The interaction tests cover Arabic keyboard navigation, retries, expired conversation tokens, new-chat cancellation, safe message rendering, duplicate submissions, and all four page integrations. Backend behavior and setup are documented in the API repository's `docs/RAGHAD_SUPPORT.md`.

For a local page preview, serve this directory over HTTP. Override the loader's `data-endpoint` to your local API when testing sends; otherwise preview hosts target the staging API. Do not publish local mock servers or test credentials.

## Daily examples across the landing pages

The 32 current marketing pages preserve their approved artwork. Daily visual injection is disabled after a layout regression; the cached feed infrastructure remains available but is not displayed. Home sources now live in `tools/home/`; use `npm run build` after editing them or service templates. See [the contract, security boundaries, validation and activation runbook](docs/daily-content.md). The daily API, atomic publisher and timer are implemented; production activation is a separate deployment step.

## Partner integration documentation

`https://estavo-brokers.com/documentation` serves the standalone English partner
API guide. It is intentionally absent from navigation and the sitemap and uses
`noindex,nofollow`; anyone with the URL can read it. There are no real account
credentials or customer records in the guide and no API request console.

Edit `tools/documentation/content.json` and `documentation/documentation.css` or
`documentation/documentation.js`, then run `npm run docs:build`. The build writes
static HTML and fingerprints CSS/JS query strings for the existing long cache.
The page remains readable without JavaScript; JavaScript adds search and copy.
Run `npm test` before publishing. The existing daily publisher copies this
standalone directory without adding it to marketing routes or navigation.

API contract copies are generated from the API’s canonical
`docs/integrations/partner-platform.openapi.json` and
`resources/integrations/onboarding/complete.openapi.json`. Rebuild the latter
with `php scripts/integrations/build-contract.php` in the API repository, then
refresh the matching files under `documentation/downloads/`. Keep the runtime
wizard media guide aligned with this guide. Never publish fixed media prices;
clients must use the amount returned by each quote. Keep provider management
keys, deployment instructions and partner-specific data out of the
public guide. Source behavior comes from the v1 routes, platform schemas,
service configuration and tracking wrapper; downloads state their own scope.

Write every guide for third-party developers. Describe actions on their own
backend and API, and refer account changes to their Estavo contact. Never
instruct partners to use Estavo staff panels, diagnostics or outbound settings.
Keep the API's agent onboarding guides aligned with the public wording.
