# ====================================================
# Nombre del algoritmo: Sistema de Evaluación
# Autor: Alexis Omar Ramirez López
# Fecha: 16-oct-2025
# Descripción: algoritmo que emula ser un sistema de evaluación escolar
# Versión: 1.0
# Entorno: Python
#//====================================================
def es_numerico(cadena):
    """
    Valida si una cadena es un número válido.
    
    Args:
        cadena (str): Cadena a validar
    
    Returns:
        bool: True si es numérico, False en caso contrario
    """
    if not cadena:
        return False
    
    # Permitir un punto decimal
    puntos = 0
    for caracter in cadena:
        if caracter not in '0123456789.':
            return False
        if caracter == '.':
            puntos += 1
            if puntos > 1:
                return False
    
    return True

def ingresar_calificacion(mensaje):
    """
    Solicita y valida una calificación entre 0 y 10.
    
    Args:
        mensaje (str): Mensaje a mostrar al usuario
    
    Returns:
        float: Calificación validada
    """
    while True:
        entrada = input(mensaje).strip()
        
        # Validar que no esté vacío
        if not entrada:
            print("Error: No se puede dejar información en blanco.")
            continue
        
        # Validar que sea numérico
        if not es_numerico(entrada):
            print("Error: Debe ingresar un número válido.")
            continue
        
        calificacion = float(entrada)
        
        # Validar rango de calificación
        if calificacion < 0 or calificacion > 10:
            print("Error: La calificación debe estar entre 0 y 10")
            continue
        
        return round(calificacion, 1)

def mostrar_materia(nombre, promedio):
    """
    Muestra el nombre de la materia, su promedio y estado.
    
    Args:
        nombre (str): Nombre de la materia
        promedio (float): Promedio de la materia
    """
    # Formatear nombre para alineación
    nombre_mostrado = nombre[:15].ljust(15) if len(nombre) > 15 else nombre.ljust(15)
    
    # Determinar estado (aprobado/reprobado)
    estado = "Aprobado" if promedio >= 6 else "Reprobado"
    
    print(f"{nombre_mostrado}  {promedio:.1f}      {estado}")

def validar_nombre(nombre):
    """
    Valida que un nombre contenga solo letras y espacios.
    
    Args:
        nombre (str): Nombre a validar
    
    Returns:
        bool: True si es válido, False en caso contrario
    """
    if not nombre or not nombre.strip():
        return False
    
    # Permitir letras, espacios y caracteres especiales del español
    caracteres_permitidos = "abcdefghijklmnñopqrstuvwxyzABCDEFGHIJKLMNÑOPQRSTUVWXYZ áéíóúÁÉÍÓÚ"
    
    for caracter in nombre:
        if caracter not in caracteres_permitidos:
            return False
    
    return True

def validar_opcion_sn(opcion):
    """
    Valida que una opción sea S o N.
    
    Args:
        opcion (str): Opción a validar
    
    Returns:
        bool: True si es válida, False en caso contrario
    """
    return opcion.upper() in ['S', 'N']

def sistema_evaluacion():
    """
    Sistema de evaluación que gestiona alumnos, materias y calificaciones.
    Calcula promedios y determina aprobados/reprobados.
    """
    
    # Estructuras para almacenar datos
    estudiantes = []
    cantidad_hombres = 0
    cantidad_mujeres = 0
    suma_promedios_hombres = 0
    suma_promedios_mujeres = 0
    
    print("=== SISTEMA DE EVALUACIÓN ===")
    
    while True:
        print("\n" + "="*50)
        
        # Datos del estudiante
        estudiante = {}
        
        # Validar nombre del estudiante
        while True:
            nombre = input("Ingrese el nombre del estudiante (solo letras y espacios) o 'salir' para terminar: ").strip()
            
            if nombre.lower() == 'salir':
                # Mostrar estadísticas generales antes de salir
                if estudiantes:
                    mostrar_estadisticas_generales(estudiantes, cantidad_hombres, cantidad_mujeres, 
                                                 suma_promedios_hombres, suma_promedios_mujeres)
                print("¡Hasta pronto!")
                return
            
            if not nombre:
                print("Error: No se puede dejar información en blanco.")
                continue
            
            if validar_nombre(nombre):
                estudiante['nombre'] = nombre
                break
            else:
                print("Error: El nombre solo puede contener letras y espacios.")
        
        # Validar matrícula
        while True:
            matricula = input("Ingrese la matrícula del estudiante: ").strip()
            
            if not matricula:
                print("Error: No se puede dejar información en blanco.")
                continue
            
            estudiante['matricula'] = matricula
            break
        
        # Validar género
        while True:
            print("\nSeleccione el género del estudiante:")
            print("1. Hombre")
            print("2. Mujer")
            
            opcion_genero = input("Opción (1-2): ").strip()
            
            if opcion_genero == '1':
                estudiante['genero'] = 'Hombre'
                cantidad_hombres += 1
                break
            elif opcion_genero == '2':
                estudiante['genero'] = 'Mujer'
                cantidad_mujeres += 1
                break
            else:
                print("Error: Opción inválida. Debe ser 1 o 2.")
        
        # Solicitar número de materias
        while True:
            num_materias_str = input("\nIngrese el número de materias: ").strip()
            
            if not num_materias_str:
                print("Error: No se puede dejar información en blanco.")
                continue
            
            if not num_materias_str.isdigit():
                print("Error: Debe ingresar un número entero.")
                continue
            
            num_materias = int(num_materias_str)
            
            if num_materias <= 0:
                print("Error: El número de materias debe ser mayor a 0.")
                continue
            
            break
        
        # Ingresar materias y calificaciones
        materias = []
        promedios_materias = []
        
        for i in range(num_materias):
            print(f"\n--- Materia {i+1} ---")
            
            # Validar nombre de materia
            while True:
                nombre_materia = input(f"Ingrese el nombre de la materia {i+1}: ").strip()
                
                if not nombre_materia:
                    print("Error: No se puede dejar información en blanco.")
                    continue
                
                if validar_nombre(nombre_materia):
                    break
                else:
                    print("Error: El nombre de la materia solo puede contener letras y espacios.")
            
            # Ingresar calificaciones
            calificaciones = []
            for j in range(3):
                calif = ingresar_calificacion(f"Ingrese la calificación {j+1} de {nombre_materia} (0-10): ")
                calificaciones.append(calif)
            
            # Calcular promedio de la materia
            promedio_materia = round(sum(calificaciones) / 3, 1)
            
            materias.append({
                'nombre': nombre_materia,
                'calificaciones': calificaciones,
                'promedio': promedio_materia
            })
            promedios_materias.append(promedio_materia)
        
        # Calcular promedio general del estudiante
        promedio_general = round(sum(promedios_materias) / len(promedios_materias), 1)
        estudiante['promedio_general'] = promedio_general
        estudiante['materias'] = materias
        
        # Acumular promedios por género
        if estudiante['genero'] == 'Hombre':
            suma_promedios_hombres += promedio_general
        else:
            suma_promedios_mujeres += promedio_general
        
        # Mostrar boleta del estudiante
        mostrar_boleta(estudiante)
        
        # Agregar estudiante a la lista
        estudiantes.append(estudiante)
        
        # Preguntar si desea agregar otro estudiante
        while True:
            continuar = input("\n¿Desea agregar otro estudiante? (S/N): ").strip()
            
            if validar_opcion_sn(continuar):
                break
            else:
                print("Error: Debe ingresar S o N.")
        
        if continuar.upper() != 'S':
            break
    
    # Mostrar estadísticas generales
    if estudiantes:
        mostrar_estadisticas_generales(estudiantes, cantidad_hombres, cantidad_mujeres, 
                                     suma_promedios_hombres, suma_promedios_mujeres)

def mostrar_boleta(estudiante):
    """
    Muestra la boleta de calificaciones de un estudiante.
    
    Args:
        estudiante (dict): Datos del estudiante
    """
    print("\n" + "="*50)
    print("           BOLETA DE CALIFICACIONES")
    print("="*50)
    print(f"Estudiante: {estudiante['nombre']}")
    print(f"Matrícula: {estudiante['matricula']} - Género: {estudiante['genero']}")
    print("\nMATERIA          PROMEDIO   ESTADO")
    print("-" * 50)
    
    for materia in estudiante['materias']:
        mostrar_materia(materia['nombre'], materia['promedio'])
    
    print("-" * 50)
    print(f"PROMEDIO GENERAL: {estudiante['promedio_general']:.1f}")
    
    # Determinar estado general
    estado_general = "APROBADO" if estudiante['promedio_general'] >= 6 else "REPROBADO"
    print(f"ESTADO GENERAL: {estado_general}")
    print("="*50)

def mostrar_estadisticas_generales(estudiantes, cantidad_hombres, cantidad_mujeres, 
                                 suma_promedios_hombres, suma_promedios_mujeres):
    """
    Muestra estadísticas generales del sistema de evaluación.
    
    Args:
        estudiantes (list): Lista de estudiantes
        cantidad_hombres (int): Cantidad de hombres
        cantidad_mujeres (int): Cantidad de mujeres
        suma_promedios_hombres (float): Suma de promedios de hombres
        suma_promedios_mujeres (float): Suma de promedios de mujeres
    """
    total_estudiantes = len(estudiantes)
    
    # Calcular promedios por género
    promedio_hombres = round(suma_promedios_hombres / cantidad_hombres, 1) if cantidad_hombres > 0 else 0
    promedio_mujeres = round(suma_promedios_mujeres / cantidad_mujeres, 1) if cantidad_mujeres > 0 else 0
    
    # Calcular porcentajes
    porcentaje_hombres = round((cantidad_hombres / total_estudiantes) * 100, 1) if total_estudiantes > 0 else 0
    porcentaje_mujeres = round((cantidad_mujeres / total_estudiantes) * 100, 1) if total_estudiantes > 0 else 0
    
    # Contar aprobados y reprobados
    aprobados = sum(1 for e in estudiantes if e['promedio_general'] >= 6)
    reprobados = total_estudiantes - aprobados
    
    print("\n" + "="*50)
    print("           ESTADÍSTICAS GENERALES")
    print("="*50)
    print(f"Total de estudiantes: {total_estudiantes}")
    print(f"Aprobados: {aprobados} ({round((aprobados/total_estudiantes)*100, 1)}%)")
    print(f"Reprobados: {reprobados} ({round((reprobados/total_estudiantes)*100, 1)}%)")
    print(f"Hombres: {cantidad_hombres} ({porcentaje_hombres}%)")
    print(f"Mujeres: {cantidad_mujeres} ({porcentaje_mujeres}%)")
    print(f"Promedio general de hombres: {promedio_hombres}")
    print(f"Promedio general de mujeres: {promedio_mujeres}")
    print("="*50)

# Ejecutar el sistema
if __name__ == "__main__":
    sistema_evaluacion()