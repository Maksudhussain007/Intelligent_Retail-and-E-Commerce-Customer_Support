import httpx
class OllamaProvider:
    def __init__(self, base_url: str, model: str = "llama3.1"): self.base_url, self.model = base_url.rstrip("/"), model
    async def generate(self, prompt: str, *, system: str = "") -> str:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(f"{self.base_url}/api/chat", json={"model":self.model,"stream":False,"messages":([{"role":"system","content":system}] if system else []) + [{"role":"user","content":prompt}]})
            response.raise_for_status()
            return response.json()["message"]["content"]
