import React,{useState,useRef,useMemo,useEffect} from 'react';
import {ProductionFlow} from './flow';
import {Icon,Button,pretty} from './widgets';

const anchors=[[-.48,-.65],[-.72,-.31],[-.28,-.29],[-.8,.09],[-.38,.14],[-.55,.58],[-.18,.69],[.38,-.66],[.7,-.34],[.3,-.18],[.73,.12],[.29,.35],[.53,.64]];
const colors=['#68deca','#72e4c6','#55c8bd','#63dbd1','#60cabf','#87dfce','#7eccd8','#8b97ff','#b2a0f8','#9994f1','#a88cec','#a68cf4','#938aea'];
export const statuses={Registered:'#91a1b1',Pending:'#8996ab',Ready:'#82baff',Queued:'#be9bff',Running:'#42eddb',Completed:'#68dea0',Failed:'#ff808a',Blocked:'#e9ac66','Awaiting Approval':'#ebce77',Skipped:'#65727e',Retrying:'#f2aa60',Cancelled:'#bb8e99',Paused:'#c4ac80','In review':'#b1a3ff'};
const glyph={Running:'▶',Completed:'✓',Failed:'×',Blocked:'!',Ready:'›',Paused:'Ⅱ','Awaiting Approval':'?',Skipped:'–','In review':'◇',Cancelled:'×'};
const hash=(a,b)=>{let x=Math.sin(a*127.1+b*311.7)*43758.5453;return x-Math.floor(x)};
function cortex(side){
 const out=[];
 // Anatomical contour lines are a static backdrop, independent of the dependency links.
 for(let i=0;i<67;i++){
  const r=.05+i/70;
  let path='';
  for(let j=0;j<=165;j++){
   let a=j/165*Math.PI*2;
   const wave=.036*Math.sin(7*a+2.8*r)+.022*Math.cos(12*a-3*r)+.018*Math.sin(17*a);
   let u=Math.cos(a)*(1+wave),v=Math.sin(a)*(1+wave);
   let x=340+side*(51+65*r*u+13*v*r+3.4*Math.sin(7*v+3*r)*r);
   let y=142+113*r*v-9*r*u+6*Math.sin(u*7+r*4)*r;
   // The longitudinal fissure divides the two hemispheres.
   x=340+side*Math.max(3+2*Math.sin(y/12),side*(x-340));
   path+=(j?'L':'M')+x.toFixed(1)+' '+y.toFixed(1);
  }
  out.push(<path key={i} d={path+'Z'} fill="none" stroke={side<0?'#49e6cc':'#ae94ff'} strokeWidth={i%6===0?.9:.58} opacity={.11+.27*r} strokeDasharray={i%4===0?'1 2':undefined}/>);
 }
 return out;
}
const anatomy=[...cortex(-1).map((n,i)=><g key={'l'+i}>{n}</g>),...cortex(1).map((n,i)=><g key={'r'+i}>{n}</g>)];
function layout(skills,mode,collapsed){
 const grouped=Object.groupBy(skills,s=>s.stage),out={};
 Object.entries(grouped).forEach(([stage,rows],group)=>{
   let [ax,ay]=anchors[group%anchors.length];let cx=340+ax*126,cy=140+ay*135;
   rows.forEach((s,i)=>{
    const a=i*2.39996+.35*group,rad=rows.length===1?0:Math.sqrt((i+.25)/rows.length);
    if(mode==='Graph'){cx=50+(group%7)*95;cy=40+Math.floor(group/7)*134;}
    out[s.name]={x:mode==='Graph'?cx+(i%3)*15:cx+Math.cos(a)*rad*21,y:mode==='Graph'?cy+Math.floor(i/3)*19:cy+Math.sin(a)*rad*19,
     stage:s.stage,color:colors[group%13],hidden:collapsed.includes(s.stage)&&i>0};
   });
 });return out;
}
export function Brain({skills,stages,project,onSelect,onInspect,active,large=false,expand,taskState,replay,onReplay}){
 const [mode,M]=useState('Brain'),[zoom,Z]=useState(1),[pan,P]=useState([0,0]),[filter,F]=useState('All nodes'),[scope,S]=useState('Dependencies'),[search,Q]=useState(''),[collapsed,C]=useState([]),[menu,U]=useState(false),[dim,D]=useState(false),[rotation,R]=useState(0);
 const frame=useRef(null),drag=useRef(null);const points=useMemo(()=>layout(skills,mode,collapsed),[skills,mode,collapsed]);
 const tasks=Object.fromEntries((project?.tasks||[]).map(t=>[t.skill,t])),history=project?.events||[];
 const upstream=n=>tasks[n]?.dependencies||skills.find(s=>s.name===n)?.dependencies||[];
 const neighbors=new Set([active]);if(active){if(scope==='Downstream') {for(let i=0;i<skills.length;i++)for(const s of skills)if(upstream(s.name).some(k=>neighbors.has(k)))neighbors.add(s.name)}else{const visit=n=>upstream(n).forEach(k=>{if(!neighbors.has(k)){neighbors.add(k);visit(k)}});visit(active)}}
 const longest=useMemo(()=>{const memo={},vis=new Set();function path(n){if(memo[n])return memo[n];if(vis.has(n))return [];vis.add(n);let p=[];for(const k of upstream(n)){const q=path(k);if(q.length>p.length)p=q}vis.delete(n);return memo[n]=[...p,n]}const names=project?Object.keys(tasks):skills.map(s=>s.name);return new Set(names.reduce((a,n)=>{let p=path(n);return p.length>a.length?p:a},[]))},[skills,project?.tasks]);
 const transfer=history.filter(e=>e.type==='ArtifactTransferred'&&(replay==null||e.id<=replay));
 const recent=transfer.at(-1);
 const displayed=s=>!points[s.name].hidden&&(!search||pretty(s.name).toLowerCase().includes(search.toLowerCase()))&&
 (filter==='All nodes'||(taskState(s.name)===filter))&&(scope!=='Critical path'||longest.has(s.name));
 const selected=skills.find(s=>s.name===active);
 function reset(){Z(1);P([0,0]);R(0)}
 function pointer(e){if(e.target.closest('[data-node]'))return;drag.current=[e.clientX,e.clientY,...pan,rotation];e.currentTarget.setPointerCapture(e.pointerId)}
 function move(e){if(!drag.current)return;const [x,y,px,py,r]=drag.current;const scale=680/e.currentTarget.getBoundingClientRect().width;if(dim)R(r+(e.clientX-x)*.01);else P([px+(e.clientX-x)*scale,py+(e.clientY-y)*scale]);}
 function projectPoint(p){return dim?{...p,x:340+(p.x-340)*Math.cos(rotation)+Math.sin(rotation)*Math.sqrt(Math.max(0,1-((p.x-340)/140)**2-((p.y-140)/140)**2))*60}:p}
 return <section className={'panel atlas '+(large?'large':'')} ref={frame}>
 <div className="panelhead"><div><div className="eyebrow"><i className="tinyline"/> NETWORK TOPOLOGY</div><h2>Neural atlas</h2></div><div className="segments">{['Brain','Graph'].map(v=><button key={v} className={mode===v?'on':''} onClick={()=>{M(v);reset()}}><Icon name={v==='Brain'?'brain':'network'}/>{v}</button>)}</div></div>
 <div className="map" onDoubleClick={reset}>
 <div className="mapmeta"><i className="dot mint"/> {dim?'DEPTH VIEW':'TOPOLOGY VIEW'} <span>/</span> {replay!=null?'REPLAY':'LIVE STATE'}</div>
 <div className="maptools"><Button icon="filter" title="Graph filters" onClick={()=>U(!menu)}/><Button icon="expand" title="Fullscreen" onClick={()=>document.fullscreenElement?document.exitFullscreen():frame.current.requestFullscreen()}/></div>
 {menu&&<div className="mapmenu"><label>Find a node<input autoFocus value={search} onChange={e=>Q(e.target.value)}/></label><label>State<select value={filter} onChange={e=>F(e.target.value)}>{['All nodes',...Object.keys(statuses)].map(v=><option key={v}>{v}</option>)}</select></label><label>Connections<select value={scope} onChange={e=>S(e.target.value)}>{['Dependencies','Upstream','Downstream','Critical path','Artifact flow'].map(v=><option key={v}>{v}</option>)}</select></label><label>Region<select value="" onChange={e=>{let n=Number(e.target.value);C(collapsed.includes(n)?collapsed.filter(x=>x!==n):[...collapsed,n])}}><option value="">Collapse or expand</option>{stages.map(s=><option key={s.stage} value={s.stage}>{collapsed.includes(s.stage)?'+':'−'} {s.title}</option>)}</select></label><button onClick={()=>{D(!dim);M('Brain');U(false)}}>{dim?'Flat projection':'Depth projection'}</button></div>}
 <svg className="atlas-svg" viewBox="0 0 680 285" aria-label="Interactive neural map of production skills" onPointerDown={pointer} onPointerMove={move} onPointerUp={()=>drag.current=null} onPointerCancel={()=>drag.current=null} onWheel={e=>Z(Math.max(.65,Math.min(3,zoom-(e.deltaY*.001))))}>
 <defs><pattern id="grid" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".64" fill="#60838e" opacity=".36"/></pattern><radialGradient id="aura"><stop stopColor="#236561" stopOpacity=".22"/><stop offset="1" stopColor="#102024" stopOpacity="0"/></radialGradient></defs><rect width="680" height="285" fill="url(#grid)"/><ellipse cx="340" cy="142" rx="215" ry="140" fill="url(#aura)"/>
 <g transform={'translate('+pan[0]+' '+pan[1]+') translate(340 142) scale('+zoom+') translate(-340 -142)'}>
 {mode==='Brain'&&<g aria-hidden="true">{!dim&&anatomy}<ellipse cx="340" cy="146" rx="179" ry="94" fill="none" stroke="#6d9c9a" opacity=".18" strokeDasharray="3 5" transform="rotate(-15 340 146)"/><g stroke="#577473" strokeWidth=".7" fill="none"><path d="M207 87h-36l-12-14h-41 M454 183h40l17 15h43"/></g><g fill="#7c9a9c" fontSize="8" letterSpacing="1.5" fontFamily="monospace"><text x="112" y="65">CREATIVE REGIONS</text><text x="508" y="211">PRODUCTION REGIONS</text></g></g>}
 {mode==='Brain'&&skills.flatMap(s=>upstream(s.name).map(d=>{let a=points[d],b=points[s.name];if(!a||!b||a.hidden||b.hidden)return null;const ev=transfer.findLast(x=>x.skill===s.name&&x.meta.source===d);
 if(scope==='Artifact flow'&&!ev)return null;if(!displayed(s))return null;
 let lit=active&&(active===s.name||active===d),pulse=!document.body.classList.contains('still')&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches&&ev&&recent?.id===ev.id&&(replay===ev.id||Date.now()-Date.parse(ev.at)<3000);a=projectPoint(a);b=projectPoint(b);
 return <g key={d+s.name}><line x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={pulse?'#fff':lit?'#9de8dc':b.color} opacity={pulse||lit?.9:.17} strokeWidth={lit?1.15:.6}/>{pulse&&<circle r="2" fill="#fff"><animateMotion dur="1.2s" repeatCount="2" path={'M'+a.x+' '+a.y+'L'+b.x+' '+b.y}/><title>{project?.artifacts.find(a=>a.id===ev.artifact)?.name||ev.artifact}</title></circle>}</g>}))}
 {mode==='Brain'&&skills.filter(displayed).map(s=>{let p=projectPoint(points[s.name]);let status=taskState(s.name),c=status==='Registered'?p.color:statuses[status],act=active===s.name;
 return <g key={s.name} data-node={s.name} tabIndex="0" role="button" aria-label={pretty(s.name)+', '+status} onKeyDown={e=>{if(e.key==='Enter')onSelect(s.name)}} onClick={()=>onSelect(s.name)} transform={'translate('+p.x+' '+p.y+')'} opacity={active&&['Upstream','Downstream'].includes(scope)&&!neighbors.has(s.name)?.15:1}>
 <title>{pretty(s.name)} · {status}</title><circle r="7" fill="transparent"/><circle r={act?8:4.3} fill={c} opacity=".15"/><circle r={act?4:2.35} fill={c} stroke={act?'#fff':c} strokeWidth=".7"/>{glyph[status]&&<text x="4" y="-3" fontSize="7" fill="white">{glyph[status]}</text>}</g>})}
 {mode==='Brain'&&<g><path d="m340 129 12 13-12 13-12-13z" fill="#11332f" stroke="#88f5e4"/><path d="m340 135 6 7-6 7-6-7z" fill="#83f7e3"/><title>Production coordination core</title></g>}
 {mode==='Graph'&&<ProductionFlow project={project} visible={name=>{const s=skills.find(k=>k.name===name);return s&&displayed(s)}} onInspect={onInspect} replay={replay}/>}</g></svg>
 <div className="zoom"><button aria-label="Zoom out" onClick={()=>Z(Math.max(.65,zoom-.15))}>−</button><button onClick={reset} title="Fit to view">{Math.round(zoom*100)}%</button><button aria-label="Zoom in" onClick={()=>Z(Math.min(3,zoom+.15))}>+</button></div></div>
 <div className="atlasfoot"><span><i className="dot mint"/> {skills.filter(s=>s.registered).length} skills</span><span><i className="dot purple"/> {stages.length} regions</span>{selected?<span>{pretty(selected.name)}</span>:<span className="quiet">Select a node to inspect</span>}{expand&&<button onClick={expand} title="Open Neural Brain"><Icon name="arrow"/></button>}</div></section>
}
