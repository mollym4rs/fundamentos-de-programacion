"""
Proyecto: Sistema de Gestión para Heladería "San Juan"
Alumna: Deisy Yamilet Martinez Martinez
Curso: Fundamentos de programación - Semana 7

Problema que resuelve:
    Una heladería necesita registrar las ventas de helados, consultar precios y
    existencias, y guardar su información en archivos de texto para que nada se
    pierda al cerrar el programa.

Regla de negocio: se pueden vender máximo 10 helados por sesión.
"""

import os
import time
from datetime import datetime

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# COLORES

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


# ARTE ASCII

print(f"""{CIAN}
 /$$   /$$           /$$                 /$$                     /$$
| $$  | $$          | $$                | $$                    |__/
| $$  | $$  /$$$$$$ | $$  /$$$$$$   /$$$$$$$  /$$$$$$   /$$$$$$  /$$
| $$$$$$$$ /$$__  $$| $$ |____  $$ /$$__  $$ /$$__  $$ /$$__  $$| $$
| $$__  $$| $$$$$$$$| $$  /$$$$$$$| $$  | $$| $$$$$$$$| $$  \\__/| $$
| $$  | $$| $$_____/| $$ /$$__  $$| $$  | $$| $$_____/| $$      | $$
| $$  | $$|  $$$$$$$| $$|  $$$$$$$|  $$$$$$$|  $$$$$$$| $$      | $$
|__/  |__/ \\_______/|__/ \\_______/ \\_______/ \\_______/|__/      |__/

  /$$$$$$                               /$$$$$
 /$$__  $$                             |__  $$
| $$  \\__/  /$$$$$$  /$$$$$$$             | $$ /$$   /$$  /$$$$$$  /$$$$$$$
|  $$$$$$  |____  $$| $$__  $$            | $$| $$  | $$ |____  $$| $$__  $$
 \\____  $$  /$$$$$$$| $$  \\ $$       /$$  | $$| $$  | $$  /$$$$$$$| $$  \\ $$
 /$$  \\ $$ /$$__  $$| $$  | $$      | $$  | $$| $$  | $$ /$$__  $$| $$  | $$
|  $$$$$$/|  $$$$$$$| $$  | $$      |  $$$$$$/|  $$$$$$/|  $$$$$$$| $$  | $$
 \\______/  \\_______/|__/  |__/       \\______/  \\______/  \\_______/|__/  |__
{RESET}""")


# IDENTIFICACIÓN, BIENVENIDA Y FECHA

def Identificar_Usuario():
    while True:
        nombre = input(f"{CIAN}\nIngresa tu nombre o nickname: {RESET}").strip()

        if nombre != "":
            saludo = "Bienvenido(a) a Helados \"San Juan\", " + nombre.title() + "."
            print(f"{VERDE}{saludo}{RESET}")
            return nombre.title()
        else:
            print(f"{ROJO}El nombre no puede estar vacío.{RESET}")


def Capturar_fecha():
    while True:
        texto_fecha = input(
            f"{CIAN}Ingresa la fecha de operación (dd/mm/aaaa): {RESET}"
        ).strip()

        try:
            fecha_dt = datetime.strptime(texto_fecha, "%d/%m/%Y")
            dia, mes, anio = fecha_dt.day, fecha_dt.month, fecha_dt.year
            Fecha = dia, mes, anio

            print(f"\nFecha registrada: {Fecha}")
            return Fecha

        except ValueError:
            print(
                f"{ROJO}Fecha inválida. Usa el formato dd/mm/aaaa "
                f"(ej. 25/11/2026).{RESET}"
            )


# PANTALLAS DE CARGA

def Tiempo_de_Carga():
    print(f"{VERDE_CLARO}Cargando...{RESET}")

    for i in range(11):
        porcentaje = i * 10
        barra = "■■" * i + "--" * (10 - i)

        print(f"\r[{barra}] {porcentaje}%", end="", flush=True)
        time.sleep(0.15)

    print()


def Tiempo_de_Carga2():
    print(f"{VERDE_CLARO}Cargando...{RESET}")

    for i in range(11):
        porcentaje = i * 10
        barra = "■■" * i + "--" * (10 - i)

        print(f"\r[{barra}] {porcentaje}%", end="", flush=True)
        time.sleep(0.05)

    print()


# INACTIVIDAD

def Verificar_Inactividad():
    while True:
        respuesta = input(
            f"\n{ROJO_CLARO}Inactividad detectada. "
            f"¿Deseas continuar? (si/no): {RESET}"
        ).strip().lower()

        if respuesta == "si":
            return True

        elif respuesta == "no":
            print(
                f"{AMARILLO_CLARO}Regresando a la pantalla de inicio...{RESET}"
            )
            return False

        else:
            print(f"{ROJO}Respuesta no válida. Escribe 'si' o 'no'.{RESET}")


def Simular_Inactividad():
    print(
        f"{AMARILLO}No elegiste ninguna opción. "
        f"Simulando inactividad...{RESET}"
    )

    for minuto in range(1, 11):
        print(f"Minuto {minuto} de 10 sin actividad...")
        time.sleep(0.3)

    return Verificar_Inactividad()


# ARCHIVOS DE TEXTO

def Preparar_Archivos(Fecha):
    dia, mes, anio = Fecha

    archivos_base = {
        "sabores.txt": (
            f"Fecha: {dia}/{mes}/{anio}\n"
            "vainilla-chocolate,20,35\n"
            "mango,20,32\n"
            "limon,20,30\n"
            "fresa-crema,20,35\n"
            "oreo,20,38\n"
            "fresa,20,32\n"
        ),

        "ventas.txt": f"Fecha: {dia}/{mes}/{anio} | === VENTAS ===\n",

        "precios.txt": (
            f"Fecha: {dia}/{mes}/{anio} | === PRECIOS ===\n"
            f"Fecha: {dia}/{mes}/{anio} | Cono sencillo: $30\n"
            f"Fecha: {dia}/{mes}/{anio} | Cono doble: $45\n"
        ),

        "pedidos.txt": (
            f"Fecha: {dia}/{mes}/{anio} | === PEDIDOS ===\n"
            f"Fecha: {dia}/{mes}/{anio} | Pedido ejemplo: 2 conos de oreo\n"
        )
    }

    for nombre_archivo, contenido in archivos_base.items():

        if not os.path.exists(nombre_archivo):
            try:
                with open(nombre_archivo, "w", encoding="utf-8") as f:
                    f.write(contenido)

            except OSError as error:
                print(
                    f"{ROJO}Error al crear '{nombre_archivo}': "
                    f"{error}{RESET}"
                )


def Cargar_Sabores():
    sabores = []

    try:
        with open("sabores.txt", "r", encoding="utf-8") as f:

            for linea in f:
                linea = linea.strip()

                if linea == "" or linea.startswith("Fecha"):
                    continue

                partes = linea.split(",")

                if len(partes) == 3:
                    sabores.append([
                        partes[0],
                        int(partes[1]),
                        int(partes[2])
                    ])

    except (OSError, ValueError) as error:
        print(
            f"{ROJO}No se pudo leer sabores.txt ({error}). "
            f"Se usarán sabores por defecto.{RESET}"
        )

    if not sabores:
        sabores = [
            ["vainilla-chocolate", 20, 35],
            ["mango", 20, 32],
            ["limon", 20, 30],
            ["fresa-crema", 20, 35],
            ["oreo", 20, 38],
            ["fresa", 20, 32]
        ]

    return sabores


# NUEVA FUNCIÓN: GUARDAR INVENTARIO

def Guardar_Sabores(sabores, Fecha):
    """Guarda las existencias actualizadas en sabores.txt con la fecha."""

    dia, mes, anio = Fecha

    try:
        with open("sabores.txt", "w", encoding="utf-8") as f:

            f.write(f"Fecha: {dia}/{mes}/{anio}\n")

            for sabor, cantidad, precio in sabores:
                f.write(f"{sabor},{cantidad},{precio}\n")

        print(
            f"{VERDE}Inventario actualizado correctamente "
            f"en sabores.txt.{RESET}"
        )

        return True

    except OSError as error:
        print(f"{ROJO}Error al guardar el inventario: {error}{RESET}")
        return False


# COMPRAR HELADOS

def Comprar_Helado(sabores, total_helados, Fecha):

    if total_helados >= 10:
        print(
            f"{AMARILLO}Se ha alcanzado el límite "
            f"de 10 helados vendidos.{RESET}"
        )
        return total_helados

    print(f"\n{CIAN}Sabores disponibles:{RESET}")

    for sabor, cantidad, precio in sabores:

        if cantidad > 0:
            print(f"- {sabor}: {cantidad} disponibles (${precio})")

    sabor_elegido = input(
        "Ingrese el sabor que desea comprar: "
    ).strip().lower()

    for i in range(len(sabores)):

        if sabores[i][0] == sabor_elegido:

            if sabores[i][1] > 0:

                sabores[i][1] -= 1
                total_helados += 1

                precio = sabores[i][2]
                dia, mes, anio = Fecha

                print(
                    f"{VERDE}Compraste un helado de "
                    f"{sabor_elegido} (${precio}).{RESET}"
                )

                print(
                    f"Restantes de {sabor_elegido}: "
                    f"{sabores[i][1]}"
                )

                print(f"Total vendidos: {total_helados}")

                # GUARDAR INVENTARIO DESPUÉS DE CADA VENTA
                Guardar_Sabores(sabores, Fecha)

                # GUARDAR VENTA EN ventas.txt
                try:
                    with open("ventas.txt", "a", encoding="utf-8") as f:
                        f.write(
                            f"Fecha: {dia}/{mes}/{anio} | "
                            f"Sabor: {sabor_elegido} | "
                            f"Precio: ${precio}\n"
                        )

                except OSError as error:
                    print(
                        f"{ROJO}Error al guardar venta: "
                        f"{error}{RESET}"
                    )

            else:
                print(
                    f"{AMARILLO}No hay más helados "
                    f"de {sabor_elegido}.{RESET}"
                )

            return total_helados

    print(f"{ROJO}Sabor no válido.{RESET}")
    return total_helados


# MOSTRAR PRECIOS

def Mostrar_Precios(sabores):

    print(
        f"\n{AMARILLO}========== PRECIOS DE HELADOS =========={RESET}"
    )

    for sabor, cantidad, precio in sabores:
        print(
            f"{sabor.title()}: ${precio} "
            f"(Disponibles: {cantidad})"
        )

    print(
        f"{AMARILLO}========================================{RESET}"
    )


# LEER ARCHIVOS

def Ver_Archivos_Txt():

    try:
        archivos = [
            a for a in os.listdir(".")
            if a.endswith(".txt")
        ]

    except OSError as error:
        print(f"{ROJO}Error al listar archivos: {error}{RESET}")
        return

    if not archivos:
        print(f"{AMARILLO}No hay archivos .txt disponibles.{RESET}")
        return

    print(f"\n{CIAN}Archivos .txt disponibles:{RESET}")

    for idx, nombre in enumerate(archivos, start=1):
        print(f"{idx}. {nombre}")

    elegido = input(
        "Escribe el nombre o número del archivo a leer: "
    ).strip()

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


# CREAR ARCHIVOS

def Crear_Archivo_Txt(Fecha):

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
            f.write(
                f"Fecha: {dia}/{mes}/{anio} | {texto}\n"
            )

        print(f"{VERDE}Archivo '{nombre}' creado.{RESET}")

    except PermissionError:
        print(f"{ROJO}Sin permisos para crear '{nombre}'.{RESET}")

    except OSError as error:
        print(
            f"{ROJO}Error al crear '{nombre}': {error}{RESET}"
        )


# AGREGAR REGISTROS

def Agregar_Registro_Txt(Fecha):

    try:
        archivos = [
            a for a in os.listdir(".")
            if a.endswith(".txt")
        ]

    except OSError as error:
        print(f"{ROJO}Error al listar archivos: {error}{RESET}")
        return

    if archivos:

        print(f"\n{CIAN}Archivos .txt disponibles:{RESET}")

        for idx, nombre in enumerate(archivos, start=1):
            print(f"{idx}. {nombre}")

    nombre = input(
        "Nombre del archivo .txt al que deseas agregar registro: "
    ).strip()

    if not nombre:
        print(f"{ROJO}Nombre vacío.{RESET}")
        return

    if not nombre.endswith(".txt"):
        nombre += ".txt"

    if not os.path.exists(nombre):
        print(
            f"{ROJO}El archivo '{nombre}' no existe.{RESET}"
        )
        return

    registro = input(
        "Escribe el registro a agregar: "
    ).strip()

    if not registro:
        print(
            f"{ROJO}El registro no puede estar vacío.{RESET}"
        )
        return

    dia, mes, anio = Fecha

    try:
        with open(nombre, "a", encoding="utf-8") as f:
            f.write(
                f"Fecha: {dia}/{mes}/{anio} | {registro}\n"
            )

        print(
            f"{VERDE}Registro agregado a '{nombre}'.{RESET}"
        )

    except PermissionError:
        print(
            f"{ROJO}Sin permisos para modificar '{nombre}'.{RESET}"
        )

    except OSError as error:
        print(
            f"{ROJO}Error al escribir en '{nombre}': {error}{RESET}"
        )


# PROGRAMA PRINCIPAL Y MENÚ

while True:

    usuario = Identificar_Usuario()

    Tiempo_de_Carga()

    Fecha = Capturar_fecha()

    Preparar_Archivos(Fecha)

    sabores = Cargar_Sabores()

    Menu = [
        ["1", "Comprar helado"],
        ["2", "Mostrar precios"],
        ["3", "Ver archivos .txt y leer uno"],
        ["4", "Crear archivo .txt nuevo"],
        ["5", "Agregar registro a archivo .txt"],
        ["6", "Salir"]
    ]

    total_helados = 0

    while True:

        print(
            f"{AMARILLO}\n============================================={RESET}"
        )

        print(
            f"{MAGENTA}\t  HELADOS \"SAN JUAN\" - MENÚ{RESET}"
        )

        print(
            f"{AMARILLO}---------------------------------------------{RESET}"
        )

        for fila in Menu:
            print(
                f"{AMARILLO}({fila[0]}) {RESET}"
                f"{MAGENTA_CLARO}{fila[1]}{RESET}"
            )

        print(
            f"{AMARILLO}---------------------------------------------{RESET}"
        )

        opcion = input(
            f"{CIAN}Ingresa una opción numérica del 1-6 "
            f"(o Enter vacío): {RESET}"
        ).strip()

        if opcion == "":

            if not Simular_Inactividad():
                break

            continue

        try:
            opcion_num = int(opcion)

        except ValueError:
            print(
                f"{ROJO}Opción inválida. "
                f"Escribe un número del 1 al 6.{RESET}"
            )
            continue

        if opcion_num == 1:

            Tiempo_de_Carga2()

            total_helados = Comprar_Helado(
                sabores, total_helados, Fecha
            )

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

            print(
                f"\n{VERDE}Gracias por visitar "
                f"Helados \"San Juan\", {usuario}.{RESET}"
            )

            print(
                f"Total de helados vendidos: {total_helados}"
            )

            print("¡Hasta pronto!")

            raise SystemExit

        else:
            print(
                f"{ROJO}Error, solo puedes ingresar "
                f"opciones del 1 - 6.{RESET}"
            )
            