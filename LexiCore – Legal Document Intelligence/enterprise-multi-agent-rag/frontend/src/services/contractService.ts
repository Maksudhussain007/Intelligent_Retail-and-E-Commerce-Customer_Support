const API = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
export async function listContracts(token: string) { const r=await fetch(`${API}/api/v1/contracts`,{headers:{Authorization:`Bearer ${token}`},cache:"no-store"}); if(!r.ok) throw new Error(`Contracts request failed: ${r.status}`); return r.json(); }
