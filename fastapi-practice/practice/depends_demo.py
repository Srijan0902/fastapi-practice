from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

def check_key(key: str):
    if key != "abc123":
        raise HTTPException(status_code=401, detail="Galat key")
    return "Rahul"

@app.get("/profile")
def profile(user: str = Depends(check_key)):
    return {"user": user}

@app.get("/marks")
def marks(user: str = Depends(check_key)):
    return {"user": user, "marks": 90}