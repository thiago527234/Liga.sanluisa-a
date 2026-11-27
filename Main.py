partidos = []
siguiente_id = 1


def pedir_texto(mensaje):
    """Pide un texto no vacío y devuelve el valor sin espacios extra."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("Error: este campo no puede quedar vacío.")


def pedir_entero_no_negativo(mensaje):
    """Pide un número entero mayor o igual a 0 y evita que el programa falle."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            print("Error: ingresá un número mayor o igual a 0.")
        except ValueError:
            print("Error: tenés que escribir un número entero válido.")


def pedir_decimal_no_negativo(mensaje):
    """Pide un número decimal mayor o igual a 0 para precios de entradas."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= 0:
                return valor
            print("Error: el monto no puede ser negativo.")
        except ValueError:
            print("Error: ingresá un número válido (ej. 1500 o 2500.50).")


def buscar_partido_por_id(id_buscado):
    """Busca un partido por ID; devuelve su diccionario o None si no existe."""
    for partido in partidos:
        if partido["id"] == id_buscado:
            return partido
    return None


def cargar_jugadores_equipo(nombre_equipo):
    """Pide los nombres de los jugadores que van a jugar para un equipo."""
    jugadores = []
    cantidad = pedir_entero_no_negativo(
        f"¿Cuántos jugadores van a jugar en {nombre_equipo}?: "
    )
    for i in range(1, cantidad + 1):
        jugador = pedir_texto(f"Jugador {i} de {nombre_equipo}: ")
        jugadores.append(jugador)
    return jugadores


def crear_partido():
    """ALTA: crea un partido de la liga con jugadores y entradas."""
    global siguiente_id
    print("\n--- NUEVO PARTIDO DE LA LIGA ---")
    local = pedir_texto("Equipo local: ")
    visitante = pedir_texto("Equipo visitante: ")
    jugadores_local = cargar_jugadores_equipo(local)
    jugadores_visitante = cargar_jugadores_equipo(visitante)
    entradas_disponibles = pedir_entero_no_negativo("Cantidad de entradas a la venta: ")
    precio_entrada = pedir_decimal_no_negativo("Precio de cada entrada ($): ")

    partido = {
        "id": siguiente_id,
        "local": local,
        "visitante": visitante,
        "minuto": 0,
        "goles_local": 0,
        "goles_visitante": 0,
        "tarjetas_local": 0,
        "tarjetas_visitante": 0,
        "jugadores_local": jugadores_local,
        "jugadores_visitante": jugadores_visitante,
        "entradas_disponibles": entradas_disponibles,
        "entradas_vendidas": 0,
        "precio_entrada": precio_entrada,
    }
    partidos.append(partido)
    siguiente_id += 1
    print(f"Partido #{partido['id']} creado con éxito.")


def ver_partidos_y_convocados():
    """LISTADO: muestra los partidos, marcador, minutos, entradas y quiénes juegan."""
    if len(partidos) == 0:
        print("Todavía no hay partidos cargados en la liga.")
        return

    for p in partidos:
        recaudado = p["entradas_vendidas"] * p["precio_entrada"]
        print(f"\n=== PARTIDO #{p['id']} | Minuto {p['minuto']}' ===")
        print(
            f"{p['local']} [{p['goles_local']}] vs [{p['goles_visitante']}] {p['visitante']}"
        )
        print(
            f"Tarjetas -> {p['local']}: {p['tarjetas_local']} | "
            f"{p['visitante']}: {p['tarjetas_visitante']}"
        )
        print(
            f"Entradas disponibles: {p['entradas_disponibles']} | "
            f"Vendidas: {p['entradas_vendidas']} | Recaudado: ${recaudado:.2f}"
        )
        print(
            f"Van a jugar ({p['local']}): "
            f"{', '.join(p['jugadores_local']) if p['jugadores_local'] else 'Sin cargar'}"
        )
        print(
            f"Van a jugar ({p['visitante']}): "
            f"{', '.join(p['jugadores_visitante']) if p['jugadores_visitante'] else 'Sin cargar'}"
        )


def controlar_partido_en_vivo():
    """OPERACIÓN PROPIA 1: actualiza minutos, goles y tarjetas del partido en juego."""
    if len(partidos) == 0:
        print("No hay partidos cargados para controlar.")
        return

    id_p = pedir_entero_no_negativo("Ingresá el ID del partido en juego: ")
    partido = buscar_partido_por_id(id_p)
    if partido is None:
        print("No existe un partido con ese ID.")
        return

    print("\n1. Avanzar minutos")
    print(f"2. Gol de {partido['local']}")
    print(f"3. Gol de {partido['visitante']}")
    print(f"4. Tarjeta para {partido['local']}")
    print(f"5. Tarjeta para {partido['visitante']}")
    accion = input("Elegí qué registrar: ").strip()

    if accion == "1":
        minutos_sumar = pedir_entero_no_negativo("¿Cuántos minutos avanzar?: ")
        partido["minuto"] += minutos_sumar
        print(f"Minuto actual: {partido['minuto']}'")
    elif accion == "2":
        partido["goles_local"] += 1
        print(f"¡Gol de {partido['local']}! Van {partido['goles_local']}-{partido['goles_visitante']}.")
    elif accion == "3":
        partido["goles_visitante"] += 1
        print(f"¡Gol de {partido['visitante']}! Van {partido['goles_local']}-{partido['goles_visitante']}.")
    elif accion == "4":
        partido["tarjetas_local"] += 1
        print(f"Tarjeta registrada para {partido['local']}. Total: {partido['tarjetas_local']}.")
    elif accion == "5":
        partido["tarjetas_visitante"] += 1
        print(f"Tarjeta registrada para {partido['visitante']}. Total: {partido['tarjetas_visitante']}.")
    else:
        print("Opción no válida.")


def comprar_entradas():
    """OPERACIÓN PROPIA 2: vende entradas descontando stock disponible."""
    if len(partidos) == 0:
        print("No hay partidos disponibles para comprar entradas.")
        return

    id_p = pedir_entero_no_negativo("Ingresá el ID del partido: ")
    partido = buscar_partido_por_id(id_p)
    if partido is None:
        print("No existe un partido con ese ID.")
        return

    print(
        f"Disponibles: {partido['entradas_disponibles']} | "
        f"Precio unitario: ${partido['precio_entrada']:.2f}"
    )
    cantidad = pedir_entero_no_negativo("¿Cuántas entradas querés comprar?: ")

    if cantidad == 0:
        print("No se compró ninguna entrada.")
        return

    if cantidad > partido["entradas_disponibles"]:
        print("Error: no hay suficientes entradas disponibles.")
        return

    partido["entradas_disponibles"] -= cantidad
    partido["entradas_vendidas"] += cantidad
    total = cantidad * partido["precio_entrada"]
    print(f"Compra realizada: {cantidad} entrada(s). Total a pagar: ${total:.2f}.")


def buscar_partido_por_equipo():
    """BÚSQUEDA: busca partidos por nombre de equipo local o visitante."""
    termino = pedir_texto("Nombre del equipo a buscar: ").lower()
    encontrados = 0

    for p in partidos:
        if termino in p["local"].lower() or termino in p["visitante"].lower():
            print(
                f"ID #{p['id']} ({p['minuto']}'): {p['local']} {p['goles_local']} - "
                f"{p['goles_visitante']} {p['visitante']} | "
                f"Entradas libres: {p['entradas_disponibles']}"
            )
            encontrados += 1

    if encontrados == 0:
        print("No se encontraron partidos con ese equipo.")


def eliminar_partido():
    """BAJA: elimina un partido de la lista por ID si existe."""
    id_p = pedir_entero_no_negativo("Ingresá el ID del partido a eliminar: ")
    partido = buscar_partido_por_id(id_p)
    if partido is None:
        print("No se encontró ningún partido con ese ID.")
        return

    partidos.remove(partido)
    print(f"Partido #{id_p} eliminado.")


def mostrar_menu():
    """Muestra el menú principal de la liga y devuelve la opción elegida."""
    print("\n⚽ LIGA DEL PUEBLO - CONTROL Y ENTRADAS ⚽")
    print("1. Crear partido (equipos, jugadores y entradas)")
    print("2. Ver partidos, marcador, quiénes juegan y entradas")
    print("3. Contador en vivo (minutos, goles y tarjetas)")
    print("4. Comprar entradas")
    print("5. Buscar partido por equipo")
    print("6. Eliminar partido")
    print("7. Salir")
    return input("Elegí una opción: ").strip()


def main():
    """Bucle principal del programa."""
    while True:
        opcion = mostrar_menu()
        if opcion == "1":
            crear_partido()
        elif opcion == "2":
            ver_partidos_y_convocados()
        elif opcion == "3":
            controlar_partido_en_vivo()
        elif opcion == "4":
            comprar_entradas()
        elif opcion == "5":
            buscar_partido_por_equipo()
        elif opcion == "6":
            eliminar_partido()
        elif opcion == "7":
            print("¡Cerrando el sistema de la liga. Hasta la próxima fecha!")
            break
        else:
            print("Opción no válida. Intentá de nuevo.")


if __name__ == "__main__":
    main()
