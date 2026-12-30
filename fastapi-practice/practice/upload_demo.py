from fastapi import FastAPI, UploadFile

app = FastAPI()

@app.post("/upload")
async def upload(file: UploadFile):
    content = await file.read()   # file ka data padho
    return {
        "name": file.filename,
        "type": file.content_type,
        "size": len(content)      # bytes me
    }