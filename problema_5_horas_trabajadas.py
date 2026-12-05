# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Código: 213022
# Fase 5 - Evaluación Final POA
# Problema 5: Control de horas trabajadas y clasificación de jornada
# Estudiante: Angie Orozco Cordoba
# Programa: Ingeniería de Sistemas

# Matriz con cuatro recursos y las horas trabajadas de lunes a viernes.
recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 8, 9, 8, 8],
    ["Laura", 7, 8, 8, 7, 8],
    ["Andres", 10, 9, 8, 9, 8]
]


def calcular_jornada(recurso):
    """Calcula las horas semanales y clasifica la jornada de un recurso."""
    nombre = recurso[0]
    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


def mostrar_informe(matriz_recursos):
    """Muestra el total semanal y la clasificación de cada recurso."""
    print("=" * 55)
    print("       INFORME DE HORAS TRABAJADAS POR RECURSO")
    print("=" * 55)

    for recurso in matriz_recursos:
        nombre, total, clasificacion = calcular_jornada(recurso)
        print(f"Recurso: {nombre}")
        print(f"Total de horas semanales: {total}")
        print(f"Clasificación: {clasificacion}")
        print("-" * 55)


# Programa principal.
mostrar_informe(recursos)