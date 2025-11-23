import requests
import json

# FUNCION 1: EL "RETRIEVAL" O RECUPERACION DE DATOS

def cargar_contexto():
    try:
        with open('datos_tucows.txt', 'r', encoding='utf-8') as archivo:
            return archivo.read()
    except FileNotFoundError:
        print("Error: El archivo 'datos_tucows.txt' no fue encontrado.")
        return ""

# FUNCION 2: EL "GENERATION" O GENERACION DE RESPUESTAS

def preguntar_a_ollama(contexto, pregunta):
    url = "http://host.docker.internal:11434/api/generate"

    prompt_final = f"""
    INstrucciones: Eres un asistente experto de Tucows.
    Usa SOLO la siguiente información de contexto para responder la pregunta del usuario.
    Si la respuesta no está en el texto, di "No tengo esa información".

    --- CONTEXTO ---
    {contexto}
    ----------------

    Pregunta del usuario: {pregunta}
    """

    payload = {
        "model": "llama3",
        "prompt": prompt_final,
        "stream": False
    }

    print(f"Analizando contexto y generando respuesta para: '{pregunta}'...")

    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            return response.json()['response']
        else:
            return f"Error del servidor: {response.status_code}"
    except Exception as e:
        return f"Error de conexion: {e}"

if __name__ == "__main__":

    #1 Cargamos los datos RAG
    datos = cargar_contexto()

    if datos:
        pregunta_usuario = "¿Cuáles son las marcas de Tucows y qué buscan integrar en ingeniería?"

        respuesta = preguntar_a_ollama(datos, pregunta_usuario)

        print("\nRESPUESTA DE LA IA:")
        print("-"*50)
        print(respuesta)
        print("-"*50)