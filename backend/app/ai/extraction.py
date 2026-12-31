from google.genai import types
from app.ai.llm import get_client
from app.ai.config import MODEL
from app.ai.prompts import load_prompt
from app.ai.schemas import PartialProfile


def extract_profile_from_document(file_bytes: bytes, mime_type: str) -> PartialProfile:
    """mime_type examples: 'application/pdf', 'image/png', 'image/jpeg'."""
    prompt = load_prompt("extract_profile_v1")
    resp = get_client().models.generate_content(
        model=MODEL,
        contents=[
            types.Part.from_bytes(data=file_bytes, mime_type=mime_type),
            prompt,
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=PartialProfile,
        ),
    )

    return PartialProfile.model_validate_json(resp.text)