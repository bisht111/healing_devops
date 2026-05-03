from fastapi import FastAPI
import time

app = FastAPI()
memory_hog = []

@app.get("/")
def home():
    return {"status": "healthy"}

#  Memory leak simulation
@app.get("/memory")
def memory():
    memory_hog.append("x" * 10**7)
    return {"status": "memory increasing"}

#  CPU spike simulation
@app.get("/cpu")
def cpu():
    while True:
        pass

#  Dependency failure simulation
@app.get("/db")
def db():
    raise Exception("Database connection refused")