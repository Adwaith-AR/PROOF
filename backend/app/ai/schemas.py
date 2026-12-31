from typing import Optional
from pydantic import BaseModel, Field

class ExtractedField(BaseModel):
    value: Optional[str] = None
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    source: str = ''


class PartialProfile(BaseModel):
    business_name: ExtractedField = Field(default_factory=ExtractedField)
    sector: ExtractedField = Field(default_factory=ExtractedField)
    business_stage: ExtractedField = Field(default_factory=ExtractedField)
    registration_status: ExtractedField = Field(default_factory=ExtractedField)
    founder_name: ExtractedField = Field(default_factory=ExtractedField)

