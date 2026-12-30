import time
from fastapi import FastAPI, BackgroundTasks

app = FastAPI()

def process_file(name: str):
    time.sleep(10)                  # maan lo bhaari kaam hai
    print(f"{name} process ho gayi")

@app.post("/process")
def process(name: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_file, name)
    return {"message": "File mil gayi, process ho rahi hai"}