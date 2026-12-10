import React,{useEffect,useRef,useState} from 'react';

export function ModelPreview({src}){
  const host=useRef(null),[message,setMessage]=useState('Loading model…');
  useEffect(()=>{
    const controller=new AbortController();
    import('/model.js').then(({mountModel})=>mountModel(host.current,src,controller.signal))
      .then(()=>{if(!controller.signal.aborted)setMessage('Drag to orbit · Scroll to zoom')})
      .catch(e=>{if(!controller.signal.aborted)setMessage(e.message)});
    return ()=>controller.abort();
  },[src]);
  return <div><div ref={host}/><small role="status">{message}</small></div>
}

export function PackageFiles({name,version,files}){
  const [preview,P]=useState('');
  useEffect(()=>P(''),[name,version]);
  async function read(path){
    const query=new URLSearchParams({name,version,path});
    const r=await fetch('/api/skill-file?'+query);
    const body=await r.json(); P(r.ok?body.text:body.error);
  }
  return <details><summary>Package contents ({files.length})</summary>
    <div className="actiongrid">{files.map(f=><button key={f} type="button" onClick={()=>read(f).catch(e=>P(e.message))}>{f}</button>)}</div>
    {preview&&<pre>{preview}</pre>}</details>
}

export function SkillMetrics({ctx,skill}){
  const events=ctx.events.filter(e=>e.skill===skill);
  const segments=ctx.tasks.find(t=>t.skill===skill)?.history||[];
  const measured=events.filter(e=>Number.isFinite(e.meta.tokens));
  const seconds=segments.reduce((n,h)=>n+Date.parse(h.end)-Date.parse(h.start),0)/1000;
  return <details><summary>Project execution history ({events.length})</summary>
    <p>{events.filter(e=>e.type==='TaskCompleted').length} accepted · {events.filter(e=>e.type==='TaskFailed').length} failed</p>
    <p>Mean working interval {segments.length?Math.round(seconds/segments.length)+' s':'unavailable'}</p>
    <p>Provider tokens {measured.length?measured.reduce((n,e)=>n+e.meta.tokens,0):'unavailable'}</p>
    {events.slice().reverse().map(e=><button type="button" className="rowbutton" key={e.id} onClick={()=>ctx.inspect('event',e.id)}>{e.type}</button>)}
  </details>
}
export function StageSummary({ctx,stage}){
  const rows=ctx.tasks.filter(t=>t.stage===stage);
  if(!rows.length)return <p>No work assigned for this stage.</p>;
  const arts=new Set(rows.flatMap(t=>t.outputs));
  const secs=rows.flatMap(t=>t.history).reduce((n,h)=>n+Date.parse(h.end)-Date.parse(h.start),0)/1000;
  return <details open><summary>Assigned work and evidence</summary>
    <p>{[...new Set(rows.map(t=>t.objective))].join(' · ')}</p>
    <p>{rows.filter(t=>t.status==='Completed').length}/{rows.length} accepted · {Math.round(secs)} s recorded</p>
    {rows.map(t=><details key={t.id}><summary>{t.skill} · {t.status}</summary>
      <p>Required outputs · {t.required_outputs.join(' · ')}</p><p>Dependencies · {t.dependencies.join(', ')||'Independent assignment'}</p>
      <p>Review · {t.review||'Pending'}</p>{t.error&&<p>{t.error}</p>}
      {t.inputs.map(id=><button type="button" className="chip" key={id} onClick={()=>ctx.inspect('artifact',id)}>{ctx.arts.find(a=>a.id===id)?.name}</button>)}
    </details>)}
    {ctx.arts.filter(a=>arts.has(a.id)).map(a=><button className="chip" key={a.id} onClick={()=>ctx.inspect('artifact',a.id)}>{a.name}</button>)}
  </details>
}
