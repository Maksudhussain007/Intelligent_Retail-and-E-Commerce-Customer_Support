import type {ReactNode} from 'react';
export function ClauseViewer({number,type,text,children}:{number:string;type:string;text:string;children?:ReactNode}){return <article className="rounded-xl border bg-white p-4"><div className="text-xs font-semibold uppercase text-teal-700">{number} · {type}</div><p className="mt-2 whitespace-pre-wrap text-sm leading-6">{text}</p>{children}</article>}
