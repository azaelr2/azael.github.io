"""Parser de detalle de productos."""

from __future__ import annotations

import re
from typing import Optional

import requests
from bs4 import BeautifulSoup

from historial import obtener_precio_anterior

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )
}


def _parsear_precio(texto: Optional[str]) -> Optional[float]:
    """Convierte un texto de precio a float."""
    if not texto:
        return None
    limpio = re.sub(r"[^\d,\.]", "", texto).replace(",", "")
    try:
        return float(limpio)
    except ValueError:
        return None


def obtener_producto(url: str, historial: dict | None = None) -> dict:
    """Obtiene información de producto desde su URL."""
    try:
        respuesta = requests.get(url, headers=HEADERS, timeout=20)
        respuesta.raise_for_status()
    except requests.RequestException as error:
        print(f"[parser] Error obteniendo producto: {error}")
        return {}

    sopa = BeautifulSoup(respuesta.text, "html.parser")

    nombre = (sopa.select_one("#productTitle") or sopa.select_one("h1")).get_text(strip=True) if (
        sopa.select_one("#productTitle") or sopa.select_one("h1")
    ) else "Producto sin nombre"

    precio_actual = _parsear_precio(
        (sopa.select_one("span.a-price span.a-offscreen") or sopa.select_one(".a-price-whole")).get_text(strip=True)
        if (sopa.select_one("span.a-price span.a-offscreen") or sopa.select_one(".a-price-whole"))
        else None
    )

    precio_anterior = _parsear_precio(
        (sopa.select_one("span.a-price.a-text-price span.a-offscreen") or sopa.select_one(".priceBlockStrikePriceString")).get_text(strip=True)
        if (sopa.select_one("span.a-price.a-text-price span.a-offscreen") or sopa.select_one(".priceBlockStrikePriceString"))
        else None
    )

    imagen_tag = sopa.select_one("#landingImage") or sopa.select_one("img")
    imagen = imagen_tag.get("src") if imagen_tag else None

    if precio_actual is None:
        return {}

    if precio_anterior is None and historial is not None:
        precio_anterior = obtener_precio_anterior(historial, url)

    if precio_anterior is None:
        precio_anterior = precio_actual

    return {
        "nombre": nombre,
        "precio_actual": precio_actual,
        "precio_anterior": precio_anterior,
        "imagen": imagen,
        "url": url,
    }
