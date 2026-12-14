'use strict';
const {test}=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const {JSDOM}=require('jsdom');const path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'../documentation/index.html'),'utf8');
const script=fs.readFileSync(path.join(__dirname,'../documentation/documentation.js'),'utf8');
function page(){const dom=new JSDOM(html,{url:'https://estavo-brokers.com/documentation/',runScripts:'outside-only'});dom.window.matchMedia=()=>({matches:false});dom.window.eval(script);return dom;}
test('partner documentation never instructs readers to use Estavo staff tools',()=>{
 const source=JSON.stringify(require('../tools/documentation/content.json'));
 for(const text of [source,html]) assert.doesNotMatch(text,/\badmin\b|admin diagnostics|outbound settings|internal analytics token|last-used timestamps are sampled/i);
 const dom=page();const d=dom.window.document;
 assert.match(d.querySelector('#authentication').textContent,/Coordinate key rotation with your Estavo contact/);
 assert.match(d.querySelector('#authentication').textContent,/GET \/account/);
 assert.match(d.querySelector('#inventory-push').textContent,/[Cc]onfirm .*delivery schedule/);
 assert.match(d.querySelector('#errors').textContent,/request_id/);
 dom.window.close();
});
test('documentation links resolve and references contain no live credentials',()=>{const dom=page();const d=dom.window.document;for(const a of d.querySelectorAll('a[href^="#"]'))assert.ok(d.querySelector(a.getAttribute('href').split('?')[0]),a.href);assert.equal(d.querySelectorAll('.doc-section').length,require('../tools/documentation/content.json').length);assert.equal(d.querySelector('meta[name="robots"]').content,'noindex,nofollow');for(const a of d.querySelectorAll('[download][href^="/documentation/"]'))assert.ok(fs.existsSync(path.join(__dirname,'..',a.getAttribute('href').split('?')[0])));assert.doesNotMatch(html,/phc_[A-Za-z0-9]{15,}|phx_[A-Za-z0-9]+|estavo_[a-f0-9]{64}/);assert.match(d.body.textContent,/3,600 seconds/);assert.match(d.body.textContent,/finishing_options/);assert.match(d.body.textContent,/directly to PostHog/);});
test('search finds endpoints, handles no results and renders search as text',()=>{const dom=page();const d=dom.window.document;const input=d.querySelector('#docs-search');input.value='/analytics/configuration';input.dispatchEvent(new dom.window.Event('input'));assert.ok(d.querySelectorAll('#search-results a').length>=1);assert.match(d.querySelector('#search-results').textContent,/Direct PostHog/);input.value='<img src=x onerror=alert(1)>';input.dispatchEvent(new dom.window.Event('input'));assert.equal(d.querySelector('#search-results').hidden,true);assert.match(d.querySelector('#search-status').textContent,/No matching/);input.value='';input.dispatchEvent(new dom.window.Event('input'));assert.equal(d.querySelector('#search-status').textContent,'');dom.window.close();});
test('copy controls copy exact displayed code and provide failure recovery',async()=>{const dom=page();const d=dom.window.document;let copied;Object.defineProperty(dom.window.navigator,'clipboard',{value:{writeText:async text=>{copied=text;}}});const b=d.querySelector('[data-copy]');b.click();await new Promise(r=>setImmediate(r));assert.equal(copied,d.getElementById(b.dataset.copy).textContent);assert.match(d.querySelector('#copy-status').textContent,/Example copied/);dom.window.navigator.clipboard.writeText=async()=>{throw Error('Denied');};b.click();await new Promise(r=>setImmediate(r));assert.match(d.querySelector('#copy-status').textContent,/copy it manually/);dom.window.close();});
test('downloaded API additions and resale schema are valid JSON contracts',()=>{for(const name of ['platform.openapi.json','complete.openapi.json','resale.schema.json','inventory-push.schema.json']){const data=JSON.parse(fs.readFileSync(path.join(__dirname,'../documentation/downloads',name),'utf8'));assert.ok(data.openapi||data.$schema);}const schema=JSON.parse(fs.readFileSync(path.join(__dirname,'../documentation/downloads/resale.schema.json'),'utf8'));assert.match(JSON.stringify(schema),/finishing_options/);});
test('guide stays out of the marketing navigation and sitemap',()=>{for(const file of ['index.html','en.html','sitemap.xml','tools/partials/header.html','tools/partials/footer.html']){const p=path.join(__dirname,'..',file);if(fs.existsSync(p))assert.doesNotMatch(fs.readFileSync(p,'utf8'),/href=["'][^"']*\/documentation(?:\/|["'])|<loc>[^<]*\/documentation/);}});

test('media guidance selects owned resale units, accepts custom styles and quotes EGP packages',()=>{
 const dom=page();const section=dom.window.document.querySelector('#media');const text=section.textContent;
 assert.match(text,/previously imported/);assert.doesNotMatch(text,/EGP (80|50|200|380)/);
 assert.match(text,/Coastal mixed with Japandi/);assert.match(text,/1–10 distinct/);assert.match(text,/500 characters/);
 assert.match(text,/refunded_egp/);assert.doesNotMatch(text,/one credit per|credits per input|POST \/uploads/i);
 const quotes=[...section.querySelectorAll('pre code')].map(code=>JSON.parse(code.textContent)).filter(body=>body.service);
 assert.ok(quotes.some(body=>body.unit_id===123&&body.style==='Coastal mixed with Japandi'));
 assert.ok(quotes.some(body=>body.unit_id===123&&body.styles?.length===2&&body.include_tour===true));
 for(const name of ['platform.openapi.json','complete.openapi.json']){
  const spec=JSON.parse(fs.readFileSync(path.join(__dirname,'../documentation/downloads',name),'utf8'));
  const quote=spec.components.schemas.Quote;
  assert.ok(quote.required.includes('unit_id'));assert.equal(quote.properties.asset_ids,undefined);
  assert.equal(quote.properties.style.enum,undefined);assert.equal(quote.properties.styles.maxItems,10);
  assert.equal(spec.paths['/uploads'],undefined);assert.ok(spec.components.schemas.ServiceJob.required.includes('max_amount_egp'));
 }
 dom.window.close();
});

test('master data provides reference IDs and enum codes without sandbox city rules',()=>{
 const data=JSON.parse(fs.readFileSync(path.join(__dirname,'../documentation/downloads/master-data.json'),'utf8'));
 for(const key of ['cities','areas','unit_types','amenities','developers']){
  assert.ok(data[key].length>0,key);
  for(const row of data[key])assert.equal(typeof row.id,'number');
 }
 assert.ok(data.finishing_types.includes('fully_finished'));
 assert.ok(data.project_statuses.includes('sold_out'));
 assert.deepEqual(data.resale_listing_statuses,['available','reserved','sold','off_market']);
 const dom=page();const doc=dom.window.document;
 assert.ok(doc.querySelector('#master-data'));
 assert.match(doc.querySelector('#quick-start').textContent,/first 10 projects/);
 assert.doesNotMatch(doc.body.textContent,/assigned cities|within these cities|city boundary|Primary inventory city scope|existing production accounts migrate/i);
 dom.window.close();
});

test('current contracts define responses, writes, binary downloads and required report parameters',()=>{
 const spec=JSON.parse(fs.readFileSync(path.join(__dirname,'../documentation/downloads/complete.openapi.json'),'utf8'));
 for(const [path,verbs] of Object.entries(spec.paths))for(const [verb,operation] of Object.entries(verbs)){
  if(['post','patch','put'].includes(verb))assert.ok(operation.requestBody,path);
  const response=operation.responses['201']||operation.responses['200'];assert.ok(response,path);
  assert.notDeepEqual(response.content?.['application/json']?.schema,{type:'object'},path);
 }
 for(const name of ['website_id','from','to'])assert.ok(spec.paths['/analytics/{report}'].get.parameters.find(p=>p.name===name&&p.required));
 assert.ok(spec.paths['/chatbot/conversations'].post.responses['201']);
 assert.equal(spec.paths['/proposals/{id}/pdf'].get.responses['200'].content['application/pdf'].schema.format,'binary');
 assert.ok(spec.paths['/offerings'].post.requestBody);assert.equal(spec.paths['/analytics/overview'],undefined);
 assert.deepEqual(spec,JSON.parse(fs.readFileSync(path.join(__dirname,'../documentation/downloads/platform.openapi.json'),'utf8')));
 const source=JSON.stringify(require('../tools/documentation/content.json'));
 assert.doesNotMatch(source,/ESTAVO_API_URL|Upload completion fails|10 images\/job|eight active turns globally|Required agent implementation checklist|deprecated extension aliases|repeatable-read/);
 assert.match(source,/two panorama jobs/);assert.match(source,/delivery_revision/);
 const push=JSON.parse(fs.readFileSync(path.join(__dirname,'../documentation/downloads/inventory-push.schema.json'),'utf8'));
 assert.ok(push.required.includes('delivery_revision'));assert.ok(push.required.includes('batch_id'));
 assert.ok(push.properties.projects.items.oneOf.some(s=>s.properties?.deleted?.const===true));
});


test('CRM section is searchable, linked, and follows the existing wizard and permission model',()=>{
 const dom=page();const d=dom.window.document;
 const crm=d.querySelector('#crm');assert.ok(crm);
 assert.ok(d.querySelector('nav a[href="#crm"]'));
 for(const feature of ['Lead matching','Payment comparison','Branded proposals','Resale publishing','Lead-context assistant','Follow-up tasks','Website activity timeline'])assert.match(crm.textContent,new RegExp(feature));
 assert.match(crm.textContent,/same integration account, setup ID, backend credentials and wizard/);
 assert.match(crm.textContent,/No buyer messages or outbound webhooks/);
 assert.match(crm.textContent,/visitor ID alone is not proof/);
 const search=d.querySelector('#docs-search');search.value='/crm/leads';search.dispatchEvent(new dom.window.Event('input'));
 assert.match(d.querySelector('#search-results').textContent,/CRM integration/);
 for(const code of crm.querySelectorAll('pre code'))assert.doesNotThrow(()=>JSON.parse(code.textContent));
 dom.window.close();
});
