"""Scheduler para ejecutar el bot de ofertas cada 30 minutos."""

from __future__ import annotations

import time

from main import ejecutar_ciclo


if __name__ == "__main__":
    while True:
        print("[scheduler] Iniciando ciclo...")
        ejecutar_ciclo()
        print("[scheduler] Ciclo finalizado. Esperando 30 minutos...")
        time.sleep(1800)
