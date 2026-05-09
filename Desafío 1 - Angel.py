tabla_equipos = {}
equipos_unicos = set()
enfrentamientos = set()
partidos_validados = 0  

def validar_linea(linea, equipos_unicos, enfrentamientos, partidos_validados):
        
    if len(linea) != 4:
        print("ERROR. Debe ingresar exactamente 4 datos.")
        return None

    # indice 0: local, 1: visitante, 2: goles_loc, 3: goles_vis
    loc_raw, vis_raw, gl_str, gv_str = linea
    
    # Normalización a mayúsculas para evitar errores de duplicados por letras
    loc = loc_raw.upper()
    vis = vis_raw.upper()

    # Validación: Los equipos deben ser siglas de siglas (3 letras)
    if len(loc) != 3 or len(vis) != 3 or not loc.isalpha() or not vis.isalpha():
        print("ERROR. Los nombres de los equipos deben ser 3 LETRAS.")
        return None

    # Validación: Los goles deben ser números
    if not (gl_str.isdigit() and gv_str.isdigit()):
        print("ERROR. Los goles deben ser números enteros.")
        return None

    gl, gv = int(gl_str), int(gv_str)

    # Validación: No jugar contra uno mismo
    if loc == vis:
        print("ERROR. Un equipo no puede jugar contra sí mismo.")
        return None

    if len(equipos_unicos | {loc, vis}) > 4:  # Operador | crea unión sin modificar
        print("ERROR. Solo pueden participar 4 equipos únicos en el grupo.")
        return None

    # Validación: No repetir enfrentamientos 
    id_partido = tuple(sorted([loc, vis]))
    if id_partido in enfrentamientos:
        print("ERROR. Este partido ya ha sido registrado.")
        return None
    return loc, vis, gl, gv, id_partido



def registrar_partido(tabla_equipos, equipos_unicos, enfrentamientos, loc, vis, gl, gv, id_partido):
    enfrentamientos.add(id_partido)
    equipos_unicos.update([loc, vis])

    # Se inicializa la tabla del equipo
    tabla_equipos.setdefault(loc, {"puntos": 0, "gf": 0, "gc": 0})
    tabla_equipos.setdefault(vis, {"puntos": 0, "gf": 0, "gc": 0})

    stats_loc = tabla_equipos[loc]
    stats_vis = tabla_equipos[vis]

    # Actualizar goles
    stats_loc["gf"] += gl
    stats_loc["gc"] += gv
    stats_vis["gf"] += gv
    stats_vis["gc"] += gl

    # Asignar puntos
    if gl > gv:
        stats_loc["puntos"] += 3
    elif gv > gl:
        stats_vis["puntos"] += 3
    else:
        stats_loc["puntos"] += 1
        stats_vis["puntos"] += 1

def ordenar_tabla(tabla_equipos):
    equipos_ordenados = sorted(
    tabla_equipos.keys(),
    key=lambda x: (
        -tabla_equipos[x]["puntos"], 
        -(tabla_equipos[x]["gf"] - tabla_equipos[x]["gc"]),
        -tabla_equipos[x]["gf"],     
        x                            
        )
    )
    return equipos_ordenados

def mostrar_resultados(equipos_ordenados):
    if len(equipos_unicos) != 4:
        print("ERROR. Deben existir exactamente 4 equipos.")
        exit()
    print("Clasificados:")
    print(equipos_ordenados[0])
    print(equipos_ordenados[1])

    print("Tercero:")
    print(equipos_ordenados[2])

def validarCantidadPartidos(cantidad_partidos):
    return cantidad_partidos == 6


archivo = open("partidos.txt")
cantidad_partidos = int(archivo.readline())

if not validarCantidadPartidos(cantidad_partidos):
    print("ERROR. Deben existir exactamente 6 partidos.")
    exit()

while partidos_validados < cantidad_partidos:
    linea_archivo = archivo.readline()
    if linea_archivo == "":
        print("ERROR. No se han ingresado suficientes partidos.")
        break
    linea = linea_archivo.split()
    datos_validos = validar_linea(linea, equipos_unicos, enfrentamientos, partidos_validados)

    if datos_validos is not None:
        loc, vis, gl, gv, id_partido = datos_validos
        registrar_partido(tabla_equipos,equipos_unicos, enfrentamientos, loc, vis, gl, gv, id_partido)
        partidos_validados += 1

equipos_ordenados = ordenar_tabla(tabla_equipos)
mostrar_resultados(equipos_ordenados)

archivo.close()