const API = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
export function token(){ if(typeof window==='undefined') return ''; return localStorage.getItem('lexicore_token')||''; }
export async function request<T>(path:string, init:RequestInit={}):Promise<T>{
 const headers=new Headers(init.headers); if(token()) headers.set('Authorization',`Bearer ${token()}`);
 if(init.body && !(init.body instanceof FormData)) headers.set('Content-Type','application/json');
 const res=await fetch(`${API}${path}`,{...init,headers}); if(!res.ok) throw new Error((await res.text())||`Request failed (${res.status})`); return res.json();
}
