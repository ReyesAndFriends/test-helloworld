import sys


def saludo(nombre="mundo"):
    return f"Hola, {nombre}!"


if __name__ == "__main__":
    print(saludo(sys.argv[1] if len(sys.argv) > 1 else "mundo"))
