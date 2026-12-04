"""Browser-level checks, independent of PNG export; heuristics, not aesthetic certification."""
AUDIT_JS = r'''() => [...document.querySelectorAll('.card')].map((c,i)=>{
 const r=c.getBoundingClientRect(), f=c.querySelector('footer').getBoundingClientRect(), b=c.querySelector('.content').getBoundingClientRect(), s=getComputedStyle(c), errors=[], warnings=[];
 const left=r.left+parseFloat(s.paddingLeft), right=r.right-parseFloat(s.paddingRight), top=b.top+parseFloat(getComputedStyle(c.querySelector('.content')).paddingTop), bottom=b.bottom-parseFloat(getComputedStyle(c.querySelector('.content')).paddingBottom);
 const bounds=(q,lo,hi)=>q.left>=lo-2&&q.right<=hi+2;
 if(r.width!==1080||r.height!==1440)errors.push('wrong dimensions');
 for(const e of c.querySelectorAll('.content > *, .block, math, h1, h2, p, figcaption, .takeaway, .eyebrow')){
  const q=e.getBoundingClientRect(), cs=getComputedStyle(e);
  if(!bounds(q,left,right)||q.bottom>bottom+2||q.top<top-2)errors.push('outside editorial frame: '+e.tagName+' '+e.textContent.slice(0,32));
  if(e.scrollWidth>e.clientWidth+3&&e.clientWidth>0)errors.push('horizontal overflow: '+e.tagName);
  if(e.scrollHeight>e.clientHeight+3&&e.clientHeight>0&&['hidden','clip','scroll','auto'].includes(cs.overflowY))errors.push('clipped vertical overflow: '+e.tagName);
  const size=parseFloat(cs.fontSize);
  if(e.matches('p,.takeaway')&&size<36)errors.push('body below 12px at 360px preview');
  if(e.matches('figcaption')&&size<30)errors.push('caption below 10px at preview');
  if(e.matches('h1')){const lines=q.height/parseFloat(cs.lineHeight), limit=c.dataset.layout==='cover'?3:2;if(lines>limit+.12)errors.push('title too many lines');}
 }
 for(const e of c.querySelectorAll('.block')){const q=e.getBoundingClientRect();for(const ch of e.children){const z=ch.getBoundingClientRect();if(!bounds(z,q.left,q.right)||z.bottom>q.bottom+2)errors.push('block child overflow: '+ch.tagName)}}
 for(const e of c.querySelectorAll('svg text')){const q=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;if(q.x<v.x-2||q.y<v.y-2||q.x+q.width>v.x+v.width+2||q.y+q.height>v.y+v.height+2)errors.push('SVG label clipped: '+e.textContent)}
 for(const svg of c.querySelectorAll('svg:has([data-figure-kind])')){
  const labels=[...svg.querySelectorAll('text')].filter(e=>e.textContent.trim()).map(e=>({text:e.textContent,b:e.getBoundingClientRect(),size:parseFloat(getComputedStyle(e).fontSize)}));
  const v=svg.viewBox.baseVal, scale=Math.min(svg.getBoundingClientRect().width/v.width,svg.getBoundingClientRect().height/v.height)/3;
  for(const p of labels)if(p.size*scale<8)warnings.push('SVG label below 8px at phone preview: '+p.text);
  for(let a=0;a<labels.length;a++)for(let j=a+1;j<labels.length;j++){
   const p=labels[a],q=labels[j],w=Math.min(p.b.right,q.b.right)-Math.max(p.b.left,q.b.left),h=Math.min(p.b.bottom,q.b.bottom)-Math.max(p.b.top,q.b.top);
   if(w>3&&h>3&&w*h>Math.min(p.b.width*p.b.height,q.b.width*q.b.height)*.25)warnings.push('SVG label collision: '+p.text+' / '+q.text);
  }
 }
 if(b.bottom>f.top+1)errors.push('content overlaps footer');
 const brand=c.querySelector('footer .brand'), pg=c.querySelector('footer .page-index'), platform=c.dataset.platform;
 if(!brand||!pg)errors.push('missing brand footer');
 else {
  const english=c.dataset.language!=='zh-CN';
  const expected={xiaohongshu:[english?'Xiaohongshu':'小红书','初高中数学','ID: 575281238'],douyin:[english?'Douyin':'抖音','上海初高中数学直通车','@emptyandbetter'],wechat:[english?'WeChat':'微信','上海初高中数学直通车','ID: emptyandbetter']}[platform];
  const actual=['.brand-platform','.brand-name','.brand-id'].map(sel=>brand.querySelector(sel)?.textContent);
  if(!expected||actual.length!==expected.length||!expected.every((x,j)=>actual[j]===x)||brand.querySelectorAll('span').length!==3)errors.push('wrong platform identity');
  const br=brand.getBoundingClientRect(), pr=pg.getBoundingClientRect();
  if(!bounds(br,left,right)||!bounds(pr,left,right)||br.right>pr.left+1||f.bottom>r.bottom-20)errors.push('footer bounds or collision');
  for(const e of brand.querySelectorAll('span')){const q=e.getBoundingClientRect();if(!bounds(q,left,right)||q.bottom>f.bottom+1||parseFloat(getComputedStyle(e).fontSize)<30)errors.push('brand readability or overflow');}
  if(br.height>parseFloat(getComputedStyle(brand).lineHeight)*2.1)errors.push('brand wraps beyond two lines');
 }
 if(c.dataset.language?.startsWith('en')&&/[\u3400-\u9fff]/.test(c.querySelector('.content').textContent))errors.push('untranslated visible Chinese content');
 const he=c.querySelector('header'), hl=he.firstElementChild.getBoundingClientRect(), hr2=he.lastElementChild.getBoundingClientRect();
 if(!bounds(hl,left,right)||!bounds(hr2,left,right)||hl.right>hr2.left+1)errors.push('header metadata overflow');

 const mode=c.dataset.mode||'editorial', purpose=c.dataset.purpose, h=c.querySelector('h1'),hr=h.getBoundingClientRect(),hs=getComputedStyle(h);
 const headlinePx180=+(parseFloat(hs.fontSize)/6).toFixed(1), headlineLines=+(hr.height/parseFloat(hs.lineHeight)).toFixed(1);
 const primary=[...c.querySelectorAll('.lead,.block p,.takeaway')].map(e=>parseFloat(getComputedStyle(e).fontSize)/3);
 const phoneBodyMin=primary.length?+Math.min(...primary).toFixed(1):null;
 if(mode!=='editorial'){
   if(phoneBodyMin!==null&&phoneBodyMin<15)errors.push('audience body below 15px at 360px');
   if(c.dataset.layout==='cover'){
    if(headlinePx180<18||headlineLines>2.12)errors.push('cover headline fails thumbnail size/line budget');
    if(hr.top<r.top+180||hr.bottom>r.bottom-180)errors.push('headline outside simulated centered square crop');
   }
   for(const e of c.querySelectorAll('header span,footer span')){const q=e.getBoundingClientRect();if(!bounds(q,left,right))errors.push('metadata overflow')}
 }
 const elems=[...c.querySelectorAll('.content > *')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.getBoundingClientRect()).sort((a,b)=>a.top-b.top);
 for(let j=1;j<elems.length;j++)if(elems[j].top<elems[j-1].bottom-2)errors.push('overlapping content sections');
 const maxGap=Math.max(0,...elems.slice(1).map((q,j)=>q.top-elems[j].bottom));if(maxGap>190)warnings.push('large inter-section gap; inspect optical balance');
 return {page:i+1,layout:c.dataset.layout,theme:c.dataset.theme,mode,purpose,headlinePx180,headlineLines,phoneBodyMin,errors:[...new Set(errors)],warnings:[...new Set(warnings)],maxGap:Math.round(maxGap)};
})'''
