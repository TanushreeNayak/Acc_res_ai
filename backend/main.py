from fastapi import FastAPI, File, UploadFile
import shutil

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Accident Response API Running"}