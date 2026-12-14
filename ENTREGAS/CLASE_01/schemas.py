from pydantic import BaseModel, Field
from typing import Literal

class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"] # type: ignore # solo estos 3
    content: str = Field(min_length=1) # no vacío

class GenerationParams(BaseModel):
    temperature: float = Field(default=0.7, ge=0, le=2) # 0 a 2
    max_tokens: int = Field(default=300, gt=0) # > 0

class ModelResponse(BaseModel): # igual para todos los proveedores
 provider: str
 content: str
