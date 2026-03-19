# import httpx
# from app.core.config import GEMINI_API_KEY

# GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"

# async def analyze_with_gemini(sector: str, data: str):
#     prompt = f"""
#     Analyze Indian {sector} sector using this data:

#     {data}

#     Provide:
#     - Market overview
#     - Key trends
#     - Opportunities
#     - Risks
#     - Suggested trades

#     Format in markdown.
#     """

#     payload = {
#         "contents": [{"parts": [{"text": prompt}]}]
#     }

#     async with httpx.AsyncClient() as client:
#         res = await client.post(GEMINI_URL, json=payload)
#         result = res.json()

#         try:
#             return result["candidates"][0]["content"]["parts"][0]["text"]
#         except:
#             return "Analysis failed"


import httpx
from app.core.config import GEMINI_API_KEY

GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={GEMINI_API_KEY}"

async def analyze_with_gemini(sector: str, data: str):
    prompt = f"""
    Analyze Indian {sector} sector using this data:

    {data}

    Provide:
    - Market overview
    - Key trends
    - Opportunities
    - Risks
    - Suggested trades

    Format in markdown.
    """

    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ]
    }

    async with httpx.AsyncClient(timeout=30) as client:
        res = await client.post(GEMINI_URL, json=payload)

        print("STATUS:", res.status_code)
        print("RAW:", res.text)

        if res.status_code != 200:
            return f"Gemini API Error: {res.text}"

        result = res.json()

        try:
            return result["candidates"][0]["content"]["parts"][0]["text"]
        except Exception:
            return f"Parsing Error: {result}"