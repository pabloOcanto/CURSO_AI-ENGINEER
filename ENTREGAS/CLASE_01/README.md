# LLM con Antrhopic y OpenAI

### settings | configuración

* Cree su clave de OpenAI y Antrhopic siguiendo la [guia](guia/Guia_API_Keys_Claude_OpenAI.pdf) 

* Una vez creado las key, cree un entorno virtual dentro del directorio con el siguiete comando
  ```
    python -m venv
  ```
* Luego configure la variables de entorno en su archivo .env mire el archivo .env.example 
para configurar correctamenta las variables

* Por último ejecute pip install en su consola en el directorio clonado

### usage | uso

* configure su provider con el que quiera hacer uso en la siguiente variable de entorno
LLM_PROVIDER= anthropic | openai| mock
* corra el script con el sugiente comando

```
python main.py
```

En su consola vera una salida como esta:
```
Cliente Mock
---Metodo normal----
[mock] La entropía mide el desorden de un sistema. Cuanto más desordenado está, mayor es su entropía.
---Metodo streaming----
La entropía mide el desorden de un sistema. Cuanto más desordenado está, mayor es su entropía. 
```