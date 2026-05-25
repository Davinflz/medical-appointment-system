import json
import os
import random


CLIENTES_FILE="CLIENTES.JSON"
PROFESIONALES_FILE="PROFESIONALES.JSON"

def cargar_datos(archivos):
    if not os.path.exists(archivos):
        return []
    with open(archivos, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            print(f" El archivo {archivos} está vacío o malformado. Se usará una lista vacía.")
            return []

    
def guardar_datos(archivos,datos):
    with open (archivos, "w") as f: 
        json.dump(datos, f, indent=4) 
        


def registro_clientes():
    clientes=cargar_datos(CLIENTES_FILE)
    profesionales=cargar_datos(PROFESIONALES_FILE)
    
    
    
    print("\n Registro de clientes:")
    nombre=input("Nombre completo: ")
    while True:
        email = input("Email: ")
        if any(c["email"] == email for c in clientes) or any(p["email"] == email for p in profesionales):
            print("Ese email ya está registrado. Por favor, ingresá otro.")
        else:
            break 
        
    clave=input("Contraseña: ")
    
    
    
    
    nuevo={
         "nombre": nombre,
        "email": email,
        "clave": clave
    }
    clientes.append(nuevo)
    guardar_datos(CLIENTES_FILE, clientes)
    print("Cliente registrado")
    return nuevo
     

def pedir_entero(msg, minimo, maximo):
    entrada = input(msg)
    if not entrada.isdigit():
        print(" Debe ser un número.")
        return pedir_entero(msg, minimo, maximo)
    numero = int(entrada)
    if not (minimo <= numero <= maximo):
        print(f" Número fuera de rango ({minimo}-{maximo})")
        return pedir_entero(msg, minimo, maximo)
    return numero


def registrar_profesional():
    profesionales = cargar_datos(PROFESIONALES_FILE)
    clientes=cargar_datos(CLIENTES_FILE)

    
    print("\n Registro de Profesional")
    nombre = input("Nombre completo: ").strip()
    while True:
        email = input("Email: ")
        if any(c["email"] == email for c in clientes) or any(p["email"] == email for p in profesionales):
            print("Ese email ya está registrado. Por favor, ingresá otro.")
        else:
            break 
    
    clave = input("Clave: ").strip()
    especialidad = input("Especialidad: ").strip()
    precio = pedir_entero("Precio por consulta: $", 0, 1000000)

    
    nuevo_profesional = {
        "id": str(random.randint(0000,9999)),
        "nombre": nombre,
        "email": email,
        "clave": clave,
        "especialidad": especialidad,
        "precio": precio,
        "Turno": []
    }

    profesionales.append(nuevo_profesional)
    guardar_datos(PROFESIONALES_FILE, profesionales)
    print("✅ Profesional registrado correctamente.")



def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)

def validar_fecha(dia, mes, anio):
    if mes < 1 or mes > 12:
        return False
    if dia < 1:
        return False
    if mes == 2:
        max_dia = 29 if es_bisiesto(anio) else 28
    elif mes in [4, 6, 9, 11]:
        max_dia = 30
    else:
        max_dia = 31
    return dia <= max_dia



def login():
    print("\n Iniciar sesion")
    email=input("Email: ")
    clave= input("Clave: ")
    
    clientes=cargar_datos(CLIENTES_FILE)
    for c in clientes:
        if c["email"]== email and c["clave"]==clave:
             print(f" Bienvenido/a {c['nombre']} (cliente)")
             return "cliente", c
        
        
    profesionales=cargar_datos(PROFESIONALES_FILE)
    for p in profesionales:
        if p["email"]== email and p["clave"]==clave:
          print(f"Bienvenido/a {p['nombre']} (profesional)")
          return "profesional", p

    print("Usuario no encontrado. Necesitás registrarte para continuar.")
    tipo = input("¿Querés registrarte como cliente o profesional?: ").lower()

    if tipo == "cliente":
        nuevo_usuario = registro_clientes()
        return "cliente", nuevo_usuario

    elif tipo == "profesional":
        nuevo_usuario = registrar_profesional()
        return "profesional", nuevo_usuario
    else:
        print(" Rol no válido. Volvé a intentarlo.")
        return None, None

  
  
  
  
def ver_profesional_por_especialidad():
    profesionales = cargar_datos(PROFESIONALES_FILE)
    if not profesionales:
        print("No hay profesionales cargados.")
        return

    especialidades = list(set(p["especialidad"] for p in profesionales if "especialidad" in p))
    if not especialidades:
        print("No se encontraron especialidades.")
        return

    print("Especialidades disponibles:")
    for i, esp in enumerate(especialidades, 1):
        print(f"{i}. {esp}")

    try:
        opcion = int(input("Ingrese el número de especialidad: "))
        if opcion < 1 or opcion > len(especialidades):
            print("Opción inválida.")
            return
    except ValueError:
        print("Por favor, ingrese un número válido.")
        return

    especialidad_elegida = especialidades[opcion - 1]
    print(f"\nProfesionales en {especialidad_elegida}:")
    for p in profesionales:
        if p.get("especialidad") == especialidad_elegida:
            print(f"- {p['nombre']} (${p['precio']})")






def mostrar_turnos_de_profesionales_por_especialidad():
    profesionales=cargar_datos(PROFESIONALES_FILE)
    especialidades=list(set(p["especialidad"]for p in profesionales))
    
    print(f"Especialidades disponibles")
    for i, esp in enumerate(especialidades,1):
        print(f"{i}.{esp}")
        
    
    opcion=int(input("Elegir el numero de especialidades:"))
    especialidad_elegida=especialidades[opcion-1]
    print(f"\nProfesionales en {especialidad_elegida}:")
    for p in profesionales:
        if p["especialidad"] == especialidad_elegida:
            print(f"- {p['nombre']} (${p['precio']})")
            for t in p["Turno"]:
                print(f"ID: {t['id_turno']} - {t['Dia']}/{t['Mes']}/{t['Año']} {t['Hora']}")
                
                
                
def sacar_turno(cliente_email):
    profesionales = cargar_datos(PROFESIONALES_FILE)
    turnos_disponibles = []

    print("\n Turnos disponibles para reservar:")
    for prof in profesionales:
        for turno in prof["Turno"]:
            turnos_disponibles.append({
                "profesional": prof,
                "turno": turno
            })
            num = len(turnos_disponibles)
            print(f"{num}. {prof['nombre']} - {turno['Dia']}/{turno['Mes']}/{turno['Año']} {turno['Hora']}")

    if not turnos_disponibles:
        print(" No hay turnos disponibles.")
        return

    try:
        seleccion = int(input("\nElegí el número del turno que querés reservar: "))
        if seleccion < 1 or seleccion > len(turnos_disponibles):
            print("⚠️ Número inválido.")
            return
    except ValueError:
        print("⚠️ Ingresá un número válido.")
        return

    elegido = turnos_disponibles[seleccion - 1]
    turno = elegido["turno"]
    profesional = elegido["profesional"]

    
    turnos_tomados = cargar_datos("TURNOS_TOMADOS.JSON")
    turnos_tomados.append({
        "cliente_email": cliente_email,
        "profesional_email": profesional["email"],
        "turno": turno
    })
    guardar_datos("TURNOS_TOMADOS.JSON", turnos_tomados)

   
    for p in profesionales:
        if p["email"] == profesional["email"]:
            p["Turno"] = [t for t in p["Turno"] if t != turno]
            break
    guardar_datos(PROFESIONALES_FILE, profesionales)

    print("✅ Turno reservado correctamente.")


    
    
def ver_turnos_reservados(email):
    turnos = cargar_datos("TURNOS_TOMADOS.JSON")
    clientes = cargar_datos(CLIENTES_FILE)

    encontrados = [t for t in turnos if t["profesional_email"] == email]

    if not encontrados:
        print("📭 No tenés turnos reservados.")
        return

    print("\n📅 Turnos reservados con vos:")
    for i, t in enumerate(encontrados, 1):
        fecha = f"{t['turno']['Dia']}/{t['turno']['Mes']}/{t['turno']['Año']}"
        hora = t['turno']['Hora']
        cliente_email = t['cliente_email']

        
        nombre_cliente = next((c["nombre"] for c in clientes if c["email"] == cliente_email), cliente_email)

        print(f"{i}.  Cliente: {nombre_cliente} - Fecha: {fecha} - Hora: {hora}")




def cancelar_turno(cliente_email):
    turnos = cargar_datos("TURNOS_TOMADOS.JSON")
    profesionales = cargar_datos(PROFESIONALES_FILE)

    encontrados = [t for t in turnos if t["cliente_email"] == cliente_email]

    if not encontrados:
        print(" No tenés turnos reservados.")
        return

    print("\n Turnos reservados:")
    for i, t in enumerate(encontrados, 1):
        fecha = f"{t['turno']['Dia']}/{t['turno']['Mes']}/{t['turno']['Año']}"
        hora = t['turno']['Hora']
        prof_email = t['profesional_email']
        print(f"{i}. Profesional: {prof_email} - Fecha: {fecha} {hora}")

    try:
        seleccion = int(input("Elegí el número del turno que querés cancelar: "))
        if seleccion < 1 or seleccion > len(encontrados):
            print(" Número inválido.")
            return
    except ValueError:
        print(" Ingresá un número válido.")
        return

    turno_a_cancelar = encontrados[seleccion - 1]

   
    for p in profesionales:
        if p["email"] == turno_a_cancelar["profesional_email"]:
            p["Turno"].append(turno_a_cancelar["turno"])
            break

    
    turnos.remove(turno_a_cancelar)
    guardar_datos("TURNOS_TOMADOS.JSON", turnos)
    guardar_datos(PROFESIONALES_FILE, profesionales)

    print("❌ Turno cancelado correctamente.")


def actualizar_cliente(cliente_email):
    clientes = cargar_datos(CLIENTES_FILE)
    for c in clientes:
        if c["email"] == cliente_email:
            print("Actualización de datos (dejá vacío si no querés cambiar):")
            nuevo_nombre = input("Nuevo nombre: ") or c["nombre"]
            nueva_clave = input("Nueva clave: ") or c["clave"]

            c["nombre"] = nuevo_nombre
            c["clave"] = nueva_clave
            guardar_datos(CLIENTES_FILE, clientes)
            print("✅ Datos actualizados.")
            return
    print("Cliente no encontrado.")



def eliminar_cuenta_cliente(cliente_email):
    clientes = cargar_datos(CLIENTES_FILE)
    clientes = [c for c in clientes if c["email"] != cliente_email]
    guardar_datos(CLIENTES_FILE, clientes)
    print("❌ Cuenta eliminada correctamente.")




def ver_turnos_disponibles(email):
    profesionales=cargar_datos(PROFESIONALES_FILE)
    for p in profesionales:
        if p["email"]==email:
            print(f"\n Turnos disponibles de {p['nombre']}:")
            
            for t in p["Turno"]:
                if "id_turno" in t:
                    print(f"  ID: {t['id_turno']} - {t['Dia']}/{t['Mes']}/{t['Año']} {t['Hora']}")
                else:
                    print(f"  (Sin ID) - {t['Dia']}/{t['Mes']}/{t['Año']} {t['Hora']}")

        
def agregar_turnos(email):
    profesionales = cargar_datos(PROFESIONALES_FILE)
    dias_semana = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]

    for p in profesionales:
        if p["email"] == email:
            print("\nAgregar turnos automáticos")
            mes = pedir_entero("Mes (1-12): ", 1, 12)
            anio = pedir_entero("Año (desde 2024): ", 2024, 2100)

            tipo = input("¿Querés agregar turnos para un solo día o para todo el mes? (uno/todo): ").strip().lower()

            if tipo == "uno":
                dia = pedir_entero("Día del mes (1-31): ", 1, 31)
                if not validar_fecha(dia, mes, anio):
                    print("⚠️ Fecha inválida.")
                    return

                cantidad = pedir_entero("¿Cuántos turnos querés cargar ese día?: ", 1, 10)
                horarios = []
                while len(horarios) < cantidad:
                    hora = input(f"Ingresá horario {len(horarios)+1} (HH:MM): ").strip()
                    if hora in horarios:
                        print("⚠️ Ese horario ya fue ingresado.")
                        continue
                    horarios.append(hora)

                turnos_a_agregar = []
                for hora in horarios:
                    ya_existe = any(t["Dia"] == dia and t["Mes"] == mes and t["Año"] == anio and t["Hora"] == hora for t in p["Turno"])
                    if not ya_existe:
                        turnos_a_agregar.append({
                            "id_turno": str(random.randint(1000, 9999)),
                            "Hora": hora,
                            "Dia": dia,
                            "Mes": mes,
                            "Año": anio
                        })

            elif tipo == "todo":
                print("Días de la semana:")
                for i, d in enumerate(dias_semana, 1):
                    print(f"{i}. {d.capitalize()}")
                dia_semana = pedir_entero("Elegí un día (1-7): ", 1, 7)

                cantidad = pedir_entero("¿Cuántos turnos distintos querés por ese día?: ", 1, 10)
                horarios = []
                while len(horarios) < cantidad:
                    hora = input(f"Ingresá el horario del turno {len(horarios)+1} (HH:MM): ").strip()
                    if hora in horarios:
                        print("⚠️ Ese horario ya fue ingresado.")
                        continue
                    horarios.append(hora)

                turnos_a_agregar = []
                for dia in range(1, 32):
                    if not validar_fecha(dia, mes, anio):
                        continue

                    
                    q = dia
                    m = mes
                    y = anio
                    if m < 3:
                        m += 12
                        y -= 1
                    K = y % 100
                    J = y // 100
                    h = (q + 13*(m + 1)//5 + K + K//4 + J//4 + 5*J) % 7
                    dia_actual = ((h + 5) % 7) + 1

                    if dia_actual == dia_semana:
                        for hora in horarios:
                            ya_existe = any(t["Dia"] == dia and t["Mes"] == mes and t["Año"] == anio and t["Hora"] == hora for t in p["Turno"])
                            if not ya_existe:
                                turnos_a_agregar.append({
                                    "id_turno": str(random.randint(1000, 9999)),
                                    "Hora": hora,
                                    "Dia": dia,
                                    "Mes": mes,
                                    "Año": anio
                                })
            else:
                print("⚠️ Opción no válida.")
                return

            if not turnos_a_agregar:
                print("⚠️ No hay turnos nuevos para agregar (todos ya existen).")
                return

            print("\n📋 Turnos a agregar:")
            for t in turnos_a_agregar:
                print(f"- {t['Dia']:02d}/{t['Mes']:02d}/{t['Año']} a las {t['Hora']}")

            confirmacion = input("\n¿Confirmás la carga de estos turnos? (s/n): ").strip().lower()
            if confirmacion != "s":
                print("❌ Carga cancelada.")
                return

            p.setdefault("Turno", []).extend(turnos_a_agregar)
            guardar_datos(PROFESIONALES_FILE, profesionales)
            print(f"✅ Se agregaron {len(turnos_a_agregar)} turnos correctamente.")
            return
    print("Profesional no encontrado.")

  
def eliminar_turno(email):
      profesionales = cargar_datos(PROFESIONALES_FILE)
      for p in profesionales:
          if not p["Turno"]:
              print("No hay turnos disponibles")
              return
          elif p["email"] == email:
            ver_turnos_disponibles(email)
            id_borrar = input("Ingresá el ID del turno que querés eliminar: ")
            p["Turno"] = [t for t in p["Turno"] if t["id_turno"] != id_borrar]
            guardar_datos(PROFESIONALES_FILE, profesionales)
            print("✅ Turno eliminado.")
            return




def ver_turnos_reservados(cliente_email):
    turnos = cargar_datos("TURNOS_TOMADOS.JSON")
    profesionales = cargar_datos(PROFESIONALES_FILE)
    encontrados = [t for t in turnos if t["cliente_email"] == cliente_email]
    if not encontrados:
        print(" No tenés turnos reservados.")
        return

    print("\n Tus turnos reservados:")
    for i, t in enumerate(encontrados, 1):
        fecha = f"{t['turno']['Dia']}/{t['turno']['Mes']}/{t['turno']['Año']}"
        hora = t['turno']['Hora']
        prof_email = t['profesional_email']
        nombre_prof = next((p["nombre"] for p in profesionales if p["email"] == prof_email), prof_email)
        print(f"{i}.  Profesional: {nombre_prof} - Fecha: {fecha} - Hora: {hora}")


def cambiar_precio(email):
    profesionales = cargar_datos(PROFESIONALES_FILE)
    for p in profesionales:
        if p["email"] == email:
            nuevo_precio = pedir_entero("Nuevo precio por consulta ($): ", 0, 100000)
            p["precio"] = nuevo_precio
            guardar_datos(PROFESIONALES_FILE, profesionales)
            print("✅ Precio actualizado.")
            return
        else:
            print("⚠️ Precio inválido.")
            
def actualizar_datos_profesional(email):
    profesionales = cargar_datos(PROFESIONALES_FILE)
    for p in profesionales:
        if p["email"] == email:
            print("Actualización de datos (dejá vacío si no querés cambiar):")
            nuevo_nombre = input("Nuevo nombre: ") or p["nombre"]
            nueva_clave = input("Nueva clave: ") or p["clave"]
            nueva_esp = input("Nueva especialidad: ") or p["especialidad"]

            p["nombre"] = nuevo_nombre
            p["clave"] = nueva_clave
            p["especialidad"] = nueva_esp
            guardar_datos(PROFESIONALES_FILE, profesionales)
            print("✅ Datos actualizados.")
            return

def eliminar_cuenta_profesional(email):
    profesionales = cargar_datos(PROFESIONALES_FILE)
    profesionales = [p for p in profesionales if p["email"] != email]
    guardar_datos(PROFESIONALES_FILE, profesionales)
    print("❌ Cuenta eliminada correctamente.")


def menu_profesional(profesional):
    while True:
        print(f"\n Bienvenido/a {profesional['nombre']}(profesional)")
        print("1. Ver turnos disponibles")
        print("2. Agregar nuevos turnos")
        print("3. Eliminar un turno")
        print("4. Ver turnos reservados")
        print("5. Cambiar precio por consulta")
        print("6. Actualizar mis datos")
        print("7. Eliminar mi cuenta")
        print("8. Cerrar sesión")

        opcion = input("Elegí una opción: ")

        if opcion == "1":
            ver_turnos_disponibles(profesional["email"])
        elif opcion == "2":
            agregar_turnos(profesional["email"])
        elif opcion == "3":
            eliminar_turno(profesional["email"])
        elif opcion == "4":
            ver_turnos_reservados(profesional["email"])
        elif opcion == "5":
            cambiar_precio(profesional["email"])
        elif opcion == "6":
            actualizar_datos_profesional(profesional["email"])
        elif opcion == "7":
            eliminar_cuenta_profesional(profesional["email"])
            break
        elif opcion == "8":
            break
        else:
            print("⚠️ Opción no válida.")
    
    
def menu_cliente(cliente):
    while True:
        print(f"\n Bienvenido/a {cliente['nombre']} (cliente)")
        print("1. Ver profesionales por especialidad")
        print("2. Ver turnos disponibles")
        print("3. Reservar turno")
        print("4. Ver mis turnos")
        print("5. Cancelar turno")
        print("6. Actualizar mis datos")
        print("7. Eliminar mi cuenta")
        print("8. Cerrar sesión")

        opcion = input("Elegí una opción: ")

        if opcion == "1":
            ver_profesional_por_especialidad()
        elif opcion == "2":
            mostrar_turnos_de_profesionales_por_especialidad()
        elif opcion == "3":
            sacar_turno(cliente["email"])
        elif opcion == "4":
            ver_turnos_reservados(cliente["email"])
        elif opcion == "5":
            cancelar_turno(cliente["email"])
        elif opcion == "6":
            actualizar_cliente(cliente["email"])
        elif opcion == "7":
            eliminar_cuenta_cliente(cliente["email"])
            break
        elif opcion == "8":
            break
        else:
            print(" Opción inválida.")

def menu_inicio():
    while True:
        print("\n--- SISTEMA DE TURNOS ---")
        print("1. Iniciar sesión")
        print("2. Registrarse")
        print("3. Salir")

        opcion = input("Elegí una opción: ")

        if opcion == "1":
            rol, usuario = login()
            if rol=="cliente":
                menu_cliente(usuario)
            elif rol=="profesional":
                menu_profesional(usuario)
        
        elif opcion == "2":
            tipo = input("¿Sos cliente o profesional?: ").lower()
            if tipo == "cliente":
                registro_clientes()
            elif tipo == "profesional":
                registrar_profesional()
            else:
                print(" Rol no válido.")
        elif opcion == "3":
            print("¡Hasta luego!")
            exit()
        else:
            print(" Opción no válida.")
            
    
def main():
    rol, usuario = menu_inicio()

    

if __name__ == "__main__":
    main()