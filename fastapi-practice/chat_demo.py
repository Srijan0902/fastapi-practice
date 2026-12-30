from fastapi import FastAPI
from google import genai
from pydantic import BaseModel
from fastapi.responses import StreamingResponse
app = FastAPI()
client = genai.Client()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=req.message
    )
    return {"reply": response.text}
@app.post("/chat-stream")
def chat_stream(req: ChatRequest):
    def generate():
        chunks = client.models.generate_content_stream(
            model="gemini-3.5-flash",
            contents=req.message
        )
        for chunk in chunks:
            if chunk.text:
                yield chunk.text      # jo tukda aaya, turant bhej do

    return StreamingResponse(generate(), media_type="text/plain")
chat_session = client.chats.create(model="gemini-3.5-flash")

@app.post("/chat-memory")
def chat_memory(req: ChatRequest):
    response = chat_session.send_message(req.message)
    return {"reply": response.text}