"""Generador de texto de oferta para Telegram."""

from __future__ import annotations

from detector_ofertas import calcular_descuento


def generar_post(producto: dict) -> str:
    """Genera un post atractivo en español para Telegram a partir de un producto."""
    descuento = calcular_descuento(producto["precio_anterior"], producto["precio_actual"])

    return (
        "🔥 OFERTA DETECTADA\n\n"
        f"{producto['nombre']}\n\n"
        f"💰 Antes: ${producto['precio_anterior']:.2f}\n"
        f"💸 Ahora: ${producto['precio_actual']:.2f}\n"
        f"📉 Descuento: {descuento:.2f}%\n\n"
        "🛒 Comprar aquí:\n"
        f"{producto['url']}"
    )
