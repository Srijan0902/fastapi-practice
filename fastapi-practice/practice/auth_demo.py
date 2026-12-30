from datetime import datetime, timedelta, timezone
import jwt
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

app = FastAPI()
SECRET = "ye-sirf-practice-ke-liye-lambi-secret-key-hai"
bearer = HTTPBearer()

@app.post("/login")
def login(username: str, password: str):
    if username != "rahul" or password != "1234":
        raise HTTPException(status_code=401, detail="Galat login")
    expiry = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode({"sub": username, "exp": expiry}, SECRET, algorithm="HS256")
    return {"token": token}

def get_user(cred: HTTPAuthorizationCredentials = Depends(bearer)):
    try:
        data = jwt.decode(cred.credentials, SECRET, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token galat ya expire")
    return data["sub"]

@app.get("/profile")
def profile(user: str = Depends(get_user)):
    return {"user": user}