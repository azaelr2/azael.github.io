"""Scraper de resultados de búsqueda en ecommerce."""

from __future__ import annotations

from urllib.parse import quote_plus

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.amazon.com/s"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )
}


def obtener_links_productos(keyword: str) -> list[str]:
    """Busca una keyword y retorna lista de enlaces de productos detectados."""
    query = quote_plus(keyword)
    url_busqueda = f"{BASE_URL}?k={query}"

    try:
        respuesta = requests.get(url_busqueda, headers=HEADERS, timeout=20)
        respuesta.raise_for_status()
    except requests.RequestException as error:
        print(f"[scraper] Error obteniendo búsqueda para '{keyword}': {error}")
        return []

    sopa = BeautifulSoup(respuesta.text, "html.parser")
    links = set()

    for enlace in sopa.select("a.a-link-normal.s-no-outline"):
        href = enlace.get("href")
        if not href:
            continue

        if href.startswith("/"):
            href = f"https://www.amazon.com{href}"

        if "/dp/" in href or "/gp/product/" in href:
            links.add(href.split("?")[0])

    return list(links)
