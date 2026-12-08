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
    """ Recibe nombre separados por comas y devuelve una lista limpia sin duplicados """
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


if __name__ == "__main__" : 
   