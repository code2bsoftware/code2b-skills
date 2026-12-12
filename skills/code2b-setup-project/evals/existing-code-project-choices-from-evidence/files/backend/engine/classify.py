from pydantic import BaseModel

from engine.labels import Label


class Classification(BaseModel):
    label: Label
    score: float


def classify_text(text: str) -> Label:
    lowered = text.lower()
    if "invoice" in lowered:
        return Label.INVOICE
    if "receipt" in lowered:
        return Label.RECEIPT
    if "agreement" in lowered:
        return Label.CONTRACT
    return Label.OTHER
