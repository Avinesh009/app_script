from fastapi import APIRouter, Depends, HTTPException, Request
from app.services.scraper import fetch_market_data
from app.services.ai_service import analyze_with_gemini
from app.services.report import generate_report
from app.core.security import verify_token
from app.core.rate_limiter import limiter
from app.core.security import create_token

router = APIRouter()

def auth_dependency(request: Request):
    token = request.headers.get("Authorization")
    if not token:
        raise HTTPException(status_code=401, detail="Missing token")

    user = verify_token(token.replace("Bearer ", ""))
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    return user

@router.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(sector: str, request: Request, user=Depends(auth_dependency)):
    
    if not sector.isalpha():
        raise HTTPException(status_code=400, detail="Invalid sector")

    data = await fetch_market_data(sector)
    ai_analysis = await analyze_with_gemini(sector, data)
    report = generate_report(sector, ai_analysis)

    return {"report": report}



@router.post("/login")
def login():
    token = create_token("user1")
    return {"access_token": token}