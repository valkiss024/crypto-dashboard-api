from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from starlette.responses import HTMLResponse

from .api import api_router
from .cache import redis_client
from .tasks import start_background_tasks


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    await redis_client.connect()
    await start_background_tasks()
    yield

app = FastAPI(title="Crypto Dashboard App", version="1.0.0", lifespan=lifespan)  # Instantiate the FastAPI app

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)  # Register the API router to the FastAPI app

templates = Jinja2Templates(directory="app/templates")
# Add a default root endpoint with metadata about the submission
@app.get("/")
def read_root():
    return {"Message": "Welcome to the Crypto Currency Dashboard App", "Created by": "Valentin Kiss",
            "Date": "03/10/2025"}

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})
