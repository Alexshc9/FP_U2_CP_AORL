# ====================================================
# Nombre del algoritmo: Calculadora de edad
# Autor: Alexis Omar Ramirez López
# Fecha: 16-oct-2025
# Descripción: algoritmo que calcula la edad de una persona
# Versión: 1.0
# Entorno: Python
#//====================================================
from datetime import datetime

def calcular_edad():
    """
    Calcula la edad de una persona a partir de su fecha de nacimiento.
    Valida el formato, existencia de la fecha y si ya cumplió años en el año actual.
    """
    
    print("=== CALCULADORA DE EDAD ===")
    
    while True:
        # Solicitar fecha de nacimiento
        fecha_nac_str = input("Introduce tu fecha de nacimiento en formato DD-MM-AAAA (ejemplo: 15-05-1990) o 'salir' para terminar: ").strip()
        
        # Opción para salir del programa
        if fecha_nac_str.lower() == 'salir':
            print("¡Hasta pronto!")
            break
        
        # Validar que no esté vacío
        if not fecha_nac_str:
            print("Error: No se puede dejar información en blanco.")
            continue
        
        # Validar longitud del formato
        if len(fecha_nac_str) != 10:
            print("Error: La fecha debe tener exactamente 10 caracteres (DD-MM-AAAA)")
            continue
        
        # Validar formato con guiones
        if fecha_nac_str[2] != '-' or fecha_nac_str[5] != '-':
            print("Error: El formato debe ser DD-MM-AAAA (con guiones)")
            continue
        
        try:
            # Extraer día, mes y año
            dia = int(fecha_nac_str[0:2])
            mes = int(fecha_nac_str[3:5])
            anio = int(fecha_nac_str[6:10])
            
            # Validar año (mayor a 1900)
            if anio < 1901:
                print("Error: El año debe ser mayor a 1900")
                continue
            
            # Validar mes
            if mes < 1 or mes > 12:
                print("Error: Mes inválido (debe ser entre 1 y 12)")
                continue
            
            # Validar día según el mes
            dias_por_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            
            # Ajustar febrero para años bisiestos
            if mes == 2:
                # Verificar si es año bisiesto
                if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
                    max_dias = 29
                else:
                    max_dias = 28
            else:
                max_dias = dias_por_mes[mes - 1]
            
            if dia < 1 or dia > max_dias:
                print(f"Error: Día inválido para este mes (debe ser 1-{max_dias})")
                continue
            
            # Si todas las validaciones son correctas, proceder con el cálculo
            fecha_actual = datetime.now()
            fecha_nacimiento = datetime(anio, mes, dia)
            
            # Validar que la fecha de nacimiento no sea posterior a la fecha actual
            if fecha_nacimiento > fecha_actual:
                print("Error: La fecha de nacimiento no puede ser posterior a la fecha actual")
                continue
            
            # Calcular edad
            edad = fecha_actual.year - fecha_nacimiento.year
            
            # Ajustar si aún no ha cumplido años este año
            if (fecha_actual.month, fecha_actual.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
                edad -= 1
            
            # Mostrar resultados
            print("\n" + "=" * 40)
            print(f"Fecha de nacimiento: {dia:02d}-{mes:02d}-{anio}")
            print(f"Fecha actual: {fecha_actual.day:02d}-{fecha_actual.month:02d}-{fecha_actual.year}")
            print(f"Tu edad actual es: {edad} años")
            
            # Informar si ya cumplió años este año
            if (fecha_actual.month, fecha_actual.day) >= (fecha_nacimiento.month, fecha_nacimiento.day):
                print("Estado: Ya cumplió años este año")
            else:
                print("Estado: Aún no cumple años este año")
            
            print("=" * 40 + "\n")
            
        except ValueError:
            print("Error: La fecha contiene caracteres no numéricos")
        except Exception as e:
            print(f"Error inesperado: {e}")

# Ejecutar la función
if __name__ == "__main__":
    calcular_edad()