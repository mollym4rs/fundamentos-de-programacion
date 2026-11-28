"""
Proyecto: Sistema de Gestión para Heladería "San Juan"
Alumna: Deisy Yamilet Martinez Martinez
Curso: Fundamentos de programación - Semana 7

Problema que resuelve:
    Una heladería necesita registrar las ventas de helados, consultar precios y
    existencias, y guardar su información en archivos de texto para que nada se
    pierda al cerrar el programa.

Qué hace el programa:
    - Pide el nombre del usuario y da una bienvenida con operaciones de strings.
    - Muestra una pantalla de carga animada (máximo 5 segundos).
    - Pide la fecha de operación y la guarda en una tupla: Fecha = dia, mes, anio.
    - Menú guardado en una matriz y controlado con un while.
    - Simula inactividad si el usuario presiona Enter sin elegir opción.
    - Muestra, crea y agrega registros a archivos .txt, atrapando los errores.

Regla de negocio: se pueden vender máximo 10 helados por sesión.
"""

import os
import time
from datetime import datetime

# Hace que los .txt se creen/lean junto a este archivo, sin importar desde
# qué carpeta se ejecute el programa.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# -------------------------------------------------------------------------------------------
# Colores

RESET = "\033[0m"
ROJO = "\033[31m"
VERDE = "\033[32m"
AMARILLO = "\033[33m"
CIAN = "\033[36m"
ROJO_CLARO = "\033[91m"
VERDE_CLARO = "\033[92m"
AMARILLO_CLARO = "\033[93m"
MAGENTA = "\033[35m"
MAGENTA_CLARO = "\033[95m"


# -----------------------------------------------------------------------------------------
# Arte ASCII al inicio

print(f"""{CIAN}
 /$$   /$$           /$$                 /$$                     /$$          
| $$  | $$          | $$                | $$                    |__/          
| $$  | $$  /$$$$$$ | $$  /$$$$$$   /$$$$$$$  /$$$$$$   /$$$$$$  /$$  /$$$$$$ 
| $$$$$$$$ /$$__  $$| $$ |____  $$ /$$__  $$ /$$__  $$ /$$__  $$| $$ |____  $$
| $$__  $$| $$$$$$$$| $$  /$$$$$$$| $$  | $$| $$$$$$$$| $$  \\__/| $$  /$$$$$$$
| $$  | $$| $$_____/| $$ /$$__  $$| $$  | $$| $$_____/| $$      | $$ /$$__  $$
| $$  | $$|  $$$$$$$| $$|  $$$$$$$|  $$$$$$$|  $$$$$$$| $$      | $$|  $$$$$$$
|__/  |__/ \\_______/|__/ \\_______/ \\_______/ \\_______/|__/      |__/ \\_______/
                                                                              
  /$$$$$$                               /$$$$$                                
 /$$__  $$                             |__  $$                                
| $$  \\__/  /$$$$$$  /$$$$$$$             | $$ /$$   /$$  /$$$$$$  /$$$$$$$   
|  $$$$$$  |____  $$| $$__  $$            | $$| $$  | $$ |____  $$| $$__  $$  
 \\____  $$  /$$$$$$$| $$  \\ $$       /$$  | $$| $$  | $$  /$$$$$$$| $$  \\ $$  
 /$$  \\ $$ /$$__  $$| $$  | $$      | $$  | $$| $$  | $$ /$$__  $$| $$  | $$  
|  $$$$$$/|  $$$$$$$| $$  | $$      |  $$$$$$/|  $$$$$$/|  $$$$$$$| $$  | $$  
 \\______/  \\_______/|__/  |__/       \\______/  \\______/  \\_______/|__/  |__/  {RESET}""")


# -----------------------------------------------------------------------------------------
# Identificación, bienvenida y fecha

def Identificar_Usuario():
    """Solicita el nombre o nickname del usuario y muestra una bienvenida formal."""
    while True:
        nombre = input(f"{CIAN}\nIngresa tu nombre o nickname: {RESET}").strip()
        if nombre != "":
            # Bienvenida armada con concatenación (+) y title()
            saludo = "Bienvenido(a) a Helados \"San Juan\", " + nombre.title() + "."
            print(f"{VERDE}{saludo}{RESET}")
            return nombre.title()
        else:
            print(f"{ROJO}El nombre no puede estar vacío.{RESET}")


def Capturar_fecha():
    """Solicita la fecha dd/mm/aaaa, la valida y la devuelve en tupla Fecha = dia, mes, anio."""
    while True:
        texto_fecha = input(f"{CIAN}Ingresa la fecha de operación (dd/mm/aaaa): {RESET}").strip()
        try:
            # strptime lanza ValueError si el formato o la fecha no son válidos
            fecha_dt = datetime.strptime(texto_fecha, "%d/%m/%Y")
            dia, mes, anio = fecha_dt.day, fecha_dt.month, fecha_dt.year
            Fecha = dia, mes, anio  # tupla exactamente como lo pide la actividad
            print(f"\nFecha registrada: {Fecha}")
            return Fecha
        except ValueError:
            print(f"{ROJO}Fecha inválida. Usa el formato dd/mm/aaaa (ej. 25/11/2026).{RESET}")


# -------------------------------------------------------------------------------------------
# Pantallas de carga

def Tiempo_de_Carga():
    """Pantalla de carga inicial: barra animada que dura menos de 5 segundos."""
    print(f"{VERDE_CLARO}Cargando...{RESET}")
    for i in range(11):
        porcentaje = i * 10
        barra = "■■" * i + "--" * (10 - i)
        # \r regresa el cursor al inicio de la línea para "mover" la barra
        print(f"\r[{barra}] {porcentaje}%", end="", flush=True)
        time.sleep(0.15)
    print()


def Tiempo_de_Carga2():
    """Barra de carga rápida que se usa al entrar a cada opción del menú."""
    print(f"{VERDE_CLARO}Cargando...{RESET}")
    for i in range(11):
        porcentaje = i * 10
        barra = "■■" * i + "--" * (10 - i)
        print(f"\r[{barra}] {porcentaje}%", end="", flush=True)
        time.sleep(0.05)
    print()


# ----------------------------------------------------------------------------------------------
# Inactividad (simulada)

def Verificar_Inactividad():
    """Pregunta si continúa tras la inactividad. 'si' = True (vuelve al menú), 'no' = False (inicio)."""
    while True:
        respuesta = input(f"\n{ROJO_CLARO}Inactividad detectada. ¿Deseas continuar? (si/no): {RESET}").strip().lower()

        if respuesta == "si":
            return True
        elif respuesta == "no":
            print(f"{AMARILLO_CLARO}Regresando a la pantalla de inicio...{RESET}")
            return False
        else:
            # Cualquier otra respuesta se vuelve a preguntar
            print(f"{ROJO}Respuesta no válida. Escribe 'si' o 'no'.{RESET}")


def Simular_Inactividad():
    """Simula 10 minutos de inactividad (1 vuelta del for = 1 minuto) y luego pregunta si continúa."""
    print(f"{AMARILLO}No elegiste ninguna opción. Simulando inactividad...{RESET}")
    for minuto in range(1, 11):
        print(f"Minuto {minuto} de 10 sin actividad...")
        time.sleep(0.3)  # pausa corta para que se note la simulación
    return Verificar_Inactividad()


# -----------------------------------------------------------------------------------------
# Persistencia en archivos .txt y lógica de helados

def Preparar_Archivos(Fecha):
    """Asegura los 4 archivos .txt base de la heladería, escribiendo la fecha en tupla."""
    dia, mes, anio = Fecha
    archivos_base = {
        "sabores.txt": (f"Fecha: {dia}/{mes}/{anio}\n"
                        "vainilla-chocolate,20,35\nmango,20,32\nlimon,20,30\n"
                        "fresa-crema,20,35\noreo,20,38\nfresa,20,32\n"),
        "ventas.txt": f"Fecha: {dia}/{mes}/{anio} | === VENTAS ===\n",
        "precios.txt": (f"Fecha: {dia}/{mes}/{anio} | === PRECIOS ===\n"
                        "Fecha: {0}/{1}/{2} | Cono sencillo: $30\n"
                        "Fecha: {0}/{1}/{2} | Cono doble: $45\n").format(dia, mes, anio),
        "pedidos.txt": (f"Fecha: {dia}/{mes}/{anio} | === PEDIDOS ===\n"
                        f"Fecha: {dia}/{mes}/{anio} | Pedido ejemplo: 2 conos de oreo\n"),
    }
    for nombre_archivo, contenido in archivos_base.items():
        if not os.path.exists(nombre_archivo):
            try:
                with open(nombre_archivo, "w", encoding="utf-8") as f:
                    f.write(contenido)
            except OSError as error:
                print(f"{ROJO}Error al crear '{nombre_archivo}': {error}{RESET}")


def Cargar_Sabores():
    """Lee sabores.txt (formato: sabor,cantidad,precio) y devuelve una lista de listas."""
    sabores = []
    try:
        with open("sabores.txt", "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                # Se salta la línea de fecha y las líneas vacías
                if linea == "" or linea.startswith("Fecha"):
                    continue
                partes = linea.split(",")
                if len(partes) == 3:
                    sabores.append([partes[0], int(partes[1]), int(partes[2])])
    except (OSError, ValueError) as error:
        print(f"{ROJO}No se pudo leer sabores.txt ({error}). Se usarán sabores por defecto.{RESET}")

    if not sabores:
        sabores = [
            ["vainilla-chocolate", 20, 35],
            ["mango", 20, 32],
            ["limon", 20, 30],
            ["fresa-crema", 20, 35],
            ["oreo", 20, 38],
            ["fresa", 20, 32],
        ]
    return sabores


def Comprar_Helado(sabores, total_helados, Fecha):
    """Registra la compra de un helado y la guarda en ventas.txt con la fecha en tupla."""
    if total_helados >= 10:
        print(f"{AMARILLO}Se ha alcanzado el límite de 10 helados vendidos.{RESET}")
        return total_helados

    print(f"\n{CIAN}Sabores disponibles:{RESET}")
    for sabor, cantidad, precio in sabores:
        if cantidad > 0:
            print(f"- {sabor}: {cantidad} disponibles (${precio})")

    sabor_elegido = input("Ingrese el sabor que desea comprar: ").strip().lower()

    for i in range(len(sabores)):
        if sabores[i][0] == sabor_elegido:
            if sabores[i][1] > 0:
                sabores[i][1] -= 1
                total_helados += 1
                precio = sabores[i][2]
                dia, mes, anio = Fecha

                print(f"{VERDE}Compraste un helado de {sabor_elegido} (${precio}).{RESET}")
                print(f"Restantes de {sabor_elegido}: {sabores[i][1]}")
                print(f"Total vendidos: {total_helados}")

                try:
                    # Modo "a": agrega al final sin borrar lo anterior
                    with open("ventas.txt", "a", encoding="utf-8") as f:
                        f.write(f"Fecha: {dia}/{mes}/{anio} | Sabor: {sabor_elegido} | Precio: ${precio}\n")
                except OSError as error:
                    print(f"{ROJO}Error al guardar venta: {error}{RESET}")
            else:
                print(f"{AMARILLO}No hay más helados de {sabor_elegido}.{RESET}")
            return total_helados

    print(f"{ROJO}Sabor no válido.{RESET}")
    return total_helados


def Mostrar_Precios(sabores):
    """Muestra precios y existencias de los helados."""
    print(f"\n{AMARILLO}========== PRECIOS DE HELADOS =========={RESET}")
    for sabor, cantidad, precio in sabores:
        print(f"{sabor.title()}: ${precio} (Disponibles: {cantidad})")
    print(f"{AMARILLO}========================================{RESET}")


def Ver_Archivos_Txt():
    """Lista los archivos .txt y muestra el contenido del archivo elegido."""
    try:
        archivos = [a for a in os.listdir(".") if a.endswith(".txt")]
    except OSError as error:
        print(f"{ROJO}Error al listar archivos: {error}{RESET}")
        return

    if not archivos:
        print(f"{AMARILLO}No hay archivos .txt disponibles.{RESET}")
        return

    print(f"\n{CIAN}Archivos .txt disponibles:{RESET}")
    for idx, nombre in enumerate(archivos, start=1):
        print(f"{idx}. {nombre}")

    elegido = input("Escribe el nombre o número del archivo a leer: ").strip()

    # Si escribió un número, se toma como posición en la lista; si no, como nombre
    if elegido.isdigit():
        pos = int(elegido) - 1
        if 0 <= pos < len(archivos):
            ruta = archivos[pos]
        else:
            print(f"{ROJO}Número fuera de rango.{RESET}")
            return
    else:
        ruta = elegido if elegido.endswith(".txt") else elegido + ".txt"

    try:
        with open(ruta, "r", encoding="utf-8") as f:
            contenido = f.read()
            print(f"\n--- {ruta} ---")
            print(contenido if contenido.strip() else "(Vacío)")
            print("----------------")
    except FileNotFoundError:
        print(f"{ROJO}El archivo '{ruta}' no existe.{RESET}")
    except PermissionError:
        print(f"{ROJO}Sin permisos para leer '{ruta}'.{RESET}")
    except OSError as error:
        print(f"{ROJO}Error al leer '{ruta}': {error}{RESET}")


def Crear_Archivo_Txt(Fecha):
    """Crea un archivo .txt nuevo incluyendo la fecha en tupla."""
    nombre = input("Nombre del nuevo archivo .txt: ").strip()

    if not nombre:
        print(f"{ROJO}El nombre no puede estar vacío.{RESET}")
        return

    if not nombre.endswith(".txt"):
        nombre += ".txt"

    if os.path.exists(nombre):
        print(f"{AMARILLO}Ese archivo ya existe.{RESET}")
        return

    texto = input("Escribe el contenido inicial: ").strip()
    dia, mes, anio = Fecha

    try:
        with open(nombre, "w", encoding="utf-8") as f:
            f.write(f"Fecha: {dia}/{mes}/{anio} | {texto}\n")
        print(f"{VERDE}Archivo '{nombre}' creado.{RESET}")
    except PermissionError:
        print(f"{ROJO}Sin permisos para crear '{nombre}'.{RESET}")
    except OSError as error:
        print(f"{ROJO}Error al crear '{nombre}': {error}{RESET}")


def Agregar_Registro_Txt(Fecha):
    """Agrega un registro al final de un archivo .txt existente sin borrar lo anterior."""
    try:
        archivos = [a for a in os.listdir(".") if a.endswith(".txt")]
    except OSError as error:
        print(f"{ROJO}Error al listar archivos: {error}{RESET}")
        return

    if archivos:
        print(f"\n{CIAN}Archivos .txt disponibles:{RESET}")
        for idx, nombre in enumerate(archivos, start=1):
            print(f"{idx}. {nombre}")

    nombre = input("Nombre del archivo .txt al que deseas agregar registro: ").strip()

    if not nombre:
        print(f"{ROJO}Nombre vacío.{RESET}")
        return

    if not nombre.endswith(".txt"):
        nombre += ".txt"

    if not os.path.exists(nombre):
        print(f"{ROJO}El archivo '{nombre}' no existe.{RESET}")
        return

    registro = input("Escribe el registro a agregar: ").strip()

    if not registro:
        print(f"{ROJO}El registro no puede estar vacío.{RESET}")
        return

    dia, mes, anio = Fecha

    try:
        with open(nombre, "a", encoding="utf-8") as f:
            f.write(f"Fecha: {dia}/{mes}/{anio} | {registro}\n")
        print(f"{VERDE}Registro agregado a '{nombre}'.{RESET}")
    except PermissionError:
        print(f"{ROJO}Sin permisos para modificar '{nombre}'.{RESET}")
    except OSError as error:
        print(f"{ROJO}Error al escribir en '{nombre}': {error}{RESET}")


# ------------------------------------------------------------------------------------
# Programa/Menú principal

# Ciclo externo, pantalla de inicio 
while True:
    usuario = Identificar_Usuario()
    Tiempo_de_Carga()
    Fecha = Capturar_fecha()
    Preparar_Archivos(Fecha)

    sabores = Cargar_Sabores()

    # Menu guardado en una lista de listas:
    Menu = [
        ["1", "Comprar helado"],
        ["2", "Mostrar precios"],
        ["3", "Ver archivos .txt y leer uno"],
        ["4", "Crear archivo .txt nuevo"],
        ["5", "Agregar registro a archivo .txt"],
        ["6", "Salir"],
    ]

    total_helados = 0

    # Ciclo interno: menú principal
    while True:
        print(f"{AMARILLO}\n============================================={RESET}")
        print(f"{MAGENTA}\t  HELADOS \"SAN JUAN\" - MENÚ{RESET}")
        print(f"{AMARILLO}---------------------------------------------{RESET}")
        # El menú se dibuja recorriendo la matriz
        for fila in Menu:
            print(f"{AMARILLO}({fila[0]}) {RESET}{MAGENTA_CLARO}{fila[1]}{RESET}")
        print(f"{AMARILLO}---------------------------------------------{RESET}")

        opcion = input(f"{CIAN}Ingresa una opción numérica del 1-6 (o Enter vacío): {RESET}").strip()

        # Enter sin elegir opción -> simula 10 minutos de inactividad
        if opcion == "":
            if not Simular_Inactividad():
                break  # "no": regresa a la pantalla de inicio
            continue   # "si": vuelve al menú

        try:
            opcion_num = int(opcion)
        except ValueError:
            print(f"{ROJO}Opción inválida. Escribe un número del 1 al 6.{RESET}")
            continue

        if opcion_num == 1:
            Tiempo_de_Carga2()
            total_helados = Comprar_Helado(sabores, total_helados, Fecha)

        elif opcion_num == 2:
            Tiempo_de_Carga2()
            Mostrar_Precios(sabores)

        elif opcion_num == 3:
            Tiempo_de_Carga2()
            Ver_Archivos_Txt()

        elif opcion_num == 4:
            Tiempo_de_Carga2()
            Crear_Archivo_Txt(Fecha)

        elif opcion_num == 5:
            Tiempo_de_Carga2()
            Agregar_Registro_Txt(Fecha)

        elif opcion_num == 6:
            print(f"\n{VERDE}Gracias por visitar Helados \"San Juan\", {usuario}.{RESET}")
            print(f"Total de helados vendidos: {total_helados}")
            print("¡Hasta pronto!")
            raise SystemExit

        else:
            print(f"{ROJO}Error, solo puedes ingresar opciones del 1 - 6.{RESET}")