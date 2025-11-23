import requests # importamos libreria
import json

# Definimos a donde vamos a llamar ( Ollama Local )
url = "http://localhost:11434/api/generate"

# Preparamos el paquete de datos

payload = {
    "model": "llama3",
    "prompt": "Escribe un poeama corto sobre un programador que aprende Python.",
    "stream": False #False para recibir toda la respuesta de una vez
}

print("Enviando solicitud al servidor Ollama...")

try:

    #Hacemos la llamada POST (COmo se hace un fetch en JS)
    response = requests.post(url, json=payload)

    # Verficamos que la respuesta sea correcta
    if response.status_code == 200:
        data = response.json()
        print("\n RESPUESTA DE LA IA:")
        print("------------------------------------------------------------")
        print(data['response'])
        print("------------------------------------------------------------")
    else:
        print(f"Error: {response.status_code}", response.text)
except Exception as e:
    print(f"Error de conexion: {e}")
    print("Asegurate de que el servidor Ollama este corriendo en otra terminal")