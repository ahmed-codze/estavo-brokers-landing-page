# Partner integration documentation

## Scope and authority

The public `/documentation` guide extends the existing Estavo site. Inherit the
navy, blue, paper and IBM Plex identity in `DESIGN-DIRECTION.md` and
`DESIGN-GUIDELINES.md`; this surface does not establish a new visual system.
`PRODUCT.md` remains the product authority. No global design or product-context
rewrite is needed for this extension.

## Surface brief

Help partners find the relevant integration workflow, understand access and
safety requirements, and copy an accurate backend example. Lead with a clear
title, short introduction and quick start. Use a desktop contents rail and a
collapsible mobile contents control. Keep prose readable, code locally
scrollable and tables usable on narrow screens. Search and copy enhance static
HTML; the guide remains readable without JavaScript.

Keep the guide absent from marketing navigation and the sitemap. Its internal
section links support reading; they do not add a marketing navigation entry.
Publish placeholder examples only, without credentials or customer records.

## Implementation and evidence

Source content: `tools/documentation/content.json`; generator:
`tools/documentation/build.js`; generated surface: `documentation/index.html`,
`documentation/documentation.css` and `documentation/documentation.js`.
The README records build commands, contract provenance and maintenance rules.

Reviewed captures: `.impeccable/review/desktop.png`,
`.impeccable/review/mobile.png` and `.impeccable/review/mobile-contents.png`.
The desktop capture shows a restrained paper reading surface, blue primary
action, navy heading and separate contents rail. The mobile capture preserves
the same hierarchy, comfortable gutters and collapsed contents control without
crowding the introduction. CSS retains the incumbent navy (`#0b2239`), ink
(`#13283c`), blue (`#28567f`), paper (`#fafcff`) and mist (`#f1f5f8`), with Plex
400/600 typography. Navy code blocks apply the existing material vocabulary to
a functional documentation need.

No visual identity drift was identified in the reviewed introduction captures
or stylesheet. These captures establish the entry layout, not a visual review
of every long-form section or a fresh functional test of search and copy.
