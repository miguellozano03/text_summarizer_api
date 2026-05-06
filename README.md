# Text Summarizer API

Simple REST API to summarize text using an LLM, with input sanitization and error handling.

---

## Tech Stack

- Python 3.12
- FastAPI
- Pydantic
- Groq (LLM)
- pytest

---

## Setup

```bash
git clone <repository-url>
cd text_summarizer-api
```
```bash
python -m venv venv
source venv/bin/activate
```

```bash
pip install -r requirements.txt
🔑 Environment
cp .env.example .env
```

Set your API key:

```
GROQ_API_KEY=your_key
```
Run
```
uvicorn app.main:app --reload
```

Docs:
```
http://127.0.0.1:8000/docs
```
Endpoint
```curl
POST /summarize

Content-Type: text/plain

Request
Long text to summarize...
Response
{
  "summary": "Summarized text"
}
```
## Tests

pytest

Includes:

- API tests
- LLM mocking
- error handling (timeouts, rate limits, empty responses)

## Features
- Input sanitization:
    - removes markdown links and URLs 
    - normalizes text
- LLM error handling:
    - timeouts
    - rate limits
    - empty responses
- Modular structure:
    - api/, services/, llm/, models/

## Docker
```bash
docker-compose up --build
```