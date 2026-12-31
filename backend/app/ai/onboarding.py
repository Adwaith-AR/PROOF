from app.ai.llm import generate_structured
from pydantic import BaseModel
from typing import Optional

REQUIRED_FIELDS = ["business_name", "sector", "business_stage",
                   "registration_status", "founder_name"]

QUESTIONS = {
    "business_name": "What is your business called?",
    "sector": "Which sector does your business operate in?",
    "business_stage": "What stage is it at: idea, prototype, or revenue-generating?",
    "registration_status": "Is your business registered? If so, how?",
    "founder_name": "What is your full name?",
}

def next_missing_field(profile: dict) -> Optional[str]:
    """Return the first required field that is empty, or None if complete."""
    for field in REQUIRED_FIELDS:
        if not profile.get(field):
            return field
    return None

class FieldAnswer(BaseModel):
    value: Optional[str] = None
    confidence: float = 0.0

def apply_user_answer(field: str, user_text: str) -> FieldAnswer:
    prompt = (
    f"Question asked: what is the founder's {field.replace('_', ' ')}?\n"
    f"Founder's reply: \"{user_text}\"\n"
    "Extract the answer from the reply. The reply may be a short description rather than a formal name. "
    "If it describes the business, use the description as the value. "
    "Return null only if the reply contains no information about the requested field."
    )
    return generate_structured(prompt, FieldAnswer)

def onboarding_turn(profile: dict, user_text: str | None) -> dict:
    if user_text is not None:
        field = next_missing_field(profile)
        if field:
            answer = apply_user_answer(field, user_text)
            if answer.value:
                profile[field] = answer.value
    field = next_missing_field(profile)
    if field is None:
        return {"profile": profile, "question": None, "done": True}
    return {"profile": profile, "question": QUESTIONS[field], "done": False}