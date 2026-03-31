import re
from pathlib import Path


def limpiar_email(texto):
    # Limpia espacios y convierte todo a minusculas.
    email = texto.strip().lower()
    # Quita signos comunes sobrantes al principio o al final.
    email = email.strip(" .;,")
    return email


def separar_emails(texto):
    # Separa por comas, espacios, saltos de linea o punto y coma.
    partes = re.split(r"[,\s;]+", texto)
    return [p for p in partes if p]


def main():
    entrada = Path("sucios.txt")
    salida = Path("limpios.txt")

    # Si no existe sucios.txt, lo crea vacio para evitar errores.
    if not entrada.exists():
        entrada.write_text("", encoding="utf-8")

    contenido = entrada.read_text(encoding="utf-8")
    emails_crudos = separar_emails(contenido)

    vistos = set()
    emails_limpios = []

    for email in emails_crudos:
        limpio = limpiar_email(email)
        if limpio and limpio not in vistos:
            vistos.add(limpio)
            emails_limpios.append(limpio)

    emails_limpios.sort()
    salida.write_text("\n".join(emails_limpios) + ("\n" if emails_limpios else ""), encoding="utf-8")

    print(f"Listo. Proceso terminado: {len(emails_limpios)} email(s) limpio(s) en '{salida.name}'.")


if __name__ == "__main__":
    main()
