
import os
import logging
import sqlite3
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("app")

app = FastAPI(title="FastAPI vuln demo (hardened)")

# read from env, do NOT hardcode values in source
SECRET_KEY = os.environ.get("SECRET_KEY")  


allow_origins_env = os.environ.get("ALLOW_ORIGINS")
if allow_origins_env:
    ALLOW_ORIGINS = [o.strip() for o in allow_origins_env.split(",") if o.strip()]
else:
    ALLOW_ORIGINS = [
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ]



CONFIG = {}
config_path = "config.json"
if os.path.exists(config_path):
    try:
        import json
        with open(config_path, "r") as f:
            CONFIG = json.load(f)
    except Exception as e:
        logger.warning("Failed to load config.json: %s", e)


@app.get("/")
def root():
    return {"message": "Hello, world!"}



@app.get("/secret")
def get_secret_info():
    if SECRET_KEY:
        return {"secret_configured": True}
    return {"secret_configured": False}



@app.get("/divide")
def divide(a: int, b: int):
    try:
        return {"result": a / b}
    except Exception as e:
        logger.exception("Error in /divide with a=%s, b=%s", a, b)
        raise HTTPException(status_code=500, detail="Internal server error")


