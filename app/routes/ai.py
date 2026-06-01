from fastapi import APIRouter, HTTPException

from app.schemas.ai import ReplyRequest
from app.services.llm_service import generate_reply
from app.config import OPENROUTER_API_KEY

import requests

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

@router.post("/reply")
def reply(request: ReplyRequest):
    try:
        response = generate_reply(
            request.message
        )

        return {
            "response": response
        }

    except Exception as e:
        print(e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.get("/models")
def get_models():

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}"
    }

    response = requests.get(
        "https://openrouter.ai/api/v1/models",
        headers=headers
    )

    return response.json()