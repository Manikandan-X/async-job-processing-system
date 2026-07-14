import logging
import asyncio

from app.websocket.subscriber import start_redis_subscriber

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from fastapi.middleware.cors import CORSMiddleware
from app.core.rate_limiter import limiter

from app.core.config import settings
from app.core.logging_config import setup_logging
from app.routes.dashboard_routes import router as dashboard_router
from app.routes.job_routes import router as job_router
from app.routes.retry_log_routes import router as retry_log_router
from app.routes.dead_letter_routes import router as dead_letter_router
from app.routes.websocket_routes import router as websocket_router

async def rate_limit_handler(
    request: Request,
    exc: Exception,
):
    return JSONResponse(
        status_code=429,
        content={
            "detail": "Rate limit exceeded. Please try again later."
        },
    )

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.APP_NAME)

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    rate_limit_handler,
)

app.add_middleware(SlowAPIMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(job_router)
app.include_router(dashboard_router)
app.include_router(retry_log_router)
app.include_router(dead_letter_router)
app.include_router(websocket_router)

@app.on_event("startup")
async def startup_event():
    logger.info("FastAPI application started")

    asyncio.create_task(start_redis_subscriber())


@app.get("/")
def root():
    return {"message": "Async Job Processing System backend is running"}


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled exception | path=%s | error=%s", request.url.path, str(exc))
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )
    
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info("Request started | method=%s | path=%s", request.method, request.url.path)
    response = await call_next(request)
    logger.info(
        "Request completed | method=%s | path=%s | status_code=%s",
        request.method,
        request.url.path,
        response.status_code,
    )
    return response