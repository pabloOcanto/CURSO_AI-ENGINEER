from schemas import ChatMessage, GenerationParams
from fabrica import LLMFactory
import asyncio

async def main():
    
    try:
        client = LLMFactory.create_client()
    except ValueError as error:
        print(f"❌ {error}")
        return
        
    
    messages = [ ChatMessage(role="user",  content="Sos un profesor de física."),
                ChatMessage(role="user",  content="Por favor, dime que es la entropia"),
                ]
    params = GenerationParams(temperature=0.8, max_tokens=500)
    
    print ("---Metodo normal----")
    
    respuesta = await LLMFactory.generar_con_reintentos(
        cliente=client,
        messages=messages,
        params=params
    )
    
    if respuesta:
        print(f"[{respuesta.provider}] {respuesta.content}")
        
    print ("---Metodo streaming----")     

    chunks = []
    async for chunk in client.stream(messages, params):
        chunks.append(chunk)
        
    response_stream = "".join(chunks)
    print (response_stream)
        
    

if __name__ == "__main__":
    asyncio.run(main())
