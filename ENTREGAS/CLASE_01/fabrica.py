
import openai
import anthropic
import asyncio

from base import BaseLLMClient
from config import settings
from cliente_anthropic import AnthropicClient
from cliente_openai import OpenAIClient
from cliente_mock import MockClient
from schemas import ModelResponse, ChatMessage, GenerationParams
from typing import Any, List



# 🆕 v2: errores "temporales", en los que vale la pena esperar y volver a intentar
ERRORES_TEMPORALES = (
    openai.RateLimitError,  # 429: demasiados pedidos
    openai.APIConnectionError,  # problema de red (incluye timeouts del SDK)
    anthropic.RateLimitError,
    anthropic.APIConnectionError,
    TimeoutError,  # nuestro propio timeout
)


class LLMFactory:
    
    @staticmethod
    def create_client() -> BaseLLMClient:
        """Mira LLM_PROVIDER en el .env y devuelve el cliente que corresponde."""
        proveedor = settings.llm_provider
        
        if proveedor == "anthropic":
            print("Cliente anthropic")
            if not settings.anthropic_api_key:
                raise ValueError("Falta antrhopic_key en el archivo .env")
            return AnthropicClient()
        
        if proveedor == "opeanai":
            print("Cliente OpenAI")
            if not settings.openai_api_key:
                raise ValueError("Falta openai_api_key en el archivo .env")
            return OpenAIClient()
        
        if proveedor == "mock":
            print("Cliente Mock")
            return MockClient()

        raise ValueError("cliente no permitido")
    
    async def generar_con_reintentos(
        cliente:BaseLLMClient, messages:List[ChatMessage], params:GenerationParams, intentos=3
    ) -> ModelResponse | None:
        """Pide la respuesta; si hay un error temporal, espera y reintenta. Nunca rompe el programa."""
        for intento in range(
            1, intentos + 1
        ):  # 🆕 v2: hasta 3 intentos (en la v1 era uno solo)
            try:
                async with asyncio.timeout(30):  # 🆕 v2: si tarda más de 30 s, cortamos
                    return await cliente.generate(messages, params)  # igual que en la v1

            except ERRORES_TEMPORALES as error:  # 🆕 v2
                print(
                    f"⚠️  Error temporal ({type(error).__name__}). Intento {intento} de {intentos}"
                )
                if intento < intentos:
                    espera = (
                        2**intento
                    )  # 2, 4 segundos... (backoff exponencial: cada vez esperamos el doble)
                    await asyncio.sleep(espera)

            except (openai.APIError, anthropic.APIError) as error:  # 🆕 v2
                # Ej.: API key inválida. Reintentar no sirve: avisamos y seguimos
                print(f"❌ Error del proveedor: {type(error).__name__}: {error}")
                return None

        print("❌ No hubo respuesta después de varios intentos")  # 🆕 v2
        return None
