import validaciones
import constantes

def manejar_compra_jugador(nombre_equipo, presupuesto_inicial, datos_jugadores):
    lista_jugadores = validaciones.mostrar_posiciones_al_user(datos_jugadores)
    if lista_jugadores is False:
        return False

    intentar_compra = True

    while intentar_compra:
        seleccion_usuario = validaciones.imprimir_comprar_jugador(5, lista_jugadores)

        if seleccion_usuario is False:
            intentar_compra = False
            print(constantes.ERROR_COMPRA_INVALIDA)
            continue

        resultado_compra = validaciones.verificar_jugadores_user(
            seleccion_usuario, nombre_equipo, presupuesto_inicial
        )

        if resultado_compra is not None:
            intentar_compra = False

    return True


def manejar_alineacion(nombre_equipo):
    exito = True

    resultado_formacion = validaciones.validar_formacion()
    if resultado_formacion is False:
        exito = False

    if exito and not validaciones.verificar_plantel_valido(nombre_equipo):
        exito = False

    if exito and not validaciones.validar_cant_alineacion(resultado_formacion, nombre_equipo):
        exito = False

    if exito:
        listas_posiciones = validaciones.agrupar_por_posicion(nombre_equipo)
        indices_titulares = validaciones.output_titulares(listas_posiciones, resultado_formacion)

        if indices_titulares is False:
            exito = False

    if exito:
        validaciones.asignar_jugadores_alineacion(
            indices_titulares,
            list(listas_posiciones.values()),
            nombre_equipo,
            "Titulares",
            "Titular"
        )

    if exito and validaciones.output_suplentes(nombre_equipo) is False:
        exito = False

    if exito and validaciones.clasificar_reserva(nombre_equipo) is not True:
        exito = False

    if exito and validaciones.elegir_capitan(nombre_equipo) is not True:
        exito = False

    if exito:
        validaciones.equipos[nombre_equipo]["Formacion"] = resultado_formacion
        print(constantes.MSG_ALINEACION_GUARDADA.format(nombre_equipo=nombre_equipo))
        return True

    return False


# FUNCIONES AUXILIARES MENU
def procesar_compra(presupuesto_inicial, datos_jugadores):
    nombre_equipo = validaciones.validar_seleccion_equipo()
    if nombre_equipo is not False:
        manejar_compra_jugador(nombre_equipo, presupuesto_inicial, datos_jugadores)


def procesar_venta():
    venta_jugador = validaciones.output_vender_jugador()
    if venta_jugador is not False:
        nombre_equipo, jugador = venta_jugador
        validaciones.vender_jugador(nombre_equipo, jugador)


def procesar_alineacion():
    nombre_equipo = validaciones.validar_seleccion_equipo()
    if nombre_equipo is not False:
        manejar_alineacion(nombre_equipo)


def procesar_opcion(opcion_elegida, presupuesto_inicial, datos_jugadores):
    if opcion_elegida == "1":
        validaciones.validar_creacion_equipo(presupuesto_inicial)

    elif opcion_elegida == "2":
        procesar_compra(presupuesto_inicial, datos_jugadores)

    elif opcion_elegida == "3":
        procesar_venta()

    elif opcion_elegida == "4":
        validaciones.ver_plantel(None)

    elif opcion_elegida == "5":
        procesar_alineacion()

    elif opcion_elegida == "6":
        validaciones.mostrar_alineacion()

    elif opcion_elegida == "7":
        validaciones.ver_jugador_mas_utilizado()

    else:
        print(constantes.ERROR_INPUT_INVALIDO)


def ejecutar_opcion(opcion_elegida, presupuesto_inicial, datos_jugadores):
    if opcion_elegida == "8":
        print(constantes.MSG_FIN)
        return False

    procesar_opcion(opcion_elegida, presupuesto_inicial, datos_jugadores)
    return True


# MAIN
def main(datos_jugadores, presupuesto_inicial):
    while True:
        opcion_elegida = validaciones.ingresar_opcion()

        continuar_menu = ejecutar_opcion(
            opcion_elegida,
            presupuesto_inicial,
            datos_jugadores
        )
        if continuar_menu is False:
            return


if __name__ == "__main__":
    from data_set import DATASET_JUGADORES, PRESUPUESTO_INICIAL
    main(DATASET_JUGADORES, PRESUPUESTO_INICIAL)
