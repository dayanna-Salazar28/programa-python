def evaluar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_reporte(sesiones):
    print("--- Reporte de compromiso por sesión ---")
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = evaluar_compromiso(duracion, clics)
        print(f"Cliente: {id_cliente} | Compromiso: {nivel}")


def main():
    sesiones = [
        ["CLI-101", 215, 11],
        ["CLI-102", 40, 6],
        ["CLI-103", 130, 2],
        ["CLI-104", 150, 5],
        ["CLI-105", 190, 9],
        ["CLI-106", 75, 4]
    ]
    mostrar_reporte(sesiones)


if __name__ == "__main__":
    main()
