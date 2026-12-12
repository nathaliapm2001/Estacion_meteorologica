"""
Estación meteorologica.

Programa que consulta la previsión meteorológica de varias ciudades
durante siete días mediante la API de Open-Meteo.

Permite añadir ciudades, calcular temperaturas medias, máximas,
mínimas y precipitaciones acumuladas.

Realiza búsquedas de días según el estado del tiempo, agrupa las
fechas por descripción y genera un ranking de ciudades por temperatura.

Muestra un resumen final y genera dos gráficas utilizando Matplotlib,
que se guardan en formato PNG.
"""


#importaciones 
import requests
import matplotlib.pyplot as plt

#Constantes del programa
URL_GEOCODING = "https://geocoding-api.open-meteo.com/v1/search"
URL_PREVISION = "https://api.open-meteo.com/v1/forecast"
CIUDADES_INICIALES = ["Santiago de Compostela", "Madrid", "Barcelona" , "Sevilla" , "Bilbao"]
DIAS_PREVISION = 7
MAX_CIUDADES = 8
DESCRIPCION_TIEMPO = {
    0: "Despejado" , 1: "Mayormente despejado", 2: "Parcialmente nuboso", 3:"Nublado" , 45:"Niebla",
    51:"Llovizna", 61: "Lluvia débil", 63:"Lluvia moderada", 65:"Lluvia fuerte", 80:"Chubascos" , 95:"Tormenta"
}

#Funcion para normalizar texto
def normalizar_ciudades(texto):
    """
    Limpia los nombres de ciudades y elimina vacios y duplicados

    Arg:
        texto: Cadena con nombres de ciudades separados por comas

    Returns:
        Una lista de ciudades en minúsculas y sin espacios 
    """
    #separar por comas
    partes = texto.split(",")
    ciudades_limpias = []

    #limpiar y normalizar el texto
    for ciudad in partes:
        ciudad = ciudad.strip().lower()

        # comprobamos que no este  vacio y no este para evitar duplicado
        if ciudad != "" and ciudad not in ciudades_limpias:
            #guardar en la lista
            ciudades_limpias.append(ciudad)

    return ciudades_limpias

#Funcion de union de listas
def combinar_ciudades(iniciales, adicionales, maximo):
    """
    Une las ciudades iniciales y adicionales sin repetirlas

    Arg:
        iniciales: Lista de ciudades de partida
        adicionales: Lista de ciudades ya normalizadas
        maximo: Número máximo de ciudades permitido.

    Returns:
        Una lista de ciudades en minúsculas limitada al máximo indicado.
    """

    nombres = []

    #copiar las ciudades iniciales ne minusculas
    for ciudad in iniciales:
        nombres.append(ciudad.lower())

    #recorre las ciudades del usuario
    for ciudad in adicionales:
        #verifica que noe xistan 
        if ciudad not in nombres: 
            #verefica la cantidad maxima 
            if len(nombres) < maximo:
                nombres.append(ciudad)

    return nombres

#Funcion de busqueda de ciudades
def buscar_ciudad(nombre):
    """
    Busca una ciudad en la API de localización

    Arg:
        nombre: Nombre de la ciudad que queremos buscar

    Returns:
        Un diccionario con los datos de la ciudad o None si falla
    """
    #servicio que queremos 
    parametros ={"name" : nombre, "count" : 1 , "language" : "es"}

    #enviar epticion a la API 
    try:
        #envía la consulta por internet y guarda la respuesta del servidor
        respuesta = requests.get(
            URL_GEOCODING,
            params=parametros,
            timeout=10
        )
    except requests.exceptions.RequestException:
        return None

    #comprobra si la peticion se arrealizado correctamente
    if respuesta.status_code == 200:

        #convertir el json a python
        datos = respuesta.json()

        #comprobar que exista la clave  y que la lista tenga algun dato
        if "results" in datos and len(datos["results"]) > 0:
            #selecciona la primera ciudad
            return datos["results"][0]

    return None

#Funcion de prevision de coordenas 
def descargar_prevision(latitud, longitud):
    """
    Consulta la prevision meteorlogia de unas coordenadas dadas

    Arg:
        lalitud: latitud de la ciudad
        longitud: longitud de la ciudad

    Returns:
        Un diccionario con la prevision o None si falla
    """
    #Parametros de la API para peirle informacion
    parametros = {"latitude": latitud, "longitude": longitud, "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum",
                  "timezone" : "auto", "forecast_days": DIAS_PREVISION}

    #Consultar a la API de prevision
    try:
        repuesta= requests.get(URL_PREVISION, params=parametros, timeout=10)
    except requests.exceptions.RequestException:
        return None
    
    #Si la peticion es correcta devolverla
    if repuesta.status_code==200:
        return repuesta.json()

    return None

#Funcion de formateo de fechas
def formatear_fecha(fecha_iso):
    """
    Cambia una fecha de año-mes-dia a dia/mes/año

    Arg:
        fecha_iso: Fecha en formato año-mes-dia

    Returns: 
        La fecha en formato dia/mes/año
    """
    #separa la fecha por los -
    partes = fecha_iso.split("-")

    #retorna la nfecha reconstruida en una cadena con / 
    return partes[2] + "/" + partes[1] + "/" + partes[0]

#Funcion de contruccion de ficha
def construir_ficha(ciudad, prevision):
    """
    Organiza los datos de una ciudad y su prevision

    Arg:
        ciudad: Diccionario con los datos de la ciudad
        prevision: Dicccionario con la prevision meteorologica

    Returns:
        Un diccionario con los datos generales y los dias de prevision
    """
    #Creacion de la ficha 
    ficha ={ "nombre": ciudad["name"], 
            "pais": ciudad.get("country", "Desconocido"),
            "region": ciudad.get("admin1" , ""), 
            "coordenadas": (round(ciudad["latitude"] , 2),
            round(ciudad["longitude"], 2) ), 
            "dias": []}

    #obtenemos el diccionario de datos diarios
    datos_diarios = prevision["daily"]

    #recorre las fechas 
    for i in range(len(datos_diarios["time"])):
        #crea un diccionario de dia
        dia ={ "fecha": formatear_fecha(datos_diarios["time"][i]),
              "tmax": datos_diarios["temperature_2m_max"][i],
              "tmin": datos_diarios["temperature_2m_min"][i],
              "lluvia": datos_diarios["precipitation_sum"][i],
              "tiempo": DESCRIPCION_TIEMPO.get( datos_diarios["weather_code"][i], "sin descripcion" )}

        ficha["dias"].append(dia)

    return ficha

#Funcion de temperatura media
def temperatura_media(ficha):
    """
    Calcula la temperatura media de los dias de una ficha

    Arg:
        ficha: diccionario de una cudad con sus dias de prevision

    Returns:
        La temperatura media redondeada a 1 decimal
    """
    suma = 0

    #recorre la ficha
    for dia in ficha["dias"]:
        
        #calcula la media entre la maxima y minima del dia
        media_dia = (dia["tmax"] + dia["tmin"]) / 2
        #añade la media al acumuladors
        suma = suma + media_dia

    #division del total entre le numero de dias
    media = suma / len(ficha["dias"])

    return round(media, 1)

#Funcion de extremos de temperaturas
def extremos_semana(ficha):
    """
    Busca las temperaturas minima y maxima de la semana

    Arg:
        ficha: diccionario de una ciudad con sus dias de prevision

    Returns :
        Una tupla con la minima mas baja y la maxima mas alta
    """
    #tomamos las tmperaturas del primer dia
    minima = ficha["dias"][0]["tmin"]
    maxima = ficha["dias"][0]["tmax"]

    #recorre la ficha 
    for dia in ficha["dias"]:

        #Si encuentra una minima mas baja actualizala
        if dia["tmin"] < minima:
            minima= dia["tmin"]

        #si encunetra una maxima mas alt aactualizala
        if dia["tmax"] > maxima:
            maxima = dia["tmax"]

    return minima,maxima

#Funcion de lluvia total semanal
def lluvia_total(ficha):
    """
    Suma la lluvia acumulada durante la semana

    Arg: 
        ficha: Diccionario de una ciudad con sus dias de prevision

    Returns:
        La lluvia total en milimetros redondeada a un decimal
    """

    total = 0

    #recorre cada dia 
    for dia in ficha["dias"]:

        #añade la lluvia del dia
        total = total + dia["lluvia"]

    return round(total, 1)
    
#Funcion de dia mas lluvioso
def dia_mas_lluvioso(ficha):
    """
    Busca el dia con ma slluvia de la semana

    Arg: 
        ficha:diccionario d euna ciudad con sus dias de prevision

    Returns:
        Una tupla con la fecha y la cantidad de lluvia del dia
    """

    #guardamos la fecha y la lluvia del dia 1
    fecha = ficha["dias"][0]["fecha"]
    lluvia = ficha["dias"][0]["lluvia"]

    #recorremos los dias
    for dia in ficha["dias"]:

        #si encontramos uno con ma slluvia actualizamos los datos
        if dia["lluvia"] > lluvia:
            fecha = dia["fecha"]
            lluvia = dia["lluvia"]

    return fecha, lluvia

#Funcion para agrupar las fechas segun el tiempo
def agrupar_por_tiempo(ficha):
    """
    Agrupa las fechas según el estado del tiempo

    Arg:
        ficha: diccionario de una ciudad con sus dias de previsión

    Returns:
        Un diccionario con las descripciones del tiempo y sus correspondientes lista de fechas
    """
    grupos = {}

    # recorrer los dias de la ficha
    for dia in ficha["dias"]:

        tiempo = dia["tiempo"]
        fecha = dia["fecha"]

        # comprobar si existe la clave
        if tiempo not in grupos:
            grupos[tiempo] = []

        # agregar la fecha a la lista correspondiente
        grupos[tiempo].append(fecha)

    return grupos

#Funcion para ordenar las ciudad por temperatura media
def ranking(ciudades):
    """
    Ordena las ciudades de mayor a menor temperatura media

    Arg:
        ciudades: lista de fichas de las ciudades

    Returns:
        Una nueva lista de ciudades ordenadas por temperatura media
    """
    ciudades_ordenadas = sorted(
        ciudades,
        key=temperatura_media,
        reverse=True
    )

    return ciudades_ordenadas

#Funcion para buscar dias 
def buscar_dias(ficha, texto):
    """
    Busca los días por la descripcion que contiene el texto introducido

    Arg:
        ficha: Diccionario de una ciudad con sus días de prevision
        texto: Fragmento de la descripcion que queremos buscar

    Returns:
        Una tupla con un booleano y una lista de días encontrados
    """

    encontrados = []

    # recorrer los dias
    for dia in ficha["dias"]:

        # Comprobar si contiene el texto
        if texto.lower() in dia["tiempo"].lower():
            encontrados.append(dia)

    # comprobar si hay resultados
    hay_resultados = len(encontrados) > 0

    return hay_resultados, encontrados

#Funcion de asignar un color segun temperatura
def color_temperatura(temperatura):
    """
    Asigna un color segun el valor de la temperatura

    Arg:
        temperatura: Temperatura media de la ciudad

    Returns:
        Una cadena con el nombre del color
    """

    if temperatura >= 30:
        return "red"

    elif temperatura >= 20:
        return "orange"

    elif temperatura >= 10:
        return "green"
    else:
        return "deepskyblue"

# Funcion para crear el grafico comparativo
def grafico_comparativo(ciudades):
    """
    Crea un gráfico de barras con la temperatura media de cada ciudad

    Arg:
        ciudades: Lista de fichas meteorologicas de las ciudades

    Returns:
        None
    """

    # ordenar las ciudades por temperatura media
    ciudades_ordenadas = ranking(ciudades)

    # crear las listas para el grafico
    nombres = []
    medias = []
    colores = []

    # recorrer las ciudades ordenadas
    for ficha in ciudades_ordenadas:

        # obtener la temperatura media
        media = temperatura_media(ficha)

        # guardar los datos en las listas
        nombres.append(ficha["nombre"])
        medias.append(media)
        colores.append(color_temperatura(media))

    # crear la figura del grafico
    plt.figure(figsize=(10, 5))

    # dibujar las barras
    plt.bar(nombres, medias, color=colores)

    # añadir titulo y etiquetas
    plt.title("Temperatura media semanal por ciudad")
    plt.ylabel("Temperatura media (°C)")
    plt.xlabel("Ciudades")

    # inclinar los nombres de las ciudades
    plt.xticks(rotation=20, ha="right")

    # ajustar los espacios del grafico
    plt.tight_layout()

    # guardar el grafico como imagen
    plt.savefig("comparativa.png")

# Funcion para crear el grafico de detalle
def grafico_detalle(ficha):
    """
    Crea un grafico con las temperaturas y la lluvia de una ciudad

    Arg:
        ficha: Diccionario de la ciudad con sus días de prevision

    Returns:
        None
    """

    # crear listas para el grafico
    fechas = []
    maximas = []
    minimas = []
    lluvias = []

    # recorrer los dias de la ficha
    for dia in ficha["dias"]:

        fechas.append(dia["fecha"][:5])
        maximas.append(dia["tmax"])
        minimas.append(dia["tmin"])
        lluvias.append(dia["lluvia"])

    # desempaquetar las coordenadas
    latitud, longitud = ficha["coordenadas"]

    # crear la figura y el eje de temperaturas
    figura, eje_temp = plt.subplots(figsize=(11, 6))

    # crear un segundo eje para la lluvia
    eje_lluvia = eje_temp.twinx()

    # dibujar las temperaturas maximas y minimas
    eje_temp.plot(fechas, maximas, color="red",
                  marker="o", label="Maxima")

    eje_temp.plot(fechas, minimas, color="blue",
                  marker="o", label="Minima")

    # dibujar las barras de lluvia
    eje_lluvia.bar(fechas, lluvias, color="deepskyblue",
                   alpha=0.3, label="Lluvia")

    # configurar las etiquetas de los ejes
    eje_temp.set_xlabel("Fecha")
    eje_temp.set_ylabel("Temperatura (°C)")
    eje_lluvia.set_ylabel("Lluvia (mm)")
    eje_lluvia.set_ylim(bottom=0)

    # añadir el titulo del grafico
    eje_temp.set_title(
        f"{ficha['nombre']} - {ficha['region']}, {ficha['pais']}\n"
        f"Latitud: {latitud} | Longitud: {longitud}"
    )

    # mostrar la leyenda
    figura.legend(loc="lower center", ncol=3)

    # ajustar los espacios del grafico
    figura.tight_layout(rect=(0, 0.08, 1, 1))

    # guardar el grafico como imagen
    plt.savefig(f"detalle_{ficha['nombre']}.png")

#Funcion para pedir ciudades la usuario
def pedir_ciudades():
    """
    Pide y prepara las ciudades que se van a consultar

    Returns:

        Una lista con los nombres de las ciudades

    """
    #Pedir las ciudades
    texto_usuario = input("añade las ciudades separadas por comas: ")

    #Limpiar el texto introducido
    ciudades_adicionales = normalizar_ciudades(texto_usuario)

    # Unir las ciudades iniciales y adicionales
    nombres_ciudades = combinar_ciudades(CIUDADES_INICIALES, ciudades_adicionales, MAX_CIUDADES)

    return nombres_ciudades

# Funcion para obtener las fichas de las ciudades
def obtener_fichas(nombres_ciudades):
    """
    Obtiene las fichas meteorologicas de las ciudades

    Arg:
        nombres_ciudades: Lista de ciudades que se van a consultar

    Returns:
        Una tupla con las fichas y las ciudades no encontradas
    """

    # Listas para almacenar los resultados
    ciudades = []
    no_encontradas = []

    # Recorrer las ciudades
    for nombre in nombres_ciudades:

        # Buscar la ciudad
        ciudad_encontrada = buscar_ciudad(nombre)

        if ciudad_encontrada is not None:

            # Descargar la prevision mediante las coordenadas
            prevision = descargar_prevision(
                ciudad_encontrada["latitude"],
                ciudad_encontrada["longitude"]
            )

            # Comprobar que tenemos la prevision
            if prevision is not None:

                # Crear y guardar la ficha
                ficha = construir_ficha(ciudad_encontrada, prevision)
                ciudades.append(ficha)

            else:
                no_encontradas.append(nombre)

        else:
            no_encontradas.append(nombre)

    return ciudades, no_encontradas

#Funcion para mostrar las ciudades no encontradas
def mostrar_avisos(no_encontradas):
    """
    Muestra un aviso por cada ciudad que no se ha podido obtener

    Arg:
        no_encontradas: Lista de ciudades no obtenidas

    Returns:
        None
    """

    # recorrer las ciudades no encontradas
    for nombre in no_encontradas:
        print("AVISO: No se ha podido obtener la previsión de", nombre)

# Funcion para mostrar el ranking de ciudades
def mostrar_ranking(ciudades_ordenadas):
    """
    Muestra las ciudades ordenadas por temperatura media

    Arg:
        ciudades_ordenadas: Lista de fichas ordenadas por temperatura

    Returns:
        None
    """

    print("\nRANKING DE TEMPERATURAS")

    posicion = 1

    # recorre las ciudades ordenadas
    for ficha in ciudades_ordenadas:

        # obtener los datos meteorologicos
        media = temperatura_media(ficha)
        minima, maxima = extremos_semana(ficha)
        lluvia = lluvia_total(ficha)

        # mostrar los datos de cada ciudad
        print(posicion, ficha["nombre"].ljust(25),
              "Media:", media, "°C",
              "| Mínima:", minima, "°C",
              "| Máxima:", maxima, "°C",
              "| Lluvia:", lluvia, "mm")

        posicion += 1

# Funcion para mostrar la busqueda de dias
def mostrar_busqueda(ciudad_calida):
    """
    Pide una descripcion del tiempo y muestra los días encontrados

    Arg:
        ciudad_calida: Ficha de la ciudad con mayor temperatura media

    Returns:
        None
    """

    # pedir la descripcion al usuario
    texto = input("Introduce el tiempo que quieres buscar: ").strip()

    # buscar los dias que coinciden
    hay_resultados, encontrados = buscar_dias(ciudad_calida, texto)

    # mostrar los resultados de la busqueda
    if hay_resultados:
        print("\nDias encontrados en", ciudad_calida["nombre"])

        for dia in encontrados:
            print(dia["fecha"], dia["tiempo"])
    else:
        print("AVISO: No se han encontrado coincidencias.")

# Funcion para mostrar las fechas agrupadas segun el tiempo
def mostrar_agrupacion(ciudad_calida):
    """
    Muestra las fechas agrupadas segun el estado del tiempo

    Arg:
        ciudad_calida: Ficha de la ciudad con mayor temperatura media

    Returns:
        None
    """

    # agrupar las fechas segun el tiempo
    grupos = agrupar_por_tiempo(ciudad_calida)

    print("\nTiempo en", ciudad_calida["nombre"])

    # recorrer el diccionario de agrupaciones
    for tiempo in grupos:
        print(tiempo, ":", ", ".join(grupos[tiempo]))

# Funcion para mostrar el resumen final
def mostrar_resumen(ciudades_ordenadas, no_encontradas):
    """
    Muestra el resumen de las ciudades consultadas, las más cálida, más fría y más lluviosa.

    Arg:
        ciudades_ordenadas: Lista de ciudades ordenadas por temperatura
        no_encontradas: Lista de ciudades no obtenidas

    Returns:
        None
    """

    print("\nRESUMEN FINAL")

    # mostrar las ciudades obtenidas y no encontradas
    print("Ciudades obtenidas:", len(ciudades_ordenadas))
    print("Ciudades no encontradas:", no_encontradas)

    # obtener la ciudad mas calida y la mas fria
    ciudad_calida = ciudades_ordenadas[0]
    ciudad_fria = ciudades_ordenadas[-1]

    # mostrar las temperaturas medias
    print("Ciudad mas cálida:", ciudad_calida["nombre"],
          temperatura_media(ciudad_calida), "°C")

    print("Ciudad mas fría:", ciudad_fria["nombre"],
          temperatura_media(ciudad_fria), "°C")

    # obtener la ciudad con mayor lluvia acumulada
    ciudad_lluviosa = max(ciudades_ordenadas, key=lluvia_total)

    print("Ciudad mas lluviosa:", ciudad_lluviosa["nombre"],
          lluvia_total(ciudad_lluviosa), "mm")

    # obtener el dia mas lluvioso de esa ciudad
    fecha, lluvia = dia_mas_lluvioso(ciudad_lluviosa)

    print("Día más lluvioso:", fecha, "-", lluvia, "mm")

#Funcion para mostrar los resultados
def mostrar_resultados(ciudades, no_encontradas):
    """
    Muestra las ciudades obtenidas y las no encontradas

    Arg:
     ciudades: lista de fichas meterologicas
     no_encontradas: lista de ciudades no obtenidas

    Returns:
        La ficha de la ciudad más cálida o None si no hay ciudades
    """

    # mostrar las ciudades no encontradas
    mostrar_avisos(no_encontradas)

    # comprobar que tenemos ciudades
    if len(ciudades) == 0:
        print("ERROR: No se ha obtenido ninguna ciudad.")
        return

     # obtener el ranking de ciudades
    ciudades_ordenadas = ranking(ciudades)

    # mostrar el ranking
    mostrar_ranking(ciudades_ordenadas)

    # obtener la ciudad mas calida
    ciudad_calida = ciudades_ordenadas[0]

    # mostrar la busqueda de dias
    mostrar_busqueda(ciudad_calida)

    # mostrar el resumen final
    mostrar_resumen(ciudades_ordenadas, no_encontradas)

    # mostrar las fechas agrupadas segun el tiempo
    mostrar_agrupacion(ciudad_calida)

    return ciudad_calida

# Funcion principal del programa
def main():
    """
    Controla la ejecución del programa

    Arg:
        None

    Returns:
        None

    """

    nombres_ciudades = pedir_ciudades()

    ciudades, no_encontradas = obtener_fichas(nombres_ciudades)

    ciudad_calida = mostrar_resultados(ciudades, no_encontradas)

    # comprobar que tenemos datos
    if ciudad_calida is not None:

        # generar las graficas
        grafico_comparativo(ciudades)
        grafico_detalle(ciudad_calida)

        # mostrar las graficas
        plt.show()

# MENU 
if __name__ == "__main__":

  main()