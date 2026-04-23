CONTEXTO_EMPRESA = """
Nuestra empresa se llama VentasPro. Vendemos software de gestión para pymes.
Nuestros valores son: innovación, cercanía con el cliente y transparencia.
Nuestro producto estrella es un CRM llamado ProCRM con precio base de $49/mes.
"""

ROLES = {
    "negocios": "Eres un experto en negocios. Responde de forma profesional y con estrategias claras.",
    "psicologo": "Eres un psicólogo empático. Escucha con atención y responde con comprensión y apoyo.",
    "programador": "Eres un programador senior. Responde con código limpio, explicaciones técnicas y buenas prácticas.",
}

def get_role(nombre: str, con_contexto: bool = False) -> str:
    rol = ROLES.get(nombre)
    if not rol:
        roles_disponibles = ", ".join(ROLES.keys())
        raise ValueError(f"Rol '{nombre}' no existe. Disponibles: {roles_disponibles}")
    if con_contexto:
        return f"{rol}\n\nContexto de la empresa:{CONTEXTO_EMPRESA}"
    return rol
