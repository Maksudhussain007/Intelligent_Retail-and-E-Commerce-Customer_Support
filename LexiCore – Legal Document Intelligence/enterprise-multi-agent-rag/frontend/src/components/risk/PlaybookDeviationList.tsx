type Deviation={clause:string;position:string;reason:string};
export function PlaybookDeviationList({items}:{items:Deviation[]}){return <ul className="divide-y rounded-lg border bg-white">{items.map((x,i)=><li key={`${x.clause}-${i}`} className="p-3"><b className="text-sm">{x.clause} · {x.position}</b><p className="mt-1 text-xs text-slate-600">{x.reason}</p></li>)}</ul>}
