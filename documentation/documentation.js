'use strict';
(() => {
 const input = document.getElementById('docs-search');
 const results = document.getElementById('search-results');
 const status = document.getElementById('search-status');
 const sections = [...document.querySelectorAll('.doc-section')].map(el => ({id:el.id,title:el.querySelector('h2').textContent,text:el.textContent.replace(/\s+/g,' ')}));
 input.addEventListener('input', () => {
  const q=input.value.trim().toLowerCase(); results.replaceChildren();
  if(!q){results.hidden=true;status.textContent='';return;}
  const hits=sections.filter(s=>s.text.toLowerCase().includes(q));
  status.textContent=hits.length ? `${hits.length} matching ${hits.length===1?'section':'sections'}.` : 'No matching sections. Try a service name or endpoint.';
  results.hidden=!hits.length;
  for(const s of hits){const li=document.createElement('li');const a=document.createElement('a');a.href=`#${s.id}`;a.textContent=s.title;const small=document.createElement('small');const at=s.text.toLowerCase().indexOf(q);small.textContent=`${at>55?'…':''}${s.text.slice(Math.max(0,at-55),at+100)}…`;a.append(small);li.append(a);results.append(li);}
 });
 let timer;
 document.querySelectorAll('[data-copy]').forEach(button=>button.addEventListener('click',async()=>{
  const feedback=document.getElementById('copy-status');
  try{await navigator.clipboard.writeText(document.getElementById(button.dataset.copy).textContent);feedback.textContent='Example copied. Replace placeholders before use.';button.textContent='Copied';setTimeout(()=>{button.textContent='Copy';},1800);}
  catch{feedback.textContent='Copy unavailable. Select the example and copy it manually.';}
  clearTimeout(timer);timer=setTimeout(()=>{feedback.textContent='';},5000);
 }));
 const contents=document.getElementById('contents');if(matchMedia('(max-width:760px)').matches)contents.open=false;
 document.querySelectorAll('.sidebar nav a').forEach(a=>a.addEventListener('click',()=>{if(matchMedia('(max-width:760px)').matches)contents.open=false;}));
 if('IntersectionObserver' in window){const observer=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting){document.querySelectorAll('.sidebar a').forEach(a=>a.removeAttribute('aria-current'));document.querySelector(`.sidebar a[href="#${e.target.id}"]`)?.setAttribute('aria-current','location');}},{rootMargin:'-90px 0px -65% 0px'});document.querySelectorAll('.doc-section').forEach(el=>observer.observe(el));}
})();
