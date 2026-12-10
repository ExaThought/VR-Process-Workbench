import React from 'react';
import {Icon,pretty,date} from './widgets';

export function ProjectOperations({ctx}){
  const {tasks,arts,events,b,inspect,go}=ctx;
  const bySkill=new Map(tasks.map(t=>[t.skill,t]));
  const running=tasks.filter(t=>['Running','Ready','In review'].includes(t.status));
  const blocked=tasks.filter(t=>['Blocked','Awaiting Approval','Failed'].includes(t.status));
  const docs=arts.filter(a=>a.task&&/\.(md|pdf|json|docx|txt|yaml)$/i.test(a.name));
  const generated=arts.filter(a=>a.task).length;
  const measured=events.filter(e=>Number.isFinite(e.meta.tokens));
  const probes=new Map();
  for(const e of events) if(e.type==='ToolCallCompleted'&&e.meta.operation==='tools/list')probes.set(e.summary,e.at);
  const seconds=tasks.flatMap(t=>t.history).reduce((n,h)=>n+Math.max(0,Date.parse(h.end)-Date.parse(h.start)),0)/1000;
  return <>
    <section className="panel"><div className="panelhead"><h2>Project activity</h2><button onClick={()=>go('Execution Center')}>Task queue</button></div>
      <div className="opsmetrics">{[['Available skills',b.skills.filter(s=>s.enabled&&s.registered).length],['Completed',ctx.done],
      ['Failed',tasks.filter(t=>t.status==='Failed').length],['Held tasks',blocked.length],['Generated documents',docs.length],
      ['Other generated assets',generated-docs.length],['Recorded work',Math.round(seconds)+' s'],
      ['Provider tokens',measured.length?measured.reduce((n,e)=>n+e.meta.tokens,0):'Unavailable'],['Probed endpoints',probes.size],
      ['Local hardware',b.hardware.cpu_threads+' CPU threads']].map(([k,v])=><div key={k}><small>{k}</small><b>{v}</b></div>)}</div>
      {running.slice(0,5).map(t=><button className="rowbutton" key={t.id} onClick={()=>inspect('skill',t.skill)}><Icon name="pulse"/><span>{pretty(t.skill)}</span>{t.status}</button>)}
    </section>
    <section className="panel"><div className="panelhead"><h2>Production blockers</h2><button onClick={()=>go('Approvals')}>Decisions</button></div>
      {blocked.slice(0,5).map(t=><button className="rowbutton" key={t.id} onClick={()=>inspect('skill',t.skill)}><span><b>{pretty(t.skill)}</b><small>{t.error||t.dependencies.filter(d=>!['Completed','Skipped'].includes(bySkill.get(d)?.status)).map(pretty).join(' · ')||t.status}</small></span><Icon name="chev"/></button>)}
      {!blocked.length&&<p className="inset">No blocked assignments recorded.</p>}
    </section>
    <section className="panel"><div className="panelhead"><h2>Recent artifacts</h2><button onClick={()=>go('Asset Library')}>Open library</button></div>
      {arts.slice(0,4).map(a=><button className="rowbutton" key={a.id} onClick={()=>inspect('artifact',a.id)}><Icon name="doc"/><span><b>{a.name}</b><small>{date(a.at)} · v{a.version}</small></span><Icon name="chev"/></button>)}
      {!arts.length&&<p className="inset">No registered files yet.</p>}
    </section></>
}
