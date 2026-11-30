from src.repository.chat import ChatRepository
from src.models.chat import ChatRequest
from src.services.chat import ChatServices
from fastapi import HTTPException

chatRepository = ChatRepository()
chatServices = ChatServices()

class ChatController:
    def __init__(self):
        pass

    async def get_message(self, chat_request: ChatRequest):
        try:
            await chatRepository.add_message(chat_request.chat_id, "user", chat_request.message)
            await chatRepository.name_chat_if_empty(chat_request.chat_id, chat_request.message.strip())
            response = await chatServices.get_message(chat_request)
            await chatRepository.add_message(chat_request.chat_id, "assistant", response["message"])
            return response
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def get_chat(self):
        try:
            chat = await chatRepository.get_chat()
            return chat
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def create_chat(self):
        try:
            chat = await chatRepository.create_chat()
            return chat
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    async def get_messages(self, chat_id: int):
        try:
            return await chatRepository.get_messages(chat_id)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e)) from e
