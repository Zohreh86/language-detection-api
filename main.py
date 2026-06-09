from fastapi import FastAPI
from pydantic import BaseModel
from langdetect import detect, detect_langs

app = FastAPI(
    title="Language Detection API",
    description="Detects the language of a given text. Supports Arabic, Persian, German, English and more.",
    version="1.0.0"
)

class TextInput(BaseModel):
    text: str

@app.get("/")
def root():
    return {
        "message": "Language Detection API is running",
        "author": "Your Name",
        "supported_languages": ["Arabic", "Persian", "German", "English", "French", "and more"]
    }

@app.post("/detect")
def detect_language(input: TextInput):
    try:
        language = detect(input.text)
        probabilities = detect_langs(input.text)
        return {
            "text": input.text,
            "detected_language": language,
            "probabilities": [str(p) for p in probabilities]
        }
    except Exception as e:
        return {"error": str(e)}

@app.get("/health")
def health():
    return {"status": "ok"}