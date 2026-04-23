import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from roles import get_role

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class PreguntaRequest(BaseModel):
    rol: str
    pregunta: str
    con_contexto: bool = False


def preguntar(rol: str, pregunta: str, con_contexto: bool = False) -> str:
    payload = {
        "model": "llama3.2",
        "stream": False,
        "prompt": f"{get_role(rol, con_contexto)}\n\n{pregunta}",
    }
    response = requests.post("http://localhost:11434/api/generate", json=payload)
    response.raise_for_status()
    return response.json()["response"]


@app.post("/chat")
def chat(body: PreguntaRequest):
    try:
        respuesta = preguntar(body.rol, body.pregunta, body.con_contexto)
        return {"respuesta": respuesta}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
