import httpx

async def fetch_market_data(sector: str):
    url = f"https://duckduckgo.com/?q={sector}+india+market+news&format=json"
    
    async with httpx.AsyncClient() as client:
        try:
            res = await client.get(url)
            return res.text[:2000]  # trim for LLM
        except Exception:
            return "No data found"