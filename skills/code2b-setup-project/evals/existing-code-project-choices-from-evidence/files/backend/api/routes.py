from fastapi import APIRouter
from pydantic import BaseModel

from engine.classify import classify_text

router = APIRouter(prefix="/v1")


class ClassifyRequest(BaseModel):
    text: str


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/documents/classify")
def classify(request: ClassifyRequest) -> dict[str, str]:
    return {"label": classify_text(request.text).value}
