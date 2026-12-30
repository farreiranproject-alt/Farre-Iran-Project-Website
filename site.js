'use strict';
(() => {
  function missing(img) {
    img.setAttribute('data-missing','');
    const note=img.parentElement.querySelector('.art-unavailable,.hero-art-fallback');
    if(note) note.hidden=false;
  }
  document.querySelectorAll('.art-image img,#hero-image').forEach(img=>{
    img.addEventListener('error',()=>missing(img));
    if(img.complete && !img.naturalWidth) missing(img);
  });
  const buttons=[...document.querySelectorAll('[data-filter]')];
  buttons.forEach(btn=>btn.addEventListener('click',()=>{
    const filter=btn.dataset.filter;
    buttons.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
    document.querySelectorAll('.gallery [data-era]').forEach(card=>card.hidden=filter!=='all' && card.dataset.era!==filter);
  }));
  const slides=JSON.parse(document.getElementById('hero-data').textContent);
  const img=document.getElementById('hero-image');
  const caption=document.getElementById('hero-caption');
  const link=document.getElementById('hero-source');
  const counter=document.getElementById('art-count');
  let index=0;
  function show(i){
    index=(i+slides.length)%slides.length;
    const slide=slides[index];
    img.removeAttribute('data-missing');
    document.querySelector('.hero-art-fallback').hidden=true;
    img.src=slide.img;img.alt=slide.title;caption.textContent=slide.caption;link.href=slide.url;
    counter.textContent=String(index+1).padStart(2,'0')+' / '+String(slides.length).padStart(2,'0');
  }
  document.getElementById('prev-art').addEventListener('click',()=>show(index-1));
  document.getElementById('next-art').addEventListener('click',()=>show(index+1));
})();
