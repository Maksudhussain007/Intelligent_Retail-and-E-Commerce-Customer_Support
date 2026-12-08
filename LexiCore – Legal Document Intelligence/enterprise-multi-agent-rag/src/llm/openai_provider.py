import httpx
class OpenAIProvider:
    def __init__(self, api_key: str, model: str): self.api_key, self.model = api_key, model
    async def generate(self, prompt: str, *, system: str = "") -> str:
        async with httpx.AsyncClient(timeout=45) as client:
            response = await client.post("https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={"model": self.model, "messages": ([{"role":"system","content":system}] if system else []) + [{"role":"user","content":prompt}]})
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
