# tucows-ai-demo

Demo mínima de RAG (Retrieval-Augmented Generation) con [Ollama](https://ollama.com) y el modelo `llama3`, que muestra dos flujos:

- `client.py`: ejemplo simple que envía un prompt directo al endpoint local de Ollama.
- `rag_demo.py`: ejemplo RAG que carga contexto desde `datos_tucows.txt` y construye una respuesta usando ese contexto.

## Requisitos

- macOS o Linux/WSL2 (Windows con WSL recomendado)
- Python 3.9+
- Ollama instalado y ejecutándose en el host con el modelo `llama3` disponible

Sugerido en macOS:

```zsh
brew install ollama
ollama pull llama3
ollama serve # deja el servidor en http://localhost:11434
```

## Instalación (entorno local)

```zsh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> Nota: si alguna versión fijada en `requirements.txt` no existe aún en PyPI para tu entorno, relaja el pin (por ejemplo, elimina `==...`) y vuelve a instalar.

## Preparar el contexto RAG

Edita el archivo `datos_tucows.txt` con la información que quieras que el modelo utilice como contexto. El ejemplo de `rag_demo.py` formula una pregunta de muestra sobre Tucows.

## Ejecución (local)

1) Asegúrate de que Ollama esté corriendo en el host:

```zsh
ollama serve
```

2) Prueba el flujo simple (prompt directo):

```zsh
python client.py
```

3) Ejecuta el flujo RAG (usa `datos_tucows.txt` como contexto):

```zsh
python rag_demo.py
```

## Ejecución con Docker

Este repo incluye un `Dockerfile` que ejecuta `rag_demo.py` dentro del contenedor. El script usa `host.docker.internal:11434` para conectarse al Ollama del host (funciona en macOS/Windows Docker Desktop).

```zsh
docker build -t tucows-ai-demo .

# Asegúrate de que Ollama corre en el host y de montar el contexto si lo modificas:
docker run --rm -it \
	-v "$PWD/datos_tucows.txt:/app/datos_tucows.txt:ro" \
	tucows-ai-demo
```

En Linux, si `host.docker.internal` no existe, añade el host gateway:

```zsh
docker run --rm -it \
	--add-host=host.docker.internal:host-gateway \
	-v "$PWD/datos_tucows.txt:/app/datos_tucows.txt:ro" \
	tucows-ai-demo
```

## Endpoints y notas

- `client.py` apunta a `http://localhost:11434/api/generate` (uso local sin Docker).
- `rag_demo.py` apunta a `http://host.docker.internal:11434/api/generate` (ideal cuando se ejecuta dentro de Docker). Si lo ejecutas localmente fuera de Docker y prefieres `localhost`, puedes cambiar la URL.

## Estructura del proyecto

- `client.py`: ejemplo mínimo de llamada a Ollama.
- `rag_demo.py`: demo RAG que carga contexto del archivo.
- `datos_tucows.txt`: fuente de conocimiento/ contexto para RAG.
- `requirements.txt`: dependencias de Python (usado por el contenedor y entorno local).
- `Dockerfile`: imagen base `python:3.9-slim` que ejecuta `rag_demo.py`.
- `README.md`: este documento.

## Comandos rápidos

```zsh
# Instalar dependencias
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Lanzar Ollama y bajar el modelo
ollama pull llama3
ollama serve

# Probar ejemplos
python client.py
python rag_demo.py

# Docker
docker build -t tucows-ai-demo .
docker run --rm -it -v "$PWD/datos_tucows.txt:/app/datos_tucows.txt:ro" tucows-ai-demo
```

## Solución de problemas

- Error de conexión: verifica que `ollama serve` esté corriendo en el host y que el puerto `11434` esté accesible desde donde ejecutas el script o el contenedor.
- Model not found: corre `ollama pull llama3` antes de probar.
- Dependencias: si `pip install -r requirements.txt` falla por versiones no disponibles, quita los pins `==...` conflictivos y reinstala.

