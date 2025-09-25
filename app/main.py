
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="doing FastAPI vulnerable demo")

# next vuln access all cors.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        
    allow_credentials=True,       
    allow_methods=["*"],
    allow_headers=["*"],
)

# HARDCODED secret key
SECRET_KEY = "hardcoded_secret_of_Alibek"

with open("config/config.json") as f:
    config = json.load(f)

@app.get("/")
def root():
    return {"message": "Hello, world!"}

@app.get("/secret")
def get_secret():
    return {"secret": SECRET_KEY}


@app.get("/divide")
def divide(a: int, b: int):
    try:
        return {"result": a / b}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))