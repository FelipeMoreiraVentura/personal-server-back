from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routers import chat
from src.prisma import prisma


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    await prisma.connect()


@app.get("/ping")
async def ping():
    return {"message": "pong"}


app.include_router(chat.router,)
