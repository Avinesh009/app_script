from fastapi import FastAPI
from app.routes.analyze import router
from app.core.rate_limiter import limiter
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

app = FastAPI(title="Market Analyzer API")

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, lambda r, e: None)
app.add_middleware(SlowAPIMiddleware)

app.include_router(router)