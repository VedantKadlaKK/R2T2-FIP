from fastapi import FastAPI, Request
from sqlalchemy import text
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import Limiter

from slowapi.util import get_remote_address

from slowapi.errors import RateLimitExceeded

from slowapi.middleware import SlowAPIMiddleware

import traceback

import time

from app.models.user import User
from app.core.logger import app_logger
from app.core.limiter import limiter

from app.database import engine, Base

from app.models.account import Account
from app.models.transaction import Transaction
from app.routes.demo_routes import (
    router as demo_router
)
from app.routes.account_routes import router as account_router
from app.routes.transaction_routes import router as transaction_router
from app.routes.auth_routes import (
    router as auth_router
)



# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="R2T2-FIP",
    description="Real-Time Financial Risk & Transaction Intelligence Platform",
    version="1.0.0"
)


app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(account_router)
app.include_router(transaction_router)
app.include_router(auth_router)
app.include_router(demo_router)

# Request logging middleware
@app.middleware("http")
async def log_requests(
    request: Request,
    call_next
):

    start_time = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time

    log_message = (
        f"{request.method} "
        f"{request.url.path} "
        f"Status: {response.status_code} "
        f"Duration: {process_time:.4f}s"
    )

    app_logger.info(log_message)

    return response


@app.exception_handler(Exception)
async def global_exception_handler(
    request,
    exc
):

    traceback.print_exc()

    return JSONResponse(
        status_code=500,
        content={
            "message":
                "Internal server error",
            "detail":
                str(exc)
        }
    )


# Root endpoint
@app.get("/")
def root():
    return {
        "message": "R2T2-FIP Backend Running Successfully"
    }


# Database health check
@app.get("/health/db")
def check_database():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "database": "connected"
        }

    except Exception as e:
        return {
            "database": "failed",
            "error": str(e)
        }
