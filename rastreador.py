import requests


def analizar_pagina(url: str, palabra_clave: str) -> None:
    try:
        respuesta = requests.get(url, timeout=10)
    except Exception as e:
        print(f"No se pudo conectar a la página. Error: {e}")
        return

    if respuesta.status_code == 200:
        print(f"La página {url} está ONLINE (código 200).")
        contenido = respuesta.text
        conteo = contenido.count(palabra_clave)
        print(f"La palabra '{palabra_clave}' aparece {conteo} vez/veces en el código HTML.")
    else:
        print(
            f"La página respondió pero NO con éxito. "
            f"Código de estado: {respuesta.status_code}."
        )


def main():
    url = "https://www.google.com"
    palabra_clave = "Google"
    print("=== Rastreador simple de página web ===")
    print(f"Analizando la URL: {url}")
    analizar_pagina(url, palabra_clave)


if __name__ == "__main__":
    main()
