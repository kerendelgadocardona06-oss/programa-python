"""
UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Programa Académico: Ingeniería Multimedia
Curso: Fundamentos de Programación (Código: 213022)
Fase 5 - Evaluación Final POA

Estudiante: Keren Daniela Delgado Cardona
Identificación: C.C. 1006848173
Grupo Colaborativo: 213022_825
Tutor: Pablo Francisco Hernández

Problema 4: Videoteca Digital
Descripción:
    Una videoteca digital almacena información de su catálogo en una matriz con
    el formato: [Título, Año de lanzamiento, Calificación (1 a 10), Género].
    El sistema implementa una función modular para contar cuántos títulos cumplen
    simultáneamente con una calificación mayor o igual a un umbral definido y un
    año de lanzamiento mayor o igual a un año límite establecido.
"""

# ==============================================================================
# CONSTANTES DEL SISTEMA (CRITERIOS POR DEFECTO)
# ==============================================================================
UMBRAL_CALIFICACION_DEFECTO = 8.0
ANIO_LIMITE_DEFECTO = 2022

# Índices de columna de la matriz [Título, Año, Calificación, Género]
COL_TITULO = 0
COL_ANIO = 1
COL_CALIFICACION = 2
COL_GENERO = 3


# ==============================================================================
# MÓDULOS Y FUNCIONES DEL CATÁLOGO
# ==============================================================================

def crear_catalogo_inicial():
    """
    Crea y retorna la matriz inicial del catálogo de la videoteca digital.

    Cada fila representa un título con la estructura:
    [Título (str), Año de lanzamiento (int), Calificación 1-10 (float), Género (str)].

    Returns:
        list[list]: Matriz con 10 títulos audiovisuales (supera el mínimo de 7).
    """
    catalogo = [
        ["Dune: Parte Dos", 2024, 8.6, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.4, "Drama Histórico"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
        ["Intensamente 2", 2024, 7.8, "Animación"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["El Caballero Oscuro", 2008, 9.0, "Acción"],
        ["The Flash", 2023, 6.7, "Acción"],
        ["Madame Web", 2024, 4.0, "Acción"],
        ["Parasite", 2019, 8.5, "Suspenso"],
        ["Todo en todas partes al mismo tiempo", 2022, 8.0, "Ciencia Ficción"],
    ]
    return catalogo


def mostrar_catalogo(catalogo):
    """
    Muestra en consola todos los títulos registrados en la matriz del catálogo
    con formato tabular ordenado.

    Args:
        catalogo (list[list]): Matriz de títulos de la videoteca.
    """
    print("\n" + "=" * 78)
    print("                     CATÁLOGO DE LA VIDEOTECA DIGITAL")
    print("=" * 78)
    print(f"{'#':<3} | {'Título':<38} | {'Año':<6} | {'Calif.':<6} | {'Género':<15}")
    print("-" * 78)

    for indice, fila in enumerate(catalogo, start=1):
        titulo = fila[COL_TITULO]
        anio = fila[COL_ANIO]
        calificacion = fila[COL_CALIFICACION]
        genero = fila[COL_GENERO]
        print(f"{indice:<3} | {titulo:<38} | {anio:<6} | {calificacion:<6.1f} | {genero:<15}")

    print("=" * 78)
    print(f"Total de títulos en catálogo: {len(catalogo)}")


def contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta la cantidad de títulos en la matriz que cumplen simultáneamente con:
      1. Calificación mayor o igual a umbral_calificacion.
      2. Año de lanzamiento mayor o igual a anio_limite.

    Args:
        catalogo (list[list]): Matriz con formato [Título, Año, Calificación, Género].
        umbral_calificacion (float): Calificación mínima requerida (1 a 10).
        anio_limite (int): Año mínimo de lanzamiento requerido.

    Returns:
        int: Número total de títulos que cumplen ambos criterios simultáneamente.
    """
    contador = 0
    for fila in catalogo:
        anio = fila[COL_ANIO]
        calificacion = fila[COL_CALIFICACION]

        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1

    return contador


def listar_titulos_criterios(catalogo, umbral_calificacion, anio_limite):
    """
    Retorna los títulos que cumplen simultáneamente ambos criterios para mostrar
    el detalle de verificación al usuario.

    Args:
        catalogo (list[list]): Matriz del catálogo.
        umbral_calificacion (float): Calificación mínima requerida.
        anio_limite (int): Año mínimo de lanzamiento requerido.

    Returns:
        list[list]: Submatriz con los títulos que satisfacen ambos criterios.
    """
    seleccionados = []
    for fila in catalogo:
        if fila[COL_CALIFICACION] >= umbral_calificacion and fila[COL_ANIO] >= anio_limite:
            seleccionados.append(fila)
    return seleccionados


def mostrar_reporte_evaluacion(catalogo, umbral_calificacion, anio_limite):
    """
    Ejecuta el conteo de títulos destacados y presenta un informe claro con el
    número total de títulos que cumplen ambos criterios y su detalle.

    Args:
        catalogo (list[list]): Matriz del catálogo de la videoteca.
        umbral_calificacion (float): Umbral mínimo de calificación.
        anio_limite (int): Año límite mínimo de lanzamiento.
    """
    total_cumplen = contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite)
    titulos_cumplen = listar_titulos_criterios(catalogo, umbral_calificacion, anio_limite)

    print("\n" + "-" * 78)
    print("        RESULTADO DE POPULARIDAD Y ACTUALIDAD (CRITERIOS SIMULTÁNEOS)")
    print("-" * 78)
    print(f"  - Criterio de popularidad : Calificación >= {umbral_calificacion:.1f} (escala 1 a 10)")
    print(f"  - Criterio de actualidad  : Año de lanzamiento >= {anio_limite}")
    print("-" * 78)
    print(f"  >>> NÚMERO TOTAL DE TÍTULOS QUE CUMPLEN AMBOS CRITERIOS: {total_cumplen} <<<")
    print("-" * 78)

    if total_cumplen > 0:
        print("  Detalle de títulos que cumplen:")
        for fila in titulos_cumplen:
            print(
                f"    * {fila[COL_TITULO]} "
                f"(Año: {fila[COL_ANIO]} | Calificación: {fila[COL_CALIFICACION]:.1f} | "
                f"Género: {fila[COL_GENERO]})"
            )
    else:
        print("  Ningún título del catálogo cumple simultáneamente con los criterios indicados.")
    print("-" * 78)


# ==============================================================================
# FUNCIONES DE ENTRADA Y VALIDACIÓN INTERACTIVA
# ==============================================================================

def leer_entero_en_rango(mensaje, minimo, maximo):
    """
    Solicita un número entero al usuario validando tipo y rango permitido.

    Args:
        mensaje (str): Texto de solicitud mostrado en consola.
        minimo (int): Valor mínimo aceptado.
        maximo (int): Valor máximo aceptado.

    Returns:
        int: Valor entero válido dentro del rango [minimo, maximo].
    """
    while True:
        try:
            valor = int(input(mensaje).strip())
            if minimo <= valor <= maximo:
                return valor
            print(f"[!] Error: El valor debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("[!] Error: Debe ingresar un número entero válido.")


def leer_calificacion_valida(mensaje):
    """
    Solicita una calificación en escala de 1.0 a 10.0 validando formato y rango.

    Args:
        mensaje (str): Texto de solicitud mostrado en consola.

    Returns:
        float: Calificación válida en el rango [1.0, 10.0].
    """
    while True:
        try:
            texto = input(mensaje).strip().replace(",", ".")
            calificacion = float(texto)
            if 1.0 <= calificacion <= 10.0:
                return calificacion
            print("[!] Error: La calificación debe estar en la escala de 1.0 a 10.0.")
        except ValueError:
            print("[!] Error: Debe ingresar un valor numérico válido (ej. 8.0 o 7.5).")


def leer_texto_no_vacio(mensaje):
    """
    Solicita una cadena de texto no vacía al usuario.

    Args:
        mensaje (str): Texto de solicitud mostrado en consola.

    Returns:
        str: Texto ingresado sin espacios sobrantes.
    """
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("[!] Error: Este campo no puede estar vacío.")


def agregar_titulo_al_catalogo(catalogo):
    """
    Permite registrar un nuevo título en la matriz del catálogo validando cada campo.

    Args:
        catalogo (list[list]): Matriz actual del catálogo de la videoteca.
    """
    print("\n--- AGREGAR NUEVO TÍTULO AL CATÁLOGO ---")
    titulo = leer_texto_no_vacio("Título de la película o serie: ")
    anio = leer_entero_en_rango("Año de lanzamiento (1895 - 2026): ", 1895, 2026)
    calificacion = leer_calificacion_valida("Calificación (1.0 a 10.0): ")
    genero = leer_texto_no_vacio("Género: ")

    catalogo.append([titulo, anio, calificacion, genero])
    print(f"[*] Título '{titulo}' agregado exitosamente al catálogo.")


# ==============================================================================
# FUNCIÓN PRINCIPAL (MAIN)
# ==============================================================================

def main():
    """
    Orquesta la ejecución del programa:
    1. Inicializa la matriz del catálogo con 10 títulos.
    2. Muestra el catálogo completo y ejecuta la evaluación inicial con los
       criterios predefinidos (Calificación >= 8.0 y Año >= 2022).
    3. Presenta un menú interactivo para consultar con criterios personalizados,
       agregar nuevos títulos o volver a visualizar el catálogo.
    """
    print("******************************************************************************")
    print("*           VIDEOTECA DIGITAL - ANÁLISIS DE POPULARIDAD Y ACTUALIDAD         *")
    print("*        UNAD - Fundamentos de Programación (213022) - Fase 5 (Problema 4)   *")
    print("******************************************************************************")

    catalogo = crear_catalogo_inicial()

    # Demostración automática inicial con criterios predefinidos
    mostrar_catalogo(catalogo)
    mostrar_reporte_evaluacion(catalogo, UMBRAL_CALIFICACION_DEFECTO, ANIO_LIMITE_DEFECTO)

    # Menú interactivo para pruebas personalizadas
    while True:
        print("\nMENÚ DE OPCIONES:")
        print("  1. Evaluar catálogo con criterios personalizados")
        print("  2. Evaluar catálogo con criterios por defecto (Calif. >= 8.0, Año >= 2022)")
        print("  3. Agregar un nuevo título al catálogo")
        print("  4. Mostrar catálogo completo")
        print("  5. Salir")

        try:
            opcion = input("Seleccione una opción (1-5): ").strip()
        except EOFError:
            # Permite finalizar limpiamente si se ejecuta sin entrada interactiva
            break

        if opcion == "1":
            umbral = leer_calificacion_valida("Ingrese umbral mínimo de calificación (1.0 a 10.0): ")
            anio_limite = leer_entero_en_rango("Ingrese año límite mínimo (1895 a 2026): ", 1895, 2026)
            mostrar_reporte_evaluacion(catalogo, umbral, anio_limite)
        elif opcion == "2":
            mostrar_reporte_evaluacion(catalogo, UMBRAL_CALIFICACION_DEFECTO, ANIO_LIMITE_DEFECTO)
        elif opcion == "3":
            agregar_titulo_al_catalogo(catalogo)
        elif opcion == "4":
            mostrar_catalogo(catalogo)
        elif opcion == "5":
            print("\nPrograma finalizado exitosamente. ¡Gracias por utilizar la Videoteca Digital!")
            break
        else:
            print("[!] Opción no válida. Por favor seleccione un número entre 1 y 5.")


if __name__ == "__main__":
    main()
