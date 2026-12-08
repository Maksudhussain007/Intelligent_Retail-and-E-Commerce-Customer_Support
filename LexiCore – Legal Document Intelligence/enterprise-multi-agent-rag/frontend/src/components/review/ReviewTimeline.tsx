type Event={id:string;label:string;actor:string;timestamp:string};
export function ReviewTimeline({events}:{events:Event[]}){return <ol className="space-y-3 border-l pl-4">{events.map(e=><li key={e.id}><b className="text-sm">{e.label}</b><p className="text-xs text-slate-500">{e.actor} · {e.timestamp}</p></li>)}</ol>}
