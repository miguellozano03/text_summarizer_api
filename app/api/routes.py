from fastapi import APIRouter, Request, HTTPException
from app.llm.factory import create_llm
from app.services.text_processor import sanitize_for_prompt
from app.models.schemas import SummarizeResponse

router = APIRouter()
llm = create_llm()

@router.post(
    "/summarize",
    response_model=SummarizeResponse,
    openapi_extra={
        "requestBody": {
            "content": {"text/plain": {"schema": {"type": "string"}}},
            "required": True,
        }
    }
)
async def summarize(request: Request):
    raw = await request.body()
    text = sanitize_for_prompt(raw.decode("utf-8"))

    try:
        summary = llm.summarize(text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    if summary is None:
        raise HTTPException(status_code=500, detail="LLM returned no response")

    return SummarizeResponse(summary=summary)