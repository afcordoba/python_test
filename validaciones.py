import constantes
equipos = {}

def ingresar_opcion():
    return input(constantes.MENU_PRINCIPAL)


# GENERALES
def mostrar_errores_generales(opcion: str, rango_grupo: int):
    if not opcion.isdigit():
        print(constantes.ERROR_INPUT_INVALIDO)
        return True
    opcion = int(opcion)
    if not 1 <= opcion <= rango_grupo:
        print(constantes.ERROR_SELECCION_INVALIDA)
        return True
    return False


def volver_menu_principal(opcion):
    if opcion == "**":
        return True
    return False


def procesar_seleccion_numerica(
        input_str: str,
        numero_para_indice: int,
        num_minimo: int,
        num_maximo: int):

    lista_seleccion_user = input_str.split("-")
    indices_procesados = []

    for indice_jugador in lista_seleccion_user:
        indice_jugador = indice_jugador.strip()

        if indice_jugador == "" or not indice_jugador.isdigit():
            return None

        numero_indice_correcto = int(indice_jugador) + numero_para_indice

        if not num_minimo <= numero_indice_correcto <= num_maximo:
            mostrar_errores_generales(str(numero_indice_correcto), num_maximo)
            return None

        indices_procesados.append(numero_indice_correcto)

    return indices_procesados


def no_repetir_numeros_lista(lista: list):
    for numero in lista:
        if lista.count(numero) > 1:
            print(constantes.ERROR_INPUT_INVALIDO)
            return False
    return True


def verificar_existencia_equipos():
    if len(equipos) == 0:
        print(constantes.ERROR_SIN_EQUIPOS)
        return False
    return True


# CREACION EQUIPO
def validar_creacion_equipo(presupuesto):
    while True:
        nombre_equipo = input(constantes.INGRESAR_NOMBRE_EQUIPO).strip()
        if volver_menu_principal(nombre_equipo):
            return False
        nombre_sin_espacios = nombre_equipo.replace(" ", "")
        if nombre_equipo.isdigit() or not nombre_sin_espacios.isalpha() or len(
                nombre_equipo) > 50:
            print(constantes.ERROR_FORMATO_NOMBRE)

        elif nombre_equipo in equipos:
            print(constantes.ERROR_EQUIPO_EXISTENTE)

        else:
            equipos[nombre_equipo] = {"presupuesto": presupuesto}
            texto_final = constantes.MSG_EQUIPO_CREADO.format(
                nombre_equipo=nombre_equipo, presupuesto=presupuesto)
            print(texto_final)
            return False, equipos


# COMPRAR JUGADOR
def imprimir_equipos_disponibles():
    print(constantes.HEADER_EQUIPOS)
    equipos_ordenados = sorted(equipos.keys(), key=str.lower)
    for i, e in enumerate(equipos_ordenados, start=1):
        print(f"{i}. {e}")


def validar_seleccion_equipo():
    if verificar_existencia_equipos() is False:
        return False
    imprimir_equipos_disponibles()
    while True:
        seleccion_equipo = input(constantes.SELECCIONAR_EQUIPO)
        if volver_menu_principal(seleccion_equipo):
            return False
        if not mostrar_errores_generales(seleccion_equipo, len(equipos)):
            opcion = int(seleccion_equipo)
            equipos_ordenados = sorted(equipos.keys(), key=str.lower)
            nombre_elegido = equipos_ordenados[opcion - 1]
            presupuesto_del_equipo = equipos[nombre_elegido]["presupuesto"]
            print(
            constantes.EQUIPO_SELECCIONADO.format(nombre_elegido=nombre_elegido)
                )
            print(
            constantes.TEMPLATE_PRESUPUESTO.format(
            presupuesto=presupuesto_del_equipo
            )
            )
            return nombre_elegido


def mostrar_posiciones_al_user(datos_jugadores):
    while True:
        posicion_jugador_input = input(constantes.POSICIONES)
        if volver_menu_principal(posicion_jugador_input):
            return False
        max_posiciones = 5
        if posicion_jugador_input == "<":
            return None
        if posicion_jugador_input == "1":
            posicion_jugador = "Arquero"
        elif posicion_jugador_input == "2":
            posicion_jugador = "Defensor"
        elif posicion_jugador_input == "3":
            posicion_jugador = "Mediocampista"
        elif posicion_jugador_input == "4":
            posicion_jugador = "Delantero"
        else:
            mostrar_errores_generales(posicion_jugador_input, max_posiciones)
            continue
        lista_jugadores_dispobiles = []
        contador = 1
        for nombre_jugador, posicion, precio in sorted(datos_jugadores):
            if posicion == posicion_jugador:
                jugador = nombre_jugador, posicion, precio
                contador += 1
                lista_jugadores_dispobiles.append(jugador)
        return lista_jugadores_dispobiles


def imprimir_comprar_jugador(cant_j_pagina: int, lista: list):
    indice_inicio = 0

    while True:
        pagina = lista[indice_inicio: indice_inicio + cant_j_pagina]

        for n, (nombre_jugador, _, precio) in enumerate(pagina, start=1):
            print(f"{n}. {nombre_jugador} - {precio}")

        numero_compra = input(constantes.PAGINAS)

        if volver_menu_principal(numero_compra):
            return False

        if numero_compra == ">" and (indice_inicio + cant_j_pagina) < len(lista):
            indice_inicio += cant_j_pagina
            continue

        if numero_compra == "<" and indice_inicio > 0:
            indice_inicio -= cant_j_pagina
            continue

        if numero_compra.replace("-", "").isdigit():
            jugadores_elegidos = extraer_jugadores_seleccionados(numero_compra, pagina)
            if jugadores_elegidos is not None:
                return jugadores_elegidos

        print(constantes.ERROR_INPUT_INVALIDO)


def extraer_jugadores_seleccionados(input_usuario: str, pagina: list):
    jugadores_elegidos = []

    indices_compras = procesar_seleccion_numerica(
        input_usuario, -1, 0, len(pagina) - 1
    )

    if indices_compras is None:
        return None

    for i in indices_compras:
        jugadores_elegidos.append(pagina[i])

    return jugadores_elegidos


def verificar_jugadores_user(jugadores_elegidos, equipo, presupuesto):
    if "Jugadores_comprados" not in equipos[equipo]:
        equipos[equipo]["Jugadores_comprados"] = []

    for nombre_jugador, posicion, precio in jugadores_elegidos:
        if precio > presupuesto:
            print(constantes.ERROR_PRESUPUESTO_INSUFICIENTE)
            return None

        jugador_ya_existe = False
        for jugador in equipos[equipo]["Jugadores_comprados"]:
            if jugador[0] == nombre_jugador:
                jugador_ya_existe = True
                break

        if jugador_ya_existe:
            print(constantes.ERROR_JUGADOR_EXISTENTE.format(nombre_jugador=nombre_jugador))
            return None

        presupuesto -= precio
        equipos[equipo]["Jugadores_comprados"].append([nombre_jugador, posicion, precio])
        equipos[equipo]["presupuesto"] = presupuesto
        print(
            constantes.MSG_COMPRA_EXITOSA.format(
                nombre_jugador=nombre_jugador,
                nombre_equipo=equipo,
                presupuesto=presupuesto
            )
        )
    return equipos[equipo]["Jugadores_comprados"], presupuesto


# CREAR ALINEACION
def validar_formacion():
    while True:
        alineacion = input(constantes.INGRESAR_FORMACION)
        if volver_menu_principal(alineacion):
            return False
        if not alineacion.replace("-", "").isdigit():
            print(constantes.ERROR_INPUT_INVALIDO)
            continue
        alineacion_procesada = procesar_seleccion_numerica(
            alineacion, 0, 1, 8
        )
        if alineacion_procesada is None or sum(alineacion_procesada) != 10:
            print(constantes.ERROR_FORMACION_INVALIDA)
            continue
        return alineacion_procesada


def verificar_plantel_valido(nombre_equipo):
    posiciones = []
    for jugador in equipos[nombre_equipo]["Jugadores_comprados"]:
        posiciones.append(jugador[1])
    if len(equipos[nombre_equipo]["Jugadores_comprados"]) < 16 or "Arquero" not in posiciones:
        print(constantes.MSG_CANTIDAD_JUGADORES_INSUFICIENTE)
        return False
    return True


def validar_cant_alineacion(lista_alineacion, nombre_equipo):
    cantidad_defensores = 0
    cantidad_mediocampistas = 0
    cantidad_delanteros = 0
    for _, posicion, _ in equipos[nombre_equipo]["Jugadores_comprados"]:
        if posicion == "Defensor":
            cantidad_defensores += 1
        elif posicion == "Mediocampista":
            cantidad_mediocampistas += 1
        elif posicion == "Delantero":
            cantidad_delanteros += 1
    if cantidad_defensores < lista_alineacion[0]:
        print(constantes.ERROR_CANTIDAD_INVALIDA.format(cantidad=lista_alineacion[0]))
        return False

    if cantidad_mediocampistas < lista_alineacion[1]:
        print(constantes.ERROR_CANTIDAD_INVALIDA.format(cantidad=lista_alineacion[1]))
        return False

    if cantidad_delanteros < lista_alineacion[2]:
        print(constantes.ERROR_CANTIDAD_INVALIDA.format(cantidad=lista_alineacion[2]))
        return False

    return True


def agrupar_por_posicion(nombre_equipo):
    arqueros = []
    defensores = []
    mediocampistas = []
    delanteros = []
    posicion_dict = {
        "Arquero": arqueros,
        "Defensor": defensores,
        "Mediocampista": mediocampistas,
        "Delantero": delanteros
    }
    for nombre_jugador, posicion, precio in sorted(equipos[nombre_equipo]["Jugadores_comprados"]):
        if posicion in posicion_dict:
            datos_jugador = [nombre_jugador, posicion, precio]
            posicion_dict[posicion].append(datos_jugador)

    return posicion_dict


def output_titulares(posicion_dict: dict, lista_alineacion: list):
    categorias = [
        (posicion_dict["Arquero"], constantes.HEADER_ARQUERO, 1),
        (posicion_dict["Defensor"], constantes.HEADER_DEFENSORES, lista_alineacion[0]),
        (posicion_dict["Mediocampista"], constantes.HEADER_MEDIOCAMPISTAS, lista_alineacion[1]),
        (posicion_dict["Delantero"], constantes.HEADER_DELANTEROS, lista_alineacion[2])
    ]
    lista_ind_jugadores_selec = []
    for jugadores, header, cantidad in categorias:
        print(header)
        for indice, jugador in enumerate(jugadores, start=1):
            print(
                constantes.TEMPLATE_JUGADOR.format(
                    n=indice,
                    nombre_jugador=jugador[0]
                )
            )
        indices_obtenidos = obtener_indices_validos(jugadores, cantidad)
        if indices_obtenidos is False:
            return False
        lista_ind_jugadores_selec.append(indices_obtenidos)
    return lista_ind_jugadores_selec


def obtener_indices_validos(nombre_jugadores, cantidad):
    while True:
        seleccion_jugadores = input(
            constantes.SELECCION_JUGADOR_TEMPLATE.format(n=cantidad)
        )
        if volver_menu_principal(seleccion_jugadores):
            return False
        indices_obtenidos = procesar_seleccion_numerica(
            seleccion_jugadores, -1, 0, len(nombre_jugadores) - 1
        )
        if (indices_obtenidos is None or
            len(indices_obtenidos) != cantidad or
            not no_repetir_numeros_lista(indices_obtenidos)):
            print(constantes.ERROR_FORMACION_INVALIDA)
            continue
        return indices_obtenidos


def asignar_jugadores_alineacion(
        lista_ind_jugadores_selec,
        listas_pos_jugadores,
        nombre_equipo,
        titulares_suplentes,
        titular_reserva):

    if "Alineacion" not in equipos[nombre_equipo]:
        equipos[nombre_equipo]["Alineacion"] = {}

    equipos[nombre_equipo]["Alineacion"][titulares_suplentes] = []
    for lista_posicion, indices_jugadores in enumerate(lista_ind_jugadores_selec):
        for indice_jugador in indices_jugadores:
            jugador_seleccionado = listas_pos_jugadores[lista_posicion][indice_jugador]

            nombre_jugador = jugador_seleccionado[0]
            posicion = jugador_seleccionado[1]
            precio = jugador_seleccionado[2]

            equipos[nombre_equipo]["Alineacion"][titulares_suplentes].append(
                [nombre_jugador, posicion, precio, titular_reserva]
            )
    return equipos


def obtener_no_titulares(nombre_equipo):
    lista_no_titulares = []
    titulares_actuales = equipos[nombre_equipo]["Alineacion"]["Titulares"]
    nombres_titulares = {jugador[0] for jugador in titulares_actuales}

    for datos_jugador in equipos[nombre_equipo]["Jugadores_comprados"]:
        nombre_jugador = datos_jugador[0]
        if nombre_jugador not in nombres_titulares:
            lista_no_titulares.append(datos_jugador)

    return lista_no_titulares


def mostrar_no_titulares(lista_no_titulares):
    print(constantes.HEADER_SUPLENTES)
    for i, jugador in enumerate(lista_no_titulares, start=1):
        print(constantes.TEMPLATE_JUGADOR.format(n=i, nombre_jugador=jugador[0]))


def seleccionar_suplentes(lista_no_titulares, nombre_equipo):
    lista_ind_suplentes = []
    while True:
        seleccion_suplentes = input(constantes.SELECCION_SUPLENTES)
        if volver_menu_principal(seleccion_suplentes):
            return False
        indices_obtenidos = procesar_seleccion_numerica(
            seleccion_suplentes,
            -1,
            0,
            len(lista_no_titulares) - 1
        )
        if indices_obtenidos is not None:
            if len(indices_obtenidos) != 5:
                print(constantes.ERROR_CANTIDAD_INVALIDA.format(cantidad=5))
                continue
            if not no_repetir_numeros_lista(indices_obtenidos):
                continue
            lista_ind_suplentes.append(indices_obtenidos)
            asignar_jugadores_alineacion(
                lista_ind_suplentes,
                [lista_no_titulares],
                nombre_equipo,
                "Suplentes",
                "Suplente"
            )
            return True


def output_suplentes(nombre_equipo):
    lista_no_titulares = obtener_no_titulares(nombre_equipo)
    mostrar_no_titulares(lista_no_titulares)
    return seleccionar_suplentes(lista_no_titulares, nombre_equipo)


def clasificar_reserva(nombre_equipo):
    equipos[nombre_equipo]["Alineacion"]["Reservas"] = []

    titulares_actuales = equipos[nombre_equipo]["Alineacion"]["Titulares"]
    suplentes_actuales = equipos[nombre_equipo]["Alineacion"]["Suplentes"]

    nombres_titulares = {jugador[0] for jugador in titulares_actuales}
    nombres_suplentes = {jugador[0] for jugador in suplentes_actuales}

    for datos_jugador in equipos[nombre_equipo]["Jugadores_comprados"]:
        nombre_jugador = datos_jugador[0]

        if nombre_jugador not in nombres_titulares and nombre_jugador not in nombres_suplentes:
            equipos[nombre_equipo]["Alineacion"]["Reservas"].append(
                [datos_jugador[0], datos_jugador[1], datos_jugador[2], "Reserva"]
            )

    return True


def elegir_capitan(nombre_equipo):
    titulares_ordenados = sorted(equipos[nombre_equipo]["Alineacion"]["Titulares"])
    print(constantes.HEADER_TITULARES)
    for i, (nombre_jugador, _, _, _) in enumerate(titulares_ordenados, start=1):
        print(constantes.TEMPLATE_JUGADOR.format(n=i, nombre_jugador=nombre_jugador))
    indice_capitan = input(constantes.CAPITAN)
    if volver_menu_principal(indice_capitan):
        return False
    if not mostrar_errores_generales(indice_capitan, len(titulares_ordenados)):
        opcion = int(indice_capitan)
        capitan_elegido = titulares_ordenados[opcion - 1]
        equipos[nombre_equipo]["Alineacion"]["Capitan"] = capitan_elegido
        return True
    return False


# VER PLANTEL
def ver_plantel(nombre_equipo):
    while True:
        nombre_equipo = validar_seleccion_equipo()
        if nombre_equipo is False:
            return False
        if verificar_plantel_valido(nombre_equipo) is False:
            print(constantes.MSG_PLANTEL_VACIO)
            continue
        if "Alineacion" not in equipos[nombre_equipo]:
            print(constantes.MSG_PLANTEL_VACIO)
            continue
        presupuesto = equipos[nombre_equipo]["presupuesto"]
        print(constantes.TEMPLATE_PLANTEL.format(nombre_equipo=nombre_equipo, presupuesto=presupuesto))
        ordenar_plantel(nombre_equipo)
        return False


def ordenar_plantel(nombre_equipo):
    titulares = equipos[nombre_equipo]["Alineacion"]["Titulares"]
    suplentes = equipos[nombre_equipo]["Alineacion"]["Suplentes"]
    reservas = equipos[nombre_equipo]["Alineacion"]["Reservas"]

    lista_ordenada = []
    n = 1

    print(constantes.TITULARES)
    for nombre_jugador, posicion, precio, rol_actual in sorted(titulares):
        jugador = [nombre_jugador, posicion, precio, rol_actual]
        lista_ordenada.append(jugador)
        print(constantes.TEMPLATE_JUGADOR_PLANTEL.format(
            n=n, nombre_jugador=nombre_jugador, posicion=posicion,
            rol_actual=rol_actual, precio=precio))
        n += 1

    print(constantes.SUPLENTES)
    for nombre_jugador, posicion, precio, rol_actual in sorted(suplentes):
        jugador = [nombre_jugador, posicion, precio, rol_actual]
        lista_ordenada.append(jugador)
        print(constantes.TEMPLATE_JUGADOR_PLANTEL.format(
            n=n, nombre_jugador=nombre_jugador, posicion=posicion,
            rol_actual=rol_actual, precio=precio))
        n += 1

    print(constantes.RESERVAS)
    for nombre_jugador, posicion, precio, rol_actual in sorted(reservas):
        jugador = [nombre_jugador, posicion, precio, rol_actual]
        lista_ordenada.append(jugador)
        print(constantes.TEMPLATE_JUGADOR_PLANTEL.format(
            n=n, nombre_jugador=nombre_jugador, posicion=posicion,
            rol_actual=rol_actual, precio=precio))
        n += 1

    return lista_ordenada


# MOSTRAR ALINEACION
def mostrar_alineacion():
    while True:
        nombre_equipo = validar_seleccion_equipo()
        if not nombre_equipo:
            return False
        if not verificar_plantel_valido(nombre_equipo):
            print(constantes.MSG_PLANTEL_VACIO)
            continue
        if "Alineacion" not in equipos[nombre_equipo]:
            print(constantes.MSG_ALINEACION_INEXISTENTE)
            continue
        imprimir_formato_alineacion(nombre_equipo)
        return True


def obtener_alineacion_formateada(nombre_equipo):
    t_delanteros = []
    t_medioc = []
    t_defen = []
    t_arquero = []

    formacion = equipos[nombre_equipo]["Formacion"]
    titulares = equipos[nombre_equipo]["Alineacion"]["Titulares"]
    suplentes = equipos[nombre_equipo]["Alineacion"]["Suplentes"]
    capitan = equipos[nombre_equipo]["Alineacion"]["Capitan"][0]

    for nombre_jugador, posicion, _, _ in sorted(titulares):
        if posicion == "Delantero":
            t_delanteros.append(nombre_jugador)
        elif posicion == "Mediocampista":
            t_medioc.append(nombre_jugador)
        elif posicion == "Defensor":
            t_defen.append(nombre_jugador)
        elif posicion == "Arquero":
            t_arquero.append(nombre_jugador)

    return {
        "formacion": formacion,
        "delanteros": t_delanteros,
        "mediocampistas": t_medioc,
        "defensores": t_defen,
        "arquero": t_arquero,
        "capitan": capitan,
        "suplentes": suplentes
    }


def imprimir_formato_alineacion(nombre_equipo):
    datos_jugador = obtener_alineacion_formateada(nombre_equipo)

    print(f"La formación es: {'-'.join(str(posicion) for posicion in datos_jugador['formacion'])}")
    print("Los jugadores titulares son:")
    print(f"Delanteros: {' - '.join(datos_jugador['delanteros'])}")
    print(f"Mediocampistas: {' - '.join(datos_jugador['mediocampistas'])}")
    print(f"Defensores: {' - '.join(datos_jugador['defensores'])}")
    print(f"Arquero: {' - '.join(datos_jugador['arquero'])}")
    print(f"Capitán: {datos_jugador['capitan']}")

    print("Los suplentes son:")
    for i, (nombre, posicion, _, _) in enumerate(datos_jugador["suplentes"], start=1):
        print(f"{i}. {nombre} - [{posicion}]")


# VENDER JUGADOR
def obtener_equipo_valido():
    while True:
        nombre_equipo = validar_seleccion_equipo()
        if nombre_equipo is False:
            return False

        if verificar_plantel_valido(nombre_equipo) is False:
            print(constantes.MSG_PLANTEL_VACIO)
            continue

        if "Alineacion" not in equipos[nombre_equipo]:
            print(constantes.MSG_PLANTEL_VACIO)
            continue

        return nombre_equipo


def seleccionar_jugador_a_vender(nombre_equipo):
    presupuesto = equipos[nombre_equipo]["presupuesto"]
    print(constantes.TEMPLATE_PLANTEL.format(
        nombre_equipo=nombre_equipo,
        presupuesto=presupuesto
    ))

    lista_ordenada = ordenar_plantel(nombre_equipo)

    while True:
        seleccion = input(constantes.SELECCION_VENDER)

        if volver_menu_principal(seleccion):
            return False

        if mostrar_errores_generales(seleccion, len(lista_ordenada)):
            continue

        indice = int(seleccion) - 1
        return lista_ordenada[indice]


def output_vender_jugador():
    nombre_equipo = obtener_equipo_valido()
    if nombre_equipo is False:
        return False

    jugador = seleccionar_jugador_a_vender(nombre_equipo)
    if jugador is False:
        return False

    return nombre_equipo, jugador


def vender_jugador(nombre_equipo, jugador_elegido):
    nombre_jugador = jugador_elegido[0]
    rol_actual = jugador_elegido[3]

    equipo = equipos[nombre_equipo]

    equipo["Jugadores_comprados"] = [
        jugador for jugador in equipo["Jugadores_comprados"]
        if jugador[0] != nombre_jugador
    ]

    if rol_actual in ("Titular", "Suplente"):
        equipo.pop("Alineacion", None)
        equipo.pop("Formacion", None)
        equipo.pop("Capitan", None)

    elif rol_actual == "Reserva":
        if "Alineacion" in equipo and "Reservas" in equipo["Alineacion"]:
            equipo["Alineacion"]["Reservas"] = [
                jugador for jugador in equipo["Alineacion"]["Reservas"]
                if jugador[0] != nombre_jugador
            ]
    presupuesto = equipos[nombre_equipo]["presupuesto"]
    print(constantes.MSG_VENTA_EXITOSA.format(nombre_jugador=nombre_jugador, presupuesto=presupuesto))
    return True


# JUGADOR MAS UTILIZADO
def contar_jugadores_utilizados():
    conteo_por_posicion = {
        "Arquero": {},
        "Defensor": {},
        "Mediocampista": {},
        "Delantero": {}
    }

    for _, datos_equipo in equipos.items():
        if "Alineacion" not in datos_equipo:
            continue

        for categoria in ["Titulares", "Suplentes"]:
            if categoria not in datos_equipo["Alineacion"]:
                continue

            for nombre_jugador, posicion, _, _ in datos_equipo["Alineacion"][categoria]:
                if nombre_jugador not in conteo_por_posicion[posicion]:
                    conteo_por_posicion[posicion][nombre_jugador] = 0

                conteo_por_posicion[posicion][nombre_jugador] += 1

    return conteo_por_posicion


def mostrar_jugador_mas_utilizado(conteo_por_posicion):
    resultados = {
        "Arquero": "Sin datos",
        "Defensor": "Sin datos",
        "Mediocampista": "Sin datos",
        "Delantero": "Sin datos"
    }

    for posicion in conteo_por_posicion:
        if len(conteo_por_posicion[posicion]) == 0:
            print(constantes.MSG_NO_INFORMACION)
            continue

        max_cantidad = max(conteo_por_posicion[posicion].values())

        candidatos = []
        for nombre_jugador in conteo_por_posicion[posicion]:
            if conteo_por_posicion[posicion][nombre_jugador] == max_cantidad:
                candidatos.append(nombre_jugador)

        jugador_mas_utilizado = min(candidatos)

        resultados[posicion] = f"{jugador_mas_utilizado} ({max_cantidad} equipos)"

    print(constantes.TEMPLATE_ESTADISTICA_JUGADORES.format(
        arquero=resultados["Arquero"],
        defensor=resultados["Defensor"],
        mediocampista=resultados["Mediocampista"],
        delantero=resultados["Delantero"]
    ))


def ver_jugador_mas_utilizado():
    conteo_por_posicion = contar_jugadores_utilizados()
    mostrar_jugador_mas_utilizado(conteo_por_posicion)
