"""Constantes globales para FundaDT."""

# ----- mensajes generales -----
MSG_FIN = "Finalizando..."

# ----- templates generales -----
HEADER_EQUIPOS = "Equipos disponibles:"
HEADER_JUGADORES = "Jugadores disponibles:"
TEMPLATE_EQUIPO = "{n}. {nombre_equipo}"

# ----- errores generales -----
ERROR_SELECCION_INVALIDA = "Selección inválida"
ERROR_INPUT_INVALIDO = "Formato de entrada inválido"
ERROR_SIN_EQUIPOS = "No existen equipos registrados"

# ----- crear equipo -----
MSG_EQUIPO_CREADO = (
    "El equipo {nombre_equipo} ha sido creado exitosamente con un presupuesto de ${presupuesto}"
)
ERROR_EQUIPO_EXISTENTE = "Ya existe un equipo con ese nombre"
ERROR_FORMATO_NOMBRE = "Formato de nombre de equipo inválido"

# ----- comprar jugador -----
MSG_COMPRA_EXITOSA = (
    "El jugador {nombre_jugador} fue comprado para el equipo {nombre_equipo}. "
    "El nuevo presupuesto del equipo es: ${presupuesto}"
)
TEMPLATE_PRESUPUESTO = "El presupuesto del equipo es ${presupuesto}"
TEMPLATE_JUGADOR_PRECIO = "{n}. {nombre_jugador} - ${precio}"
ERROR_PRESUPUESTO_INSUFICIENTE = "El presupuesto es insuficiente"
ERROR_JUGADOR_EXISTENTE = "El jugador {nombre_jugador} ya se encuentra en el plantel"

# ----- vender jugador -----
TEMPLATE_PLANTEL = """Equipo: {nombre_equipo}
Presupuesto: ${presupuesto}
Plantel:
"""
TEMPLATE_JUGADOR_PLANTEL = "{n}. {nombre_jugador} ({posicion}) [{rol_actual}] - ${precio}"
MSG_PLANTEL_VACIO = "El equipo no posee jugadores"
MSG_VENTA_EXITOSA = (
    "El jugador {nombre_jugador} fue vendido exitosamente. "
    "El nuevo presupuesto del equipo es: ${presupuesto}"
)
MSG_ALINEACION_DESARMADA = "Atención: La alineación del equipo ha sido desarmada"

# ----- ver plantel -----
# usa las mismas que vender jugador

# ----- armar alineación -----
MSG_ALINEACION_GUARDADA = "La nueva alineación del equipo {nombre_equipo} fue guardada exitosamente"
HEADER_ARQUERO = "> ARQUERO:"
HEADER_DEFENSORES = "> DEFENSORES:"
HEADER_MEDIOCAMPISTAS = "> MEDIOCAMPISTAS:"
HEADER_DELANTEROS = "> DELANTEROS:"
HEADER_SUPLENTES = "> SUPLENTES:"
HEADER_TITULARES = "Los jugadores titulares son:"
TEMPLATE_JUGADOR = "{n}. {nombre_jugador}"
TEMPLATE_JUGADOR_POSICION = "{n}. {nombre_jugador} - [{posicion}]"
ERROR_FORMACION_INVALIDA = "Formación inválida"
MSG_CANTIDAD_JUGADORES_INSUFICIENTE = (
    "No hay suficientes jugadores disponibles para armar esta alineación"
)
ERROR_CANTIDAD_INVALIDA = "Para esta posición se necesita(n) {cantidad} jugador(es)"

# ----- ver alineación -----
TEMPLATE_ALINEACION = """La formación es: {formacion}
Los jugadores titulares son:
Delanteros: {delanteros}
Mediocampistas: {mediocampistas}
Defensores: {defensores}
Arquero: {arquero}
Capitán: {capitán}
Los suplentes son:
{suplentes}
"""
MSG_ALINEACION_INEXISTENTE = "El equipo no posee una alineación definida"

# ----- ver jugador más utilizado -----
TEMPLATE_ESTADISTICA_JUGADORES = """Arquero: {arquero}
Defensor: {defensor}
Mediocampista: {mediocampista}
Delantero: {delantero}
"""
MSG_NO_INFORMACION = "No hay información suficiente para mostrar estadísticas"

# ----- CONSTANTES AGREGADAS -----
EQUIPO_SELECCIONADO = "Equipo seleccionado: {nombre_elegido}"
SELECCIONAR_EQUIPO = "Selecione un equipo: "
INGRESAR_NOMBRE_EQUIPO = "Ingrese el nombre del equipo: "
POSICIONES = "Posiciones:\n1. Arquero\n2. Defensor\n3. Mediocampista\n4. Delantero\nIngrese la posición del jugador: "
PAGINAS = "> : Página siguiente\n< : Página anterior\nSeleccione una opcion: "
INGRESAR_FORMACION = "Ingrese la formación: "
SELECCION_SUPLENTES = "Seleccione 5 suplentes: "
CAPITAN = "Seleccione un capitán: "
TITULARES = "--- TITULARES ---"
SUPLENTES = "\n--- SUPLENTES ---"
RESERVAS = "\n--- RESERVAS ---"
SELECCION_VENDER = "Seleccione un jugador a vender: "
SELECCION_JUGADOR_TEMPLATE = "Seleccione {n} jugador(es): "
ERROR_COMPRA_INVALIDA = "La compra no se pudo realizar"
MENU_PRINCIPAL = """1) Crear equipo\n"
        2) Comprar jugador\n
        3) Vender jugador\n
        4) Ver plantel\n
        5) Armar alineación\n
        6) Ver alineación\n
        7) Ver jugador más utilizado\n
        8) Salir\n>>> """