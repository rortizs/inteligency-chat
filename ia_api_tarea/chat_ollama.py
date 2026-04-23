import requests
from roles import get_role

ROL = "psicologo"       # Cambiá esto: "negocios", "psicologo", "programador"
PREGUNTA = "¿Cómo puedo mejorar mi salud mental?"

payload = {
    "model": "llama3.2",
    "stream": False,
    "prompt": f"{get_role(ROL)}\n\n{PREGUNTA}",
}

response = requests.post("http://localhost:11434/api/generate", json=payload)
response.raise_for_status()

data = response.json()
print(data["response"])
