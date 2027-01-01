from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.core.config import settings
from app.api.v1.api import api_router
import logging
import time
from sqlalchemy import text

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    logger.info("request method=%s status=%d elapsed=%.2fs", request.method, response.status_code, process_time)
    response.headers["Cache-Control"] = "no-store"
    return response

# Global exception handlers
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning("Request validation rejected")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": "Invalid request fields"},
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.error("Unhandled request failure (%s)", type(exc).__name__)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"},
    )

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
async def root():
    return {"message": "Welcome to Student Performance Hub API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    """Enhanced health check with service status"""
    from app.api import deps
    
    health_status = {
        "status": "healthy",
        "environment": settings.ENVIRONMENT,
        "services": {
            "api": "up",
            "database": "unknown",
            "redis": "unknown",
        }
    }
    
    # Check database
    try:
        async for db in deps.get_db():
            await db.execute(text("SELECT 1"))
            health_status["services"]["database"] = "up"
            break
    except Exception as e:
        logger.error("Database health check failed (%s)", type(e).__name__)
        health_status["services"]["database"] = "down"
        health_status["status"] = "degraded"
    
    return JSONResponse(status_code=200 if health_status["status"] == "healthy" else 503, content=health_status)
