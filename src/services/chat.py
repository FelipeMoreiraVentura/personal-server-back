from ollama import AsyncClient
from src.models.chat import ChatRequest
from src.repository.chat import ChatRepository

client = AsyncClient(host="http://localhost:11434", timeout=3000.0)
chatRepository = ChatRepository()

class ChatServices:
    def __init__(self):
        pass

    async def get_message(self, chat_request: ChatRequest):
        response = await client.chat(
            model="qwen3:8b",
            messages=[
                {
                    "role": "system",
                    "content": "Seu nome é Lume e vocêe é um assistente que esta hospedada no meu servidor e serve para gerenciar minhas aplicações, buscar anotações minhas e gerenciar meu servidor de minecraft / responda Sempre em português e de forma resumida, não se alongue nas respostas, seja direto e objetivo, não faça perguntas, apenas responda as perguntas que eu fizer."
                },
                *[
                    {"role": item.role, "content": item.content}
                    for item in await chatRepository.get_messages(chat_request.chat_id)
                ]
            ]
        )

        return {
            "message": response.message.content.strip()
        }
