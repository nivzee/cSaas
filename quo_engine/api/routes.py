from fastapi import APIRouter
from pydantic import BaseModel

from quo_engine.services.memory.feedback_store import FeedbackStore
from quo_engine.services.memory.schema_memory import SchemaMemory

router = APIRouter()
feedback_store = FeedbackStore()
schema_memory = SchemaMemory()


class FeedbackRequest(BaseModel):
    original_key: str
    corrected_field: str


@router.post("/feedback")
def submit_feedback(req: FeedbackRequest):

    # lưu log
    feedback_store.add(req.original_key, req.corrected_field)

    # 🔥 update schema memory luôn
    key_norm = req.original_key.lower().strip()
    schema_memory.set(key_norm, req.corrected_field)

    return {"status": "ok"}
