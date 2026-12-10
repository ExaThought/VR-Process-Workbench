import React from 'react';
import {pretty} from './widgets';

export function ProductionFlow({project,visible,onInspect,replay,transform}){
  if(!project)return null;
  const nodes=[],edges=[],points=new Map(),laneCounts=[0,0,0,0];
  const until=project.events.filter(e=>replay==null||e.id<=replay);
  const at=replay==null?null:until.at(-1)?.at||'';
  const shownTasks=project.tasks.filter(t=>(at==null||t.created<=at)&&visible(t.skill));
  const chosen=new Set(shownTasks.map(t=>t.id));
  const add=(key,label,type,id,lane,kind)=>{
    if(points.has(key))return;
    const node={key,label,type,id,x:32+lane*164,y:42+laneCounts[lane]++*44,kind};
    nodes.push(node);points.set(key,node);
  };
  for(const a of project.artifacts){
    if(at!=null&&a.at>at)continue;
    if(a.task&&!chosen.has(a.task))continue;
    add(a.id,a.name,'artifact',a.id,a.task?2:0,a.task?'OUTPUT':'SOURCE');
    if(a.task)edges.push([a.task,a.id]);
  }
  for(const t of shownTasks){
    add(t.id,pretty(t.skill),'skill',t.skill,1,'TASK · S'+String(t.stage).padStart(2,'0'));
    const loaded=at==null?t.inputs:until.filter(e=>e.task===t.id&&e.type==='InputLoaded').map(e=>e.artifact);
    loaded.forEach(a=>edges.push([a,t.id]));
    for(const n of t.dependencies)edges.push([project.tasks.find(v=>v.skill===n)?.id,t.id]);
  }
  for(const r of project.records){
    if(r.kind!=='approvals'||(at!=null&&r.at>at))continue;
    const key='approval:'+r.id;
    add(key,r.id,'record','approvals|'+r.id,3,'APPROVAL');
    shownTasks.filter(t=>t.stage===r.data.stage).forEach(t=>edges.push([key,t.id]));
  }
  for(const e of until){
    if(!chosen.has(e.task))continue;
    if(!['ValidationStarted','ValidationCompleted','ToolCallStarted','ToolCallCompleted','ToolCallFailed','TaskRetried','TaskFailed'].includes(e.type))continue;
    add('event'+e.id,e.type,'event',e.id,3,e.type.includes('Tool')?'TOOL':'REVIEW / HISTORY');
    edges.push(e.type==='TaskRetried'?['event'+e.id,e.task]:[e.task,'event'+e.id]);
  }
  const h=Math.max(265,Math.max(...laneCounts)*44+60);
  const scale=Math.min(1,265/h);
  return <g transform={transform}><g transform={'translate('+(340-340*scale)+' 8) scale('+scale+')'}>
    {edges.map(([a,b],i)=>{let from=points.get(a),to=points.get(b);if(!from||!to)return null;
      const x=from.x+125,y=from.y+11;
      return <path key={i} d={'M'+x+' '+y+' C'+(x+27)+' '+y+' '+(to.x-27)+' '+(to.y+11)+' '+to.x+' '+(to.y+11)} fill="none" stroke="#4e8787" opacity=".55"/>})}
    {nodes.map(n=><g role="button" tabIndex={0} data-node={n.key} aria-label={n.kind+' '+n.label} key={n.key}
      onClick={()=>onInspect(n.type,n.id)} onKeyDown={e=>{if(e.key==='Enter')onInspect(n.type,n.id)}}>
      <title>{n.label}</title><rect x={n.x} y={n.y-4} width="125" height="31" rx="4" fill="#14242c" stroke={n.type==='skill'?'#518d86':'#485467'}/>
      <text x={n.x+6} y={n.y+6} fill="#9eb7c7" fontSize="7" letterSpacing="1">{n.kind}</text>
      <text x={n.x+6} y={n.y+20} fill="#e4f1ed" fontSize="9">{n.label.length>22?n.label.slice(0,21)+'…':n.label}</text></g>)}
  </g></g>
}
