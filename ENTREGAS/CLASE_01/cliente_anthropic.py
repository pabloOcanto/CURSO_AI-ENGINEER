from base import BaseLLMClient
from anthropic import NOT_GIVEN, AsyncAnthropic
from config import settings
from schemas import ModelResponse
from collections.abc import AsyncIterator

def separar_system(messages):
    """Anthropic recibe el mensaje "system" aparte, no dentro de la lista."""
    system = " ".join(m.content for m in messages if m.role == "system")
    resto =  [
        m.model_dump()  for m in messages if m.role != "system"
    ]
    
    return (
        system or NOT_GIVEN,
        resto,
    ) 

class AnthropicClient(BaseLLMClient):
    def __init__(self):
        self.client = AsyncAnthropic(
            api_key=settings.anthropic_api_key.get_secret_value()
        )
        self.model = settings.anthropic_model
        
    async def generate(self, messages, params) -> ModelResponse:
        system, resto = separar_system(messages)
        resp = await self.client.messages.create(
            model=self.model,
            system=system,
            messages=resto,
            max_tokens=params.max_tokens,  # en Anthropic es obligatorio
            # Ojo: la API actual de Anthropic ya no acepta temperature, por eso no lo mandamos
        )
        texto = resp.content[0].text  # en Anthropic el texto viene en content[0].text
        return ModelResponse(provider="anthropic", content=texto)
    
    async def stream(self, messages, params) -> AsyncIterator[str]:
        system, resto = separar_system(messages)
        async with self.client.messages.stream(
            model=settings.anthropic_model,
            system=system,
            messages=resto,
            max_tokens=params.max_tokens
        ) as respuesta:
            async for pedazo in respuesta.text_stream:
                yield pedazo
            
