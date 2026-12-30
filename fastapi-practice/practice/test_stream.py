import requests

r = requests.post(
    "http://127.0.0.1:8000/chat-stream",
    json={"message": "Java ki history 200 words me"},
    stream=True
)
for piece in r.iter_content(chunk_size=None, decode_unicode=False):
    print(piece.decode("utf-8", errors="ignore"), end="", flush=True)