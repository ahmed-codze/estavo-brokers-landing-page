'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const root = path.resolve(__dirname, '../..');
const sections = require('./content.json');
const escape = value => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const hash = name => crypto.createHash('sha256').update(fs.readFileSync(path.join(root, 'documentation', name))).digest('hex').slice(0, 12);
const blocks = section => section.blocks.map((b, i) => {
 if (b.type === 'code') return `<figure class="code"><figcaption><span>${escape(b.label)}</span><button type="button" data-copy="code-${section.id}-${i}" aria-label="Copy ${escape(b.label)}">Copy</button></figcaption><pre><code id="code-${section.id}-${i}">${escape(b.text)}</code></pre></figure>`;
 if (b.type === 'table') return `<div class="table-wrap" role="region" aria-label="${escape(b.label)}" tabindex="0"><table><caption>${escape(b.label)}</caption><thead><tr>${b.head.map(v=>`<th scope="col">${escape(v)}</th>`).join('')}</tr></thead><tbody>${b.rows.map(row=>`<tr>${row.map(v=>`<td>${escape(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
 return b.html;
}).join('\n');
const nav = sections.map(s=>`<a href="#${s.id}">${escape(s.title)}</a>`).join('\n');
let html = `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="description" content="The Estavo partner integration guide: inventory, CRM workflows, AI media services and direct PostHog analytics."><meta name="theme-color" content="#fafcff"><title>Integration documentation | Estavo</title><link rel="canonical" href="https://estavo-brokers.com/documentation/"><link rel="icon" href="/assets/logo/estavo-mark.svg"><link rel="stylesheet" href="/documentation/documentation.css?v=${hash('documentation.css')}"><script src="/documentation/documentation.js?v=${hash('documentation.js')}" defer></script></head>
<body><a class="skip" href="#content">Skip to documentation</a><header class="header"><a class="brand" href="/en.html" aria-label="Estavo home"><img src="/assets/logo/estavo-mark.svg" alt="" width="32" height="32">Estavo<span> / Documentation</span></a><span class="version">Partner API v1</span></header>
<div class="layout"><aside class="sidebar"><details open id="contents"><summary>On this page</summary><nav aria-label="Documentation sections">${nav}</nav></details><p class="sidebar-note">API version 1<br>Reviewed 14 December 2026</p></aside>
<main id="content"><div class="intro"><h1>Build with Estavo.</h1><p class="lead">Connect your platform to property inventory, customer workflows, AI media services and website analytics.</p><p>Start with your credentials, then follow the workflows your integration has enabled. All examples use placeholders or fictional data.</p><div class="intro-links"><a class="button" href="#quick-start">Start integrating</a><a href="#downloads">Download API references</a></div><div class="search"><label for="docs-search">Find a topic or endpoint</label><input type="search" id="docs-search" placeholder="Try PostHog, resale, credits…" autocomplete="off"><p id="search-status" role="status" aria-live="polite"></p><ul id="search-results" hidden></ul></div></div>
${sections.map(s=>`<section class="doc-section" id="${s.id}" aria-labelledby="heading-${s.id}"><h2 id="heading-${s.id}"><a href="#${s.id}" aria-label="Link to ${escape(s.title)}">${escape(s.title)}</a></h2>${blocks(s)}</section>`).join('\n')}
<footer class="footer">Need a capability enabled, more credits or help with a request? Contact the Estavo team who issued your integration credentials. Include the endpoint, HTTP status and error code; keep keys and customer data out of support messages.<p><a href="#content">Back to top</a></p></footer></main></div><div id="copy-status" class="copy-status" role="status" aria-live="polite"></div></body></html>`;
// Contract URLs change with their content, like the existing CSS/JS references.
html = html.replace(/(href="\/documentation\/downloads\/)([^"?]+\.json)(")/g,
 (_, prefix, name, suffix) => `${prefix}${name}?v=${hash('downloads/' + name)}${suffix}`);
fs.writeFileSync(path.join(root, 'documentation/index.html'), html);

// Keep the Swagger explorer on the same content-versioned contract as the guide.
const swaggerInit = path.join(root, 'documentation/swagger/init.js');
const initSource = fs.readFileSync(swaggerInit, 'utf8').replace(/complete\.openapi\.json\?v=[^']+/, 'complete.openapi.json?v=' + hash('downloads/complete.openapi.json'));
fs.writeFileSync(swaggerInit, initSource);
const swaggerPage = path.join(root, 'documentation/swagger/index.html');
fs.writeFileSync(swaggerPage, fs.readFileSync(swaggerPage, 'utf8').replace(/src="\.\/init\.js(?:\?v=[^"]+)?"/, 'src="./init.js?v=' + hash('swagger/init.js') + '"'));
