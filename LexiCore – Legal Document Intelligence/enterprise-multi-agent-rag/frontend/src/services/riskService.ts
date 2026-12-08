const API = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
export async function reviewRisk(token:string,contractId:string) { const r=await fetch(`${API}/api/v1/contracts/${contractId}/review`,{method:"POST",headers:{Authorization:`Bearer ${token}`}}); if(!r.ok) throw new Error(`Risk review failed: ${r.status}`); return r.json(); }
