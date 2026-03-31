from datetime import datetime
from pathlib import Path
import csv

import requests

BASE_DIR = Path(__file__).resolve().parent
URLS_TXT = BASE_DIR / "urls.txt"
HISTORIAL_CSV = BASE_DIR / "historial.csv"
PALABRA_CLAVE = "Google"


def asegurar_archivos() -> None:
    if not URLS_TXT.exists():
        URLS_TXT.write_text("", encoding="utf-8")

    if not HISTORIAL_CSV.exists():
        with HISTORIAL_CSV.open("w", newline="", encoding="utf-8") as archivo:
            writer = csv.writer(archivo)
            writer.writerow(["fecha_hora", "url", "palabra_clave", "status_code", "conteo"])


def parsear_urls(texto: str) -> list[str]:
    urls = []
    for linea in texto.splitlines():
        url = linea.strip()
        if url:
            urls.append(url)
    return list(dict.fromkeys(urls))


def revisar_url(url: str, palabra_clave: str) -> dict:
    try:
        respuesta = requests.get(url, timeout=10)
    except Exception:
        return {"status_code": None, "conteo": 0}

    conteo = respuesta.text.count(palabra_clave)
    return {"status_code": respuesta.status_code, "conteo": conteo}


def guardar_fila(url: str, palabra_clave: str, status_code, conteo: int) -> None:
    with HISTORIAL_CSV.open("a", newline="", encoding="utf-8") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(
            [
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                url,
                palabra_clave,
                status_code,
                conteo,
            ]
        )


def main() -> None:
    asegurar_archivos()
    texto = URLS_TXT.read_text(encoding="utf-8")
    urls = parsear_urls(texto)

    if not urls:
        print("No hay URLs en urls.txt. Agrega una URL por línea.")
        return

    for url in urls:
        resultado = revisar_url(url, PALABRA_CLAVE)
        guardar_fila(url, PALABRA_CLAVE, resultado["status_code"], resultado["conteo"])

    print(f"Listo: se procesaron {len(urls)} URL(s) y se guardaron en historial.csv")


if __name__ == "__main__":
    main()
