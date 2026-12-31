from google import genai
from google.genai import types
from pydantic import BaseModel
from app.ai.config import GEMINI_API_KEY, MODEL

_client = None

def get_client() -> genai.Client:
    global _client
    if _client is None:
        if not GEMINI_API_KEY:
            raise RuntimeError("GEMINI_API_KEY is not set.")
        _client = genai.Client(api_key=GEMINI_API_KEY)

    return _client


def generate_text(prompt: str) -> str:
    resp = get_client().models.generate_content(model=MODEL, contents=prompt)
    return resp.text

def generate_structured(prompt, schema: type[BaseModel], contents=None):
    """Returns an instance of `schema`. Gemini is forced to return matching JSON."""
    resp = get_client().models.generate_content(
        model=MODEL,
        contents=contents if contents is not None else prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=schema,
        ),
    )

    return schema.model_validate_json(resp.text)