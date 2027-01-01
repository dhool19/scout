from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.routes import router as main_router

app = FastAPI(title="Scout API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(main_router)


@app.get("/")
def home():
    return {"message": "scout backend is running"}
