from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from api import api_router
templates = Jinja2Templates(directory="templates")
app = FastAPI()

app.include_router(api_router)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)