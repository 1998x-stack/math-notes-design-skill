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
 if(b.bottom>f.top+1)errors.push('content overlaps footer');
 const elems=[...c.querySelectorAll('.content > *')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.getBoundingClientRect()).sort((a,b)=>a.top-b.top);
 for(let j=1;j<elems.length;j++)if(elems[j].top<elems[j-1].bottom-2)errors.push('overlapping content sections');
 const maxGap=Math.max(0,...elems.slice(1).map((q,j)=>q.top-elems[j].bottom));if(maxGap>190)warnings.push('large inter-section gap; inspect optical balance');
 return {page:i+1,layout:c.dataset.layout,theme:c.dataset.theme,errors:[...new Set(errors)],warnings:[...new Set(warnings)],maxGap:Math.round(maxGap)};
})'''
