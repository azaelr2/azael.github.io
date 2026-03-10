"""Módulo para cálculo de descuentos y validación de ofertas."""

from __future__ import annotations


def calcular_descuento(precio_anterior: float, precio_actual: float) -> float:
    """Calcula porcentaje de descuento en base a precio anterior y actual."""
    if precio_anterior <= 0:
        return 0.0
    return round(((precio_anterior - precio_actual) / precio_anterior) * 100, 2)


def es_oferta_fuerte(precio_anterior: float, precio_actual: float, minimo: float = 30.0) -> bool:
    """Determina si una oferta cumple con el mínimo de descuento configurado."""
    return calcular_descuento(precio_anterior, precio_actual) >= minimo
