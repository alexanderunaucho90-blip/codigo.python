# -*- coding: utf-8 -*-
"""
Created on Tue Feb  3 21:42:45 2026

@author: User
"""

def registrar_paciente(pacientes: dict) -> dict:
    print("\n      REGISTRAR PACIENTE      ")
    
    # 1. Validar ID (10 DÍGITOS)
    cedula_paciente = 0
    while True: 
        try:
            cedula = input("\n Ingrese ID del paciente (10 dígitos): ")
            
            # Verificamos si ya existe
            existe = False
            for cedula_guardada in pacientes:
                if cedula_guardada == int(cedula):
                    existe = True
                    break 

            # Validaciones de ID
            if len(cedula) != 10:
                print("\n Error: El ID debe tener exactamente 10 dígitos.")
            elif int(cedula) < 0:
                print("\n Error: El ID debe ser positivo.")
            elif existe == True:
                print("\n Error: El paciente ya existe.")
            else:
                cedula_paciente = int(cedula)
                break 
        except ValueError:
            print("\n Error: Ingrese solo números.")

    # 2. Validar Nombre
    nombre = ""
    numeros = "0123456789"
    while True:
        nombre_paciente = input("\n Ingrese Nombre: ")
        tiene_numeros = False
        
        for letra in nombre_paciente:
            for num in numeros:
                if letra == num:
                    tiene_numeros = True
        
        if tiene_numeros == True:
            print("\n Error: El nombre no puede contener números.")
        else:
            nombre = nombre_paciente
            break 

    # 3. Validar Edad (RANGO 0 - 120)
    edad = 0
    while True:
        try:
            edad_ingresada = int(input("\n Ingrese Edad: "))
            
            if edad_ingresada < 0:
                print("\n Error: La edad no puede ser menor que 0.")
            elif edad_ingresada > 120:
                print("\n Error: Ingrese una edad real.")
            else:
                edad = edad_ingresada
                break 
        except ValueError:
            print("\n Error: Ingrese un número.")

    # Guardar
    pacientes[cedula_paciente] = {"nombre": nombre, "edad": edad}
    print("\n Paciente registrado con éxito.")
    return pacientes

def agendar_cita(pacientes: dict, citas: list) -> list:
    print("\n      AGENDAR CITA     ")
    try:
        cedula_paciente = int(input("\n Ingrese ID del paciente: "))
        
        # Buscar paciente
        nombre_paciente = ""
        encontrado = False
        for cedula_guardado in pacientes:
            if cedula_guardado == cedula_paciente:
                nombre_paciente = pacientes[cedula_guardado]["nombre"]
                encontrado = True
                break
        
        if encontrado == False:
            print("\n Error: Paciente no encontrado.")
            return citas 

        # Validar fecha
        dias_mes = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
        
        while True:
            try:
                print("\n    NUEVA FECHA    ")
                mes = int(input("Mes (1-12): "))
                
                if mes < 1:
                    print("\n Error: Mes inválido.")
                elif mes > 12:
                    print("\n Error: Mes inválido.")
                else:
                    max_dias = dias_mes[mes]
                    dia = int(input(f"Día (1-{max_dias}): "))
                    
                    if dia < 1:
                        print("\n Error: Día inválido.")
                    elif dia > max_dias:
                        print("\n Error: Día inválido.")
                    else:
                        hora = input("Hora: ")
                        fecha = f"{dia}/{mes} - {hora}"
                        motivo = input("Motivo: ")
                        
                        nueva_cita = {
                            "cedula_paciente": cedula_paciente, 
                            "nombre": nombre_paciente,
                            "fecha": fecha,
                            "motivo": motivo
                        }
                        citas.append(nueva_cita)
                        print("\n Cita agendada.")
                        return citas 
                        
            except ValueError:
                print("\n Error: Use números.")

    except ValueError:
        print("\n Error: ID inválido.")

    return citas

def cancelar_cita(citas: list) -> list:
    print("\n       CANCELAR CITA      ")
    try:
        cedula_paciente = int(input("\n Ingrese ID del paciente: "))
        
        for cita in citas:
            if cita["cedula_paciente"] == cedula_paciente:
                citas.remove(cita)
                print("\n Cita eliminada.")
                return citas 
        
        print("\n No se encontró cita para ese ID.")

    except ValueError:
        print("\n Error: ID inválido.")
        
    return citas

def ver_agenda(citas: list):
    print("\n      AGENDA MÉDICA      ")
    if citas == []:
        print("\n No hay citas programadas.")
    else:
        for cita in citas:
            print(f"Fecha: {cita['fecha']} | Paciente: {cita['nombre']} | Motivo: {cita['motivo']}")

def programa_principal():
    diccionario_pacientes = {} 
    lista_citas = []      
    opcion = 0

    while opcion != 5:
        print("\n1. Registrar paciente")
        print("2. Agendar cita")
        print("3. Cancelar cita")
        print("4. Ver agenda")
        print("5. Salir")
        
        try:
            opcion = int(input("Seleccione una opción: "))
            
            if opcion == 1:
                diccionario_pacientes = registrar_paciente(diccionario_pacientes)
            elif opcion == 2:
                lista_citas = agendar_cita(diccionario_pacientes, lista_citas)
            elif opcion == 3:
                lista_citas = cancelar_cita(lista_citas)
            elif opcion == 4:
                ver_agenda(lista_citas)
            elif opcion == 5:
                print("Saliendo...")
            else:
                print("Opción no válida.")
        except ValueError:
            print("Error: Ingrese un número.")

programa_principal()