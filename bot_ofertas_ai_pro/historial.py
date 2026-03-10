"""Gestión del historial de precios para evitar publicaciones repetidas."""

from __future__ import annotations

import json
import os
from datetime import datetime
from typing import Any, Dict, Optional

RUTA_HISTORIAL = "historial_precios.json"


def cargar_historial(ruta_archivo: str = RUTA_HISTORIAL) -> Dict[str, Any]:
    """Carga el historial desde JSON o retorna una estructura vacía."""
    if not os.path.exists(ruta_archivo):
        return {"productos": {}}

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            data = json.load(archivo)
            if "productos" not in data:
                data["productos"] = {}
            return data
    except (json.JSONDecodeError, OSError):
        return {"productos": {}}


def guardar_historial(historial: Dict[str, Any], ruta_archivo: str = RUTA_HISTORIAL) -> None:
    """Guarda el historial en disco en formato JSON."""
    try:
        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            json.dump(historial, archivo, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"[historial] Error guardando historial: {error}")


def _obtener_producto(historial: Dict[str, Any], url_producto: str) -> Dict[str, Any]:
    """Obtiene la entrada de un producto dentro del historial."""
    return historial.setdefault("productos", {}).setdefault(url_producto, {})


def obtener_precio_anterior(historial: Dict[str, Any], url_producto: str) -> Optional[float]:
    """Retorna el último precio guardado para estimar precio anterior."""
    producto = historial.get("productos", {}).get(url_producto, {})
    precio = producto.get("ultimo_precio")
    return float(precio) if precio is not None else None


def ya_publicado(historial: Dict[str, Any], url_producto: str) -> bool:
    """Indica si el producto ya fue publicado previamente."""
    producto = historial.get("productos", {}).get(url_producto, {})
    return bool(producto.get("publicado"))


def registrar_precio(
    historial: Dict[str, Any],
    url_producto: str,
    nombre: str,
    precio_actual: float,
    publicado: bool = False,
) -> None:
    """Actualiza el historial de precios y estado de publicación de un producto."""
    entrada = _obtener_producto(historial, url_producto)

    historial_precios = entrada.setdefault("historial", [])
    historial_precios.append(
        {
            "fecha": datetime.utcnow().isoformat() + "Z",
            "precio": precio_actual,
        }
    )

    entrada["nombre"] = nombre
    entrada["ultimo_precio"] = precio_actual
    entrada["publicado"] = publicado or entrada.get("publicado", False)


def marcar_como_publicado(historial: Dict[str, Any], url_producto: str) -> None:
    """Marca un producto como publicado para evitar duplicados."""
    entrada = _obtener_producto(historial, url_producto)
    entrada["publicado"] = True
