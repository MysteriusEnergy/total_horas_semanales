"""
Universidad Nacional Abierta y a Distancia (UNAD)
Curso: Fundamentos de Programación (213022) - Grupo 213022_622
Fase 5 - Evaluación Final POA - Problema 5
Estudiante: John Mario Restrepo Restrepo

Descripción:
    Calcula el total de horas semanales trabajadas por cada recurso de un
    equipo y clasifica su jornada laboral como "Sobretiempo" o
    "Horario estándar".
"""

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
UMBRAL_HORAS = 40        # Horas semanales máximas del horario estándar
SOBRETIEMPO = "Sobretiempo"
HORARIO_ESTANDAR = "Horario estandar"

# ---------------------------------------------------------------------------
# Datos iniciales (matriz)
# Formato por fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ---------------------------------------------------------------------------
horas_equipo = [
    ["Carlos Gomez", 8, 9, 8, 9, 8],
    ["Laura Perez", 8, 8, 8, 8, 8],
    ["Andres Rojas", 9, 10, 9, 8, 9],
    ["Marta Diaz", 7.5, 8, 6, 8, 7],
]


# ---------------------------------------------------------------------------
# Módulos (funciones)
# ---------------------------------------------------------------------------
def calcular_jornada(fila):
    """
    Recibe la fila de un recurso [Nombre, Lun, Mar, Mié, Jue, Vie] y retorna
    una tupla (total_horas, clasificacion).

    - Suma las horas de lunes a viernes recorriendo la fila con un ciclo.
    - Si el total es mayor a 40 -> "Sobretiempo".
    - En caso contrario (<= 40) -> "Horario estándar".
    """
    total = 0
    # Se empieza en el índice 1 para omitir el nombre (índice 0)
    for indice in range(1, len(fila)):
        total = total + fila[indice]

    if total > UMBRAL_HORAS:
        clasificacion = SOBRETIEMPO
    else:
        clasificacion = HORARIO_ESTANDAR

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra nombre, total de horas y clasificación."""
    print("=" * 62)
    print("      INFORME DE HORAS SEMANALES POR RECURSO")
    print("=" * 62)
    print(f"{'Recurso':<20}{'Total horas':>13}   {'Clasificacion':<20}")
    print("-" * 62)

    for fila in matriz: 
        nombre = fila[0]
        total, clasificacion = calcular_jornada(fila)
        print(f"{nombre:<20}{total:>13.1f}   {clasificacion:<20}")

    print("=" * 62)


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def main():
    mostrar_informe(horas_equipo)

main()