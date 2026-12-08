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

# MENU 
if __name__ == "__main__":
    texto_usuario = input("Añade ciudades separadas por comas: ")
    ciudades_adicionales = normalizar_ciudades(texto_usuario)

    print("Ciudades adicionales:", ciudades_adicionales)

    nombres_ciudades = combinar_ciudades(
        CIUDADES_INICIALES, ciudades_adicionales, MAX_CIUDADES
    )

    print("Ciudades que consultadas:", nombres_ciudades)