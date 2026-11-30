from fastapi import APIRouter
from src.controller.chat import ChatController
from src.models.chat import ChatRequest

router = APIRouter(
    prefix="/chat",
    tags=["chat"]
)

ChatController = ChatController()

@router.post("/message")
async def get_message(chat_request: ChatRequest):
    return await ChatController.get_message(chat_request)

@router.post("/")
async def create_chat():
    return await ChatController.create_chat()

@router.get("/")
async def get_chat():
    return await ChatController.get_chat()

@router.get("/{chat_id}/messages")
async def get_messages(chat_id: int):
    return await ChatController.get_messages(chat_id)

