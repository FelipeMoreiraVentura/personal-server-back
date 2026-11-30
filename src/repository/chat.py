from fastapi import HTTPException
from src.prisma import prisma

class ChatRepository:
    async def get_chat(self):
        try:
            return await prisma.chat.find_many(
                order={"created_at": "desc"},
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e)) from e

    async def create_chat(self):
        try:
            return await prisma.chat.create(data={})
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e)) from e

    async def get_messages(self, chat_id: int):
        try:
            return await prisma.message.find_many(
                where={"chat_id": chat_id},
                order={"created_at": "asc"},
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e)) from e

    async def add_message(self, chat_id: int, role: str, content: str):
        try:
            return await prisma.message.create(
                data={"chat_id": chat_id, "role": role, "content": content}
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e)) from e

    async def name_chat_if_empty(self, chat_id: int, name: str):
        if not name.strip():
            return None
        try:
            return await prisma.chat.update_many(
                where={"id": chat_id, "named": None},
                data={"named": name[:48]},
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e)) from e
