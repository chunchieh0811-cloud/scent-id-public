from pydantic import BaseModel
from typing import Dict, Any

class SIDVerifyRequest(BaseModel):
    sid: str
    data: Dict[str, Any]

class VerificationResult(BaseModel):
    valid: bool
    integrity: float
    distance: float
    match_type: str
