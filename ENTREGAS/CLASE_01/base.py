from abc import ABC, abstractmethod
from collections.abc import AsyncIterator
from schemas import ModelResponse

class BaseLLMClient(ABC):
    @abstractmethod
    async def generate(self, messages, params) -> ModelResponse:...
    
    @abstractmethod
    async def stream(self, messages, params) -> AsyncIterator[str]:...