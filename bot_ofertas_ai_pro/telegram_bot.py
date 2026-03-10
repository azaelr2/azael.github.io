"""Cliente básico para publicar ofertas en Telegram."""

from __future__ import annotations

import requests

from config import CHAT_ID, TOKEN

BASE_API = f"https://api.telegram.org/bot{TOKEN}"


def enviar_oferta(mensaje: str, imagen_url: str | None = None) -> bool:
    """Envía una oferta a Telegram; con imagen si está disponible."""
    try:
        if imagen_url:
            endpoint = f"{BASE_API}/sendPhoto"
            payload = {
                "chat_id": CHAT_ID,
                "photo": imagen_url,
                "caption": mensaje,
            }
        else:
            endpoint = f"{BASE_API}/sendMessage"
            payload = {
                "chat_id": CHAT_ID,
                "text": mensaje,
                "disable_web_page_preview": False,
            }

        respuesta = requests.post(endpoint, data=payload, timeout=20)
        respuesta.raise_for_status()
        data = respuesta.json()
        if not data.get("ok"):
            print(f"[telegram] Error en API: {data}")
            return False
        return True

    except requests.RequestException as error:
        print(f"[telegram] Error enviando mensaje: {error}")
        return False
