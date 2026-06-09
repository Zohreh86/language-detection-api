# Language Detection API

A REST API that detects the language of any text input.
Built with Python and FastAPI.

## Supported languages
Arabic, Persian (Farsi), German, English, French, and 50+ more.

## Technologies used
- Python 3
- FastAPI
- langdetect
- Uvicorn

## How to run

1. Install dependencies:
   pip3 install -r requirements.txt

2. Start the server:
   uvicorn main:app --reload

3. Open in browser:
   http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API info |
| POST | /detect | Detect language of text |
| GET | /health | Health check |

## Example

Input:
```json
{"text": "مرحبا كيف حالك"}
```
Output:
```json
{"detected_language": "ar"}
```

## Data source
langdetect library — based on Google's language detection algorithm

## Author
Zohreh — MSc Information Science | Python | Java
Languages: Arabic · Persian · German · English
Location: Saarland region, Germany