# from fastapi import FastAPI
# import requests

# app = FastAPI()


# LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"
# # Вместо "local-model" вставь точное имя из LM Studio
# MODEL_NAME = "mistral-7b-instruct-v0.2"



# PREDEFINED_QUESTION = (
#     "Ты опытный backend разработчик. "
#     "Объясни простыми словами, что такое REST API."
# )

# @app.get("/ask")
# def ask_model():
#     payload = {
#         "model": MODEL_NAME,
#         "messages": [
#             {"role": "system", "content": "Ты полезный ассистент."},
#             {"role": "user", "content": PREDEFINED_QUESTION}
#         ],
#         "temperature": 0.7
#     }

#     response = requests.post(LM_STUDIO_URL, json=payload)
#     response.raise_for_status()

#     data = response.json()
#     answer = data["choices"][0]["message"]["content"]

#     return {
#         "question": PREDEFINED_QUESTION,
#         "answer": answer
#     } 

from fastapi import FastAPI, HTTPException
import requests
import json

app = FastAPI()

# Настройки подключения
# Убедись, что в LM Studio нажат "Start Server" и порт совпадает
LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"

# Для LM Studio имя модели часто можно оставить любым, 
# но если летит ошибка 400, впиши сюда ID из правой колонки сервера LM Studio
MODEL_NAME = "mistral-7b-instruct-v0.2" 

PREDEFINED_QUESTION = (
    "Что такое нейронные сети? Объясни простыми словами."
)

@app.get("/")
def home():
    return {"message": "FastAPI запущен. Перейди на /ask для теста нейронки."}

@app.get("/ask")
def ask_model():
    # Мы убрали роль 'system' и добавили инструкцию прямо в запрос пользователя
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user", 
                "content": f"Инструкция: Отвечай строго на русском языке.\n\nВопрос: {PREDEFINED_QUESTION}"
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1000
    }

    try:
        response = requests.post(LM_STUDIO_URL, json=payload, timeout=60)
        
        if response.status_code != 200:
            print(f"Ошибка сервера LM Studio: {response.text}")
            raise HTTPException(status_code=response.status_code, detail=response.text)

        data = response.json()
        answer = data["choices"][0]["message"]["content"]

        return {
            "status": "success",
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Запуск сервера: uvicorn main:app --reload
    uvicorn.run(app, host="127.0.0.1", port=8000)