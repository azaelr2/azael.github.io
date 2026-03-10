"""Flujo principal del bot de ofertas."""

from __future__ import annotations

import json
from pathlib import Path

from detector_ofertas import calcular_descuento
from generador_post_ia import generar_post
from historial import (
    cargar_historial,
    guardar_historial,
    marcar_como_publicado,
    registrar_precio,
    ya_publicado,
)
from parser_producto import obtener_producto
from scraper_busquedas import obtener_links_productos
from telegram_bot import enviar_oferta

MINIMO_DESCUENTO = 30.0
RUTA_KEYWORDS = Path("keywords.json")


def cargar_keywords() -> list[str]:
    """Lee keywords desde el archivo JSON configurado."""
    try:
        with open(RUTA_KEYWORDS, "r", encoding="utf-8") as archivo:
            data = json.load(archivo)
            if isinstance(data, list):
                return [str(item).strip() for item in data if str(item).strip()]
    except (OSError, json.JSONDecodeError) as error:
        print(f"[main] Error leyendo keywords: {error}")
    return []


def ejecutar_ciclo() -> None:
    """Ejecuta un ciclo completo de búsqueda, filtrado y publicación."""
    keywords = cargar_keywords()
    historial = cargar_historial()

    if not keywords:
        print("[main] No hay keywords para procesar.")
        return

    for keyword in keywords:
        print(f"[main] Buscando ofertas para keyword: {keyword}")
        links = obtener_links_productos(keyword)

        for link in links:
            if ya_publicado(historial, link):
                continue

            producto = obtener_producto(link, historial)
            if not producto:
                continue

            descuento = calcular_descuento(producto["precio_anterior"], producto["precio_actual"])

            registrar_precio(
                historial,
                url_producto=link,
                nombre=producto["nombre"],
                precio_actual=producto["precio_actual"],
                publicado=False,
            )

            if descuento < MINIMO_DESCUENTO:
                continue

            mensaje = generar_post(producto)
            publicado_ok = enviar_oferta(mensaje, producto.get("imagen"))

            if publicado_ok:
                marcar_como_publicado(historial, link)
                print(f"[main] Oferta publicada: {producto['nombre']}")

    guardar_historial(historial)
